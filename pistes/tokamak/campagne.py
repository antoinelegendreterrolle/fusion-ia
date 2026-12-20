"""Moteur de campagnes PROCESS : exécute un lot de configurations SANS appeler de LLM.

Principe : l'agent réfléchit (quelles configurations tester, que signifient les
résultats), ce script calcule. Une campagne = un dossier `campagnes/NNN_nom/` contenant
un `campagne.json` :

{
  "base": "references/large_tokamak_IN.DAT",      # chemin relatif à pistes/tokamak/
  "description": "Ce qu'on cherche à apprendre",
  "configs": [                                    # liste explicite...
    {"nom": "pnet400", "params": {"p_plant_electric_net_required_mw": 400}}
  ],
  "grille": {                                     # ...et/ou produit cartésien
    "p_plant_electric_net_required_mw": [300, 600],
    "b_tf_inboard_max": [12, 14, 16]
  }
}

Une config peut porter `"depart_de": "<nom d'une autre config>"` : elle démarre alors
à chaud depuis la solution finale de cette config (continuation). Indispensable pour
s'éloigner de la référence : PROCESS échoue souvent s'il part de trop loin.

`params` remplace la valeur d'une variable de l'IN.DAT (ou l'ajoute si absente).
Clés acceptées : n'importe quelle variable d'entrée PROCESS, y compris boundl(N) et
boundu(N). Les lignes `icc` et `ixc` ne sont pas modifiables ici (changer la formulation
du problème = nouvelle référence, documentée).

Usage :
    python -I pistes/tokamak/campagne.py pistes/tokamak/campagnes/001_xxx [--workers 2]

Sorties dans le dossier de la campagne :
    runs/<nom>/           fichiers PROCESS bruts (ignorés par git)
    resultats.csv         une ligne par configuration (grandeurs clés + contraintes actives)
    resultats.jsonl       détail complet, dont toutes les marges de contraintes
    verrous.md            classement des contraintes les plus souvent actives
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ICI = Path(__file__).resolve().parent
SEUIL_ACTIF = 1e-3  # marge normalisée sous laquelle une contrainte est considérée saturée
SEUIL_PROCHE = 2e-2  # marge sous laquelle elle est « proche de saturer »
DUREE_MAX_S = 900

GRANDEURS = {
    "rmajor": "R0_m",
    "aspect": "A",
    "b_plasma_toroidal_on_axis": "B0_T",
    "p_fusion_total_mw": "Pfus_MW",
    "p_plant_electric_net_mw": "Pnet_MW",
    "big_q_plasma": "Q",
    "hfact": "H",
    "nd_plasma_electrons_vol_avg": "ne_m3",
    "pflux_div_heat_load_mw": "q_div_MW_m2",
    "capcost": "capex_MUSD1990",
    "coe": "coe_mUSD_kWh_1990",
    "plasma_current_MA": "Ip_MA",
    "temp_plasma_electron_vol_avg_kev": "Te_keV",
    "t_energy_confinement": "tauE_s",
    "p_plasma_ohmic_mw": "Pohm_MW",
    "p_hcd_injected_total_mw": "Pinj_MW",
    # ajoutées le 2026-12-09 (A-03, comparaison ITER) ; noms lus dans PROCESS v3.4.2
    # (models/physics/physics.py et plasma_geometry.py)
    "n_charge_plasma_effective_vol_avg": "Zeff",
    "p_plasma_rad_mw": "Prad_MW",
    "vol_plasma": "V_m3",
    "kappa95": "kappa95",
    "triang95": "triang95",
    "beta_norm_total": "betaN",
    # ajoutées le 2026-12-10 (A-03c, bilan de puissance ITER) ; noms lus dans le MFILE v3.4.2
    "p_alpha_total_mw": "Palpha_MW",
    "p_plasma_loss_mw": "Ploss_MW",
    "p_plasma_inner_rad_mw": "Prad_coeur_soustrait_MW",
    "p_plasma_outer_rad_mw": "Prad_bord_MW",
    "e_plasma_thermal_total": "W_J",
    # ajoutées le 2026-12-19 (A-05a5, champ crête TF) ; noms lus dans PROCESS v3.4.2
    # (contrainte 25 = b_tf_inboard_peak_with_ripple <= b_tf_inboard_max,
    # core/solver/constraints.py ; variables dans data_structure/tfcoil_variables.py)
    "b_tf_inboard_peak_with_ripple": "B_pk_T",
    "b_tf_inboard_peak_symmetric": "B_pk_sym_T",
    "dr_tf_wp_with_insulation": "dr_tf_wp_m",
    "c_tf_turn": "c_tf_turn_A",
    "dx_tf_turn_steel": "dx_tf_turn_steel_m",
    # ajoutées le 2026-12-20 (A-04e, bootstrap d'ARC) ; noms lus dans le MFILE v3.4.2
    "f_c_plasma_bootstrap": "fBS",
    "alphaj": "alphaj",
}

LIGNE_MFILE = re.compile(r"^(?P<desc>.*?)\s+\((?P<var>[^)]+?)\)_*\s+(?P<val>\S+)")


# --------------------------------------------------------------------------- IN.DAT
def appliquer_params(texte: str, params: dict) -> str:
    lignes = texte.splitlines()
    for cle, valeur in params.items():
        if cle.strip().lower() in ("icc", "ixc"):
            raise ValueError("icc/ixc ne se modifient pas via params")
        motif = re.compile(rf"^\s*{re.escape(cle)}\s*=", re.IGNORECASE)
        indices = [i for i, l in enumerate(lignes) if motif.match(l)]
        nouvelle = f"{cle} = {valeur} * modifié par campagne.py"
        # Certaines bases définissent une variable plusieurs fois : on remplace toutes
        # les occurrences pour qu'aucune ancienne valeur ne survive.
        for i in indices:
            lignes[i] = nouvelle
        if not indices:
            lignes.append(nouvelle)
    return "\n".join(lignes) + "\n"


# --------------------------------------------------------------------------- MFILE
def lire_mfile(chemin: Path, brut: bool = False) -> dict[str, tuple[str, str]]:
    """Renvoie {variable: (description, valeur brute)} ; garde la 1re occurrence."""
    valeurs: dict[str, tuple[str, str]] = {}
    for ligne in chemin.read_text(errors="replace").splitlines():
        m = LIGNE_MFILE.match(ligne)
        if m and m["var"] not in valeurs:
            desc = m["desc"].strip("_ ")
            valeurs[m["var"]] = (desc if brut else desc.replace("_", " "), m["val"])
    return valeurs


def solution_finale(mfile: Path) -> dict[str, float]:
    """Valeurs finales des variables d'itération (pour un démarrage à chaud)."""
    mf = lire_mfile(mfile, brut=True)
    return {
        desc: en_float(val)
        for var, (desc, val) in mf.items()
        if re.fullmatch(r"itvar\d{3}", var) and en_float(val) is not None
    }


def en_float(v: str | None) -> float | None:
    try:
        return float(v.replace("D", "E")) if v is not None else None
    except ValueError:
        return None


def analyser(mfile: Path) -> dict:
    mf = lire_mfile(mfile)
    res = {"ifail": en_float(mf.get("ifail", (None, None))[1])}
    for var, nom in GRANDEURS.items():
        res[nom] = en_float(mf.get(var, (None, None))[1])
    contraintes = []
    for var, (desc, val) in mf.items():
        if re.fullmatch(r"ineq_con\d{3}", var):
            marge = en_float(val)  # MFILE : >0 satisfaite, ~0 saturée, <0 violée
            nom = re.sub(r"\s+normalised residue\s*$", "", desc).strip()
            contraintes.append({"id": var, "nom": nom, "marge": marge})
    res["contraintes"] = sorted(contraintes, key=lambda c: c["marge"] if c["marge"] is not None else 9)
    res["actives"] = [c["nom"] for c in contraintes if c["marge"] is not None and abs(c["marge"]) < SEUIL_ACTIF]
    res["proches"] = [c["nom"] for c in contraintes
                      if c["marge"] is not None and SEUIL_ACTIF <= c["marge"] < SEUIL_PROCHE]
    res["violees"] = [c["nom"] for c in contraintes if c["marge"] is not None and c["marge"] < -SEUIL_ACTIF]
    res["solution"] = solution_finale(mfile)
    return res


def bornes_atteintes(out_dat: Path) -> list[str]:
    """Variables d'itération bloquées contre une borne (ex. H = 1,2 max) : ce sont des
    hypothèses qui limitent la solution, au même titre que les contraintes."""
    if not out_dat.exists():
        return []
    motif = re.compile(r"^\s*(\S+)\s+=\s+\S+\s+is at or (below its lower|above its upper) bound")
    trouvees = []
    for ligne in out_dat.read_text(errors="replace").splitlines():
        m = motif.match(ligne)
        if m:
            trouvees.append(f"{m[1]} ({'min' if 'lower' in m[2] else 'max'})")
    return trouvees


# --------------------------------------------------------------------------- exécution
def executer(nom: str, in_dat: str, dossier_runs: Path) -> dict:
    dossier = dossier_runs / nom
    if dossier.exists():
        shutil.rmtree(dossier)
    dossier.mkdir(parents=True)
    fichier = dossier / f"{nom}_IN.DAT"
    fichier.write_text(in_dat)
    debut = time.time()
    try:
        proc = subprocess.run(
            ["process", "-i", fichier.name],
            cwd=dossier, capture_output=True, text=True, timeout=DUREE_MAX_S,
        )
        (dossier / "console.log").write_text(proc.stdout + proc.stderr)
        statut = "ok" if proc.returncode == 0 else f"code_{proc.returncode}"
    except subprocess.TimeoutExpired:
        statut = "timeout"
    duree = round(time.time() - debut, 1)
    mfile = dossier / f"{nom}_MFILE.DAT"
    if not mfile.exists():
        # Diagnostic : dernière ligne utile de la console (erreur d'entrée, exception Python…)
        cons = dossier / "console.log"
        lignes = [l.strip() for l in cons.read_text(errors="replace").splitlines() if l.strip()] if cons.exists() else []
        return {"nom": nom, "statut": statut, "duree_s": duree, "faisable": False,
                "erreur": (lignes[-1][:300] if lignes else "")}
    res = analyser(mfile)
    res["bornes_atteintes"] = bornes_atteintes(dossier / f"{nom}_OUT.DAT")
    console = (dossier / "console.log").read_text(errors="replace") if (dossier / "console.log").exists() else ""
    res["faisable"] = "found a feasible solution" in console and res["ifail"] == 1
    sortie = {"nom": nom, "statut": statut, "duree_s": duree, **res}
    if statut != "ok":
        # Un MFILE partiel peut exister même si PROCESS a planté : garder la fin de la console
        lignes = [l.strip() for l in console.splitlines() if l.strip()]
        sortie["erreur"] = " | ".join(lignes[-3:])[:400]
    return sortie


def construire_configs(spec: dict) -> list[dict]:
    configs = list(spec.get("configs", []))
    grille = spec.get("grille")
    if grille:
        cles = list(grille)
        for valeurs in itertools.product(*(grille[k] for k in cles)):
            params = dict(zip(cles, valeurs))
            nom = "__".join(f"{k.replace('(', '').replace(')', '')}={v}" for k, v in params.items())
            configs.append({"nom": nom, "params": params})
    noms = [c["nom"] for c in configs]
    if len(set(noms)) != len(noms):
        sys.exit("ERREUR : noms de configurations en double")
    return configs


def ecrire_sorties(dossier: Path, resultats: list[dict], spec: dict) -> None:
    resultats.sort(key=lambda r: r["nom"])
    with (dossier / "resultats.jsonl").open("w") as f:
        for r in resultats:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    colonnes = ["nom", "depart_de", "statut", "faisable", "duree_s", *GRANDEURS.values(),
                "actives", "proches", "violees", "bornes_atteintes"]
    with (dossier / "resultats.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=colonnes, extrasaction="ignore")
        w.writeheader()
        for r in resultats:
            ligne = dict(r)
            ligne["actives"] = " | ".join(r.get("actives", []))
            ligne["proches"] = " | ".join(r.get("proches", []))
            ligne["violees"] = " | ".join(r.get("violees", []))
            ligne["bornes_atteintes"] = " | ".join(r.get("bornes_atteintes", []))
            w.writerow(ligne)

    faisables = [r for r in resultats if r.get("faisable")]
    compte = Counter(n for r in faisables for n in r["actives"])
    proches = Counter(n for r in faisables for n in r.get("proches", []))
    lignes = [
        f"# Verrous — {dossier.name}",
        "",
        f"_{spec.get('description', '')}_",
        "",
        f"Configurations : {len(resultats)} · faisables : {len(faisables)} · "
        f"saturée : marge normalisée < {SEUIL_ACTIF} · proche : < {SEUIL_PROCHE}",
        "",
        "| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |",
        "|---|---|---|---|",
    ]
    for nom in sorted(set(compte) | set(proches), key=lambda n: (-compte[n], -proches[n])):
        lignes.append(f"| {nom} | {compte[nom]} | {proches[nom]} | {compte[nom] / max(len(faisables), 1):.0%} |")
    bornes = Counter(b for r in faisables for b in r.get("bornes_atteintes", []))
    if bornes:
        lignes += ["", "## Variables bloquées contre leur borne (hypothèses limitantes)", "",
                   "| Variable (borne) | Nb configs |", "|---|---|"]
        lignes += [f"| {b} | {n} |" for b, n in bornes.most_common()]
    non = [r["nom"] for r in resultats if not r.get("faisable")]
    if non:
        lignes += ["", "## Configurations sans solution faisable", ""] + [f"- {n}" for n in non]
    (dossier / "verrous.md").write_text("\n".join(lignes) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("dossier", type=Path)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    if shutil.which("process") is None:
        sys.exit("ERREUR : commande `process` introuvable (lancer scripts/setup.sh puis activer .venv)")
    dossier = args.dossier.resolve()
    spec = json.loads((dossier / "campagne.json").read_text())
    base = (ICI / spec["base"]).read_text()
    configs = construire_configs(spec)
    print(f"{len(configs)} configurations, {args.workers} en parallèle "
          f"(~90 s chacune sur 1 cœur pour le grand tokamak de référence)")

    # Exécution par vagues : une config avec "depart_de": "<nom>" démarre à chaud depuis
    # la solution finale de <nom> (continuation), donc après elle.
    resultats: list[dict] = []
    faits: dict[str, dict] = {}
    restantes = list(configs)
    while restantes:
        vague = [c for c in restantes if c.get("depart_de") in (None, *faits)]
        if not vague:
            sys.exit(f"ERREUR : dépendances introuvables ou circulaires : {[c['nom'] for c in restantes]}")
        restantes = [c for c in restantes if c not in vague]
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            futurs = {}
            for c in vague:
                params = {}
                depart = c.get("depart_de")
                if depart:
                    if not faits[depart].get("faisable"):
                        print(f"  {c['nom']}: départ {depart} non faisable, démarrage à froid")
                    else:
                        params.update(faits[depart].get("solution", {}))
                params.update(c.get("params", {}))  # les params explicites priment
                futurs[pool.submit(executer, c["nom"], appliquer_params(base, params), dossier / "runs")] = c
            for futur in as_completed(futurs):
                c = futurs[futur]
                r = futur.result()
                r["params"] = c.get("params", {})
                r["depart_de"] = c.get("depart_de")
                resultats.append(r)
                faits[c["nom"]] = r
                print(f"  {r['nom']}: {r['statut']}, faisable={r.get('faisable')}, "
                      f"{r['duree_s']} s, saturées={len(r.get('actives', []))}")
    ecrire_sorties(dossier, resultats, spec)
    print(f"→ {dossier / 'resultats.csv'}\n→ {dossier / 'verrous.md'}")


if __name__ == "__main__":
    main()
