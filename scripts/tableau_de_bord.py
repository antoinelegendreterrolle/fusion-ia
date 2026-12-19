"""Génère le tableau de bord du projet (site/index.html), sans IA, à partir du dépôt.

Sources lues :
  DESK.md      unités, statuts, regroupées par objectif → barres d'avancement
  STATUT.md    « Où on en est » et « Suite prévue », tenus à jour par l'agent
  JOURNAL.md   dernières exécutions
  pistes/tokamak/campagnes/*/   état des campagnes et contraintes saturées
  docs/domaines_a_autoriser.md  actions en attente côté Antoine
  pistes/tokamak/composants.json  textes de la vue 3D (site/tokamak.html, unité S-02)
  --prs FICHIER  (facultatif) JSON de `gh pr list` pour les PR à relire

Usage : python -I scripts/tableau_de_bord.py --sortie site [--prs prs.json]
Bibliothèque standard uniquement.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DEPOT_URL = "https://github.com/antoinelegendreterrolle/fusion-ia"

# Statuts du DESK → (clé, libellé, poids d'avancement)
STATUTS = [
    ("VALIDE", "valide", "Validé", 1.0),
    ("REFUTE", "clos", "Clos (réfuté)", 1.0),
    ("ABANDONNE", "clos", "Clos (abandonné)", 1.0),
    ("A RELIRE", "relire", "Fait, à relire", 0.8),
    ("ATTENTE CALCUL", "calcul", "En attente de calcul", 0.5),
    ("EN COURS", "cours", "En cours", 0.25),
    ("BLOQUE", "bloque", "Bloqué", 0.0),
    ("A FAIRE", "afaire", "À faire", 0.0),
]
SEGMENTS = [  # ordre d'affichage dans les barres (du plus avancé au moins avancé)
    ("valide", "Validé"),
    ("relire", "Fait, à relire"),
    ("calcul", "En attente de calcul"),
    ("cours", "En cours"),
]
LIBELLE = {cle: lib for _, cle, lib, _ in STATUTS}
POIDS = {cle: p for _, cle, _, p in STATUTS}
ID_RE = r"[A-Z]-\d+[a-z]?\d*"
TITRE_UNITE = re.compile(rf"^(#{{3,4}})\s+({ID_RE})\s+·\s+(.*)$")
SOUS_UNITE = re.compile(rf"^-\s+\*\*({ID_RE})\*\*\s*(.*)$")
TITRE_GROUPE = re.compile(r"^(#{2,3})\s+(.*)$")


def statut_de(texte: str) -> str:
    """Premier mot-clé de statut rencontré dans le texte (le plus à gauche)."""
    meilleur = None
    for motcle, cle, _, _ in STATUTS:
        m = re.search(rf"\b{motcle}\b", texte)
        if m and (meilleur is None or m.start() < meilleur[0]):
            meilleur = (m.start(), cle)
    if meilleur:
        return meilleur[1]
    # Tolérance pour les sous-unités écrites « (campagne 014 analysée …) » sans statut explicite
    if re.search(r"analys[ée]e?s?\b", texte):
        return "valide"
    return "afaire"


# --------------------------------------------------------------------------- DESK
def lire_desk(texte: str) -> list[dict]:
    """Renvoie une liste de groupes {nom, unites:[{id, titre, statut, sous:[...]}]}."""
    groupes: list[dict] = []
    niv2 = None
    courant = None
    unite = None
    for ligne in texte.splitlines():
        mu = TITRE_UNITE.match(ligne)
        if mu:
            reste = mu[3]
            morceaux = [m.strip() for m in reste.split(" · ")]
            titre = morceaux[0]
            statut = statut_de(" · ".join(morceaux[1:]))
            md = re.search(r"dépend de\s+(.*)$", reste)
            deps = re.findall(ID_RE, md[1]) if md else []
            unite = {"id": mu[2], "titre": titre, "statut": statut, "sous": [], "deps": deps}
            if courant is None:
                courant = {"nom": niv2 or "Divers", "unites": []}
                groupes.append(courant)
            courant["unites"].append(unite)
            continue
        mg = TITRE_GROUPE.match(ligne)
        if mg:
            niveau, nom = len(mg[1]), mg[2].strip()
            if niveau == 2:
                niv2 = nom
                courant = {"nom": nom, "unites": []}
            else:
                court = re.split(r"\s+[—(]", niv2 or "")[0]
                courant = {"nom": f"{court} · {nom}", "unites": []}
            groupes.append(courant)
            unite = None
            continue
        ms = SOUS_UNITE.match(ligne)
        if ms and unite is not None and ms[1].startswith(unite["id"]) and ms[1] != unite["id"]:
            corps = ms[2]
            m_it = re.match(r"\*\((.*?)\)\*", corps)
            statut = statut_de(m_it[1]) if m_it else "afaire"
            titre = re.sub(r"^\*\(.*?\)\*\s*", "", corps)
            titre = re.split(r"(?<=[a-zé\)])\s*[:.]\s", titre, maxsplit=1)[0][:110]
            unite["sous"].append({"id": ms[1], "titre": titre, "statut": statut})
    return [g for g in groupes if g["unites"]]


def avancement_unite(u: dict) -> float:
    if u["statut"] in ("valide", "clos") or not u["sous"]:
        return POIDS[u["statut"]]
    return sum(POIDS[s["statut"]] for s in u["sous"]) / len(u["sous"])


def repartition(unites: list[dict]) -> dict[str, float]:
    """Part de chaque statut dans un groupe, sous-unités comprises (chaque unité pèse 1)."""
    parts = Counter()
    for u in unites:
        if u["sous"] and u["statut"] not in ("valide", "clos"):
            for s in u["sous"]:
                parts[s["statut"]] += 1 / len(u["sous"])
        else:
            parts[u["statut"]] += 1
    parts["valide"] += parts.pop("clos", 0)
    return parts


# --------------------------------------------------------------------------- JOURNAL
def lire_journal(texte: str) -> list[dict]:
    entrees = []
    for bloc in re.split(r"(?m)^## ", texte)[1:]:
        lignes = bloc.splitlines()
        tete = lignes[0]
        m = re.match(r"(\d{4}-\d{2}-\d{2})(?:\s+(\d{1,2}:\d{2}))?\s*—\s*(.*)", tete)
        if not m:
            continue
        corps = "\n".join(lignes[1:])

        def champ(nom):
            mm = re.search(rf"(?ms)^- {nom}\s*:\s*(.*?)(?=^- [A-ZÉ][^:\n]{{2,40}}:|\Z)", corps)
            return re.sub(r"\s+", " ", mm[1]).strip() if mm else ""

        entrees.append({
            "date": m[1], "heure": m[2] or "", "titre": m[3].strip(),
            "conclusion": champ("Conclusion"), "suite": champ("Suite proposée"),
        })
    return entrees


def lire_statut(chemin: Path) -> dict:
    if not chemin.exists():
        return {}
    texte = chemin.read_text(encoding="utf-8")
    res = {}
    m = re.search(r"(?mi)^Mis à jour\s*:\s*(.+)$", texte)
    res["maj"] = m[1].strip() if m else ""
    for cle, titre in (("ou", r"Où on en est"), ("suite", r"Suite prévue")):
        mm = re.search(rf"(?ms)^##\s+{titre}\s*\n(.*?)(?=^##\s|\Z)", texte)
        res[cle] = mm[1].strip() if mm else ""
    return res


# --------------------------------------------------------------------------- campagnes
def lire_campagnes(dossier: Path) -> list[dict]:
    res = []
    for d in sorted(p for p in dossier.iterdir() if p.is_dir()):
        if not (d / "campagne.json").exists():
            continue
        try:
            spec = json.loads((d / "campagne.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            spec = {}
        lignes = []
        if (d / "resultats.jsonl").exists():
            for l in (d / "resultats.jsonl").read_text(encoding="utf-8").splitlines():
                try:
                    lignes.append(json.loads(l))
                except json.JSONDecodeError:
                    pass
        if (d / "ECHEC_CI.md").exists():
            etat = "echec"
        elif (d / "resultats.csv").exists():
            etat = "analysee" if (d / "analyse.md").exists() else "aanalyser"
        else:
            etat = "attente"
        nb_cfg = len(spec.get("configs", []))
        if spec.get("grille"):
            n = 1
            for v in spec["grille"].values():
                n *= len(v)
            nb_cfg += n
        res.append({
            "nom": d.name,
            "numero": d.name.split("_")[0],
            "description": spec.get("description", ""),
            "etat": etat,
            "nb": len(lignes) or nb_cfg,
            "faisables": sum(1 for r in lignes if r.get("faisable")),
            "lignes": lignes,
            "base": spec.get("base", ""),
        })
    return res


def verrous_frequents(campagnes: list[dict], n: int = 10) -> tuple[list[tuple[str, int]], int]:
    compte = Counter()
    total = 0
    for c in campagnes:
        # Seulement le grand tokamak de référence (les campagnes SPARC/ITER sont d'autres machines),
        # sans 002 (test de la chaîne, doublon de 001).
        if c["numero"] == "002" or "large_tokamak" not in c["base"]:
            continue
        for r in c["lignes"]:
            if r.get("faisable") and r.get("actives") is not None:
                total += 1
                for nom in r["actives"]:
                    if not nom.lower().startswith("net electric power"):  # objectif imposé, pas un verrou
                        compte[nom] += 1
    return compte.most_common(n), total


def domaines_en_attente(chemin: Path) -> int:
    if not chemin.exists():
        return 0
    return sum(1 for l in chemin.read_text(encoding="utf-8").splitlines()
               if l.startswith("|") and not l.startswith("| Domaine") and not re.match(r"^\|\s*-", l))


# --------------------------------------------------------------------------- vue 3D (S-02)
def statuts_par_id(desk: list[dict]) -> dict[str, dict]:
    res = {}
    for g in desk:
        for u in g["unites"]:
            res[u["id"]] = {"titre": u["titre"], "statut": u["statut"], "av": avancement_unite(u)}
            for s in u["sous"]:
                res[s["id"]] = {"titre": s["titre"], "statut": s["statut"], "av": POIDS[s["statut"]]}
    return res


def construire_tokamak(desk, statut, campagnes, genere_le) -> tuple[str, list[str]]:
    """Page 3D : textes de composants.json + statuts recalculés depuis le DESK.
    Renvoie (html, avertissements). Le gabarit est scripts/gabarit_tokamak.html."""
    donnees = json.loads((RACINE / "pistes" / "tokamak" / "composants.json").read_text(encoding="utf-8"))
    ids = statuts_par_id(desk)
    avert = []
    cites = set(donnees.get("hors_maquette", {}))  # unités volontairement hors maquette
    for c in donnees["composants"]:
        unites = []
        for uid in c.get("unites", []):
            cites.add(uid)
            if uid not in ids:
                avert.append(f"composants.json : unité {uid} ({c['id']}) absente du DESK")
                continue
            u = ids[uid]
            unites.append({"id": uid, "titre": u["titre"], "statut": u["statut"],
                           "libelle": LIBELLE[u["statut"]], "av": u["av"]})
        c["unites"] = unites
        c["nv"] = sum(1 for u in unites if u["statut"] in ("valide", "clos"))
        c["pct"] = round(100 * sum(u["av"] for u in unites) / len(unites)) if unites else 0
        c["st"] = "no" if not any(u["av"] > 0 for u in unites) else ("ok" if c["pct"] >= 60 else "wip")
    oublies = [i for i in ids if re.match(r"[AV]-\d", i) and i not in cites
               and ids[i]["statut"] not in ("valide", "clos")]
    if oublies:
        avert.append("unités ouvertes du DESK rattachées à aucun composant : " + ", ".join(sorted(oublies)))
    donnees.update({
        "nb_campagnes": sum(1 for c in campagnes if c["etat"] in ("analysee", "aanalyser")),
        "suite_html": md_bloc(statut.get("suite", "")) if statut.get("suite") else "",
        "maj_statut": statut.get("maj", ""), "maj_json": donnees.get("mis_a_jour", ""),
        "genere_le": genere_le,
    })
    js = json.dumps(donnees, ensure_ascii=False).replace("</", "<\\/")
    gabarit = (RACINE / "scripts" / "gabarit_tokamak.html").read_text(encoding="utf-8")
    return gabarit.replace("/*DONNEES*/null", js, 1), avert


# --------------------------------------------------------------------------- HTML
E = html.escape


def md_inline(texte: str) -> str:
    t = E(texte)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t


def md_bloc(texte: str) -> str:
    """Markdown minimal : paragraphes et listes à puces."""
    sortie, liste = [], []
    for l in texte.splitlines():
        if re.match(r"^\s*[-*]\s+", l):
            liste.append(f"<li>{md_inline(re.sub(r'^\s*[-*]\s+', '', l))}</li>")
            continue
        if liste:
            sortie.append("<ul>" + "".join(liste) + "</ul>")
            liste = []
        if l.strip():
            sortie.append(f"<p>{md_inline(l.strip())}</p>")
    if liste:
        sortie.append("<ul>" + "".join(liste) + "</ul>")
    return "\n".join(sortie)


def barre(parts: dict[str, float], total: float, details: list[str]) -> str:
    segs = []
    for cle, lib in SEGMENTS:
        v = parts.get(cle, 0)
        if v <= 0:
            continue
        pct = 100 * v / total
        noms = details_par_statut(details, cle)
        tip = f"{lib} : {v:.1f} unité(s)".replace(".0 ", " ")
        if noms:
            tip += " — " + ", ".join(noms)
        segs.append(f'<span class="seg s-{cle}" style="width:{pct:.2f}%" data-tip="{E(tip)}"></span>')
    return f'<div class="track" role="img">{"".join(segs)}</div>'


def details_par_statut(details, cle):
    return [d[1] for d in details if d[0] == cle]


def pastille(statut: str) -> str:
    return f'<span class="pill p-{statut}">{E(LIBELLE.get(statut, statut))}</span>'


ETATS_CAMPAGNE = {
    "attente": ("En calcul", "p-calcul"),
    "aanalyser": ("À analyser", "p-relire"),
    "analysee": ("Analysée", "p-valide"),
    "echec": ("Échec du calcul", "p-bloque"),
}


def construire_html(desk, statut, journal, campagnes, verrous, nb_faisables_total,
                    prs, nb_domaines, genere_le) -> str:
    objectifs = [g for g in desk if not g["nom"].startswith("Décisions")]
    decisions = [u for g in desk if g["nom"].startswith("Décisions") for u in g["unites"]]

    # Indicateurs
    toutes = [u for g in objectifs for u in g["unites"]]
    nb_valides = sum(1 for u in toutes if u["statut"] in ("valide", "clos"))
    av_global = 100 * sum(avancement_unite(u) for u in toutes) / max(len(toutes), 1)
    nb_cfg = sum(len(c["lignes"]) for c in campagnes)
    nb_faisables = sum(c["faisables"] for c in campagnes)
    calculees = sum(1 for c in campagnes if c["etat"] in ("analysee", "aanalyser"))
    analysees = sum(1 for c in campagnes if c["etat"] == "analysee")
    derniere = journal[-1] if journal else None

    # Barres par objectif
    lignes_obj = []
    for g in objectifs:
        parts = repartition(g["unites"])
        total = len(g["unites"])
        av = 100 * sum(avancement_unite(u) for u in g["unites"]) / total
        details = []
        items = []
        for u in g["unites"]:
            if u["sous"] and u["statut"] not in ("valide", "clos"):
                for s in u["sous"]:
                    details.append((s["statut"] if s["statut"] != "clos" else "valide", s["id"]))
            else:
                details.append((u["statut"] if u["statut"] != "clos" else "valide", u["id"]))
            sous = ""
            if u["sous"]:
                sous = "<ul class='sous'>" + "".join(
                    f"<li><span class='uid'>{E(s['id'])}</span> {E(s['titre'])} {pastille(s['statut'])}</li>"
                    for s in u["sous"]) + "</ul>"
            items.append(f"<li><span class='uid'>{E(u['id'])}</span> {E(u['titre'])} "
                         f"{pastille(u['statut'])}{sous}</li>")
        lignes_obj.append(f"""
        <details class="objectif">
          <summary>
            <span class="obj-nom">{E(g['nom'])}</span>
            <span class="obj-chiffre">{av:.0f} %</span>
            {barre(parts, total, details)}
            <span class="obj-sous">{sum(1 for u in g['unites'] if u['statut'] in ('valide','clos'))} / {total} unités validées · détail</span>
          </summary>
          <ul class="unites">{''.join(items)}</ul>
        </details>""")

    legende = "".join(f'<span class="leg"><span class="sw s-{c}"></span>{E(l)}</span>' for c, l in SEGMENTS)
    legende += '<span class="leg"><span class="sw s-afaire"></span>À faire</span>'

    # Résumé et suite
    if statut.get("ou"):
        resume_html = md_bloc(statut["ou"])
        suite_html = md_bloc(statut.get("suite", ""))
        source_resume = f"Rédigé par l'agent · mis à jour {E(statut.get('maj', ''))}"
    elif derniere:
        resume_html = f"<p>{md_inline(derniere['conclusion'])}</p>"
        suite_html = f"<p>{md_inline(derniere['suite'])}</p>"
        source_resume = f"Repris de la dernière entrée du journal ({E(derniere['date'])})"
    else:
        resume_html = suite_html = "<p>—</p>"
        source_resume = ""

    # Actions pour Antoine
    actions = []
    statut_par_id = {u["id"]: u["statut"] for g in desk for u in g["unites"]}
    for u in decisions:
        if u["statut"] in ("valide", "clos"):
            continue
        en_attente = [d for d in u.get("deps", []) if statut_par_id.get(d) not in ("valide", "clos")]
        if en_attente:
            continue  # la décision n'est pas encore à prendre : ses unités préalables ne sont pas validées
        actions.append(f"<li><strong>Décision {E(u['id'])}</strong> : {E(u['titre'])}</li>")
    for pr in prs:
        if "VÉRIFIER" in pr.get("title", "").upper():
            actions.append(f"<li><strong>PR à relire</strong> : <a href='{E(pr.get('url', '#'))}'>{E(pr['title'])}</a></li>")
    if nb_domaines:
        actions.append(f"<li><strong>{nb_domaines} domaine(s)</strong> demandé(s) par l'agent : "
                       f"<a href='{DEPOT_URL}/blob/main/docs/domaines_a_autoriser.md'>domaines_a_autoriser.md</a></li>")
    for c in campagnes:
        if c["etat"] == "echec":
            actions.append(f"<li><strong>Campagne {E(c['numero'])}</strong> en échec (l'agent la traitera à sa prochaine exécution)</li>")
    actions_html = "<ul>" + "".join(actions) + "</ul>" if actions else "<p class='muted'>Rien en attente.</p>"

    # Verrous fréquents
    if verrous and nb_faisables_total:
        max_v = verrous[0][1]
        lignes_v = "".join(
            f"<div class='vrow' data-tip='{E(nom)} : saturée dans {n} configuration(s) faisable(s) sur {nb_faisables_total}'>"
            f"<span class='vnom'>{E(nom)}</span>"
            f"<span class='vtrack'><span class='vbar' style='width:{100 * n / max_v:.1f}%'></span></span>"
            f"<span class='vval'>{100 * n / nb_faisables_total:.0f} %</span></div>"
            for nom, n in verrous)
        verrous_html = (f"<p class='muted'>Grand tokamak de référence : part des {nb_faisables_total} configurations "
                        f"faisables (toutes campagnes de cartographie) où chaque contrainte sature. "
                        f"La puissance nette, imposée par construction, est exclue. "
                        f"Provisoire tant que la chaîne n'est pas validée sur ITER (A-03).</p>"
                        f"<div class='vchart'>{lignes_v}</div>")
    else:
        verrous_html = "<p class='muted'>Pas encore de configuration faisable.</p>"

    # Campagnes
    lignes_c = []
    for c in reversed(campagnes):
        lib, cls = ETATS_CAMPAGNE[c["etat"]]
        desc = re.sub(r"\s+", " ", c["description"])
        desc = (desc[:170] + "…") if len(desc) > 170 else desc
        fais = f"{c['faisables']} / {c['nb']}" if c["lignes"] else f"— / {c['nb']}"
        lien = f"{DEPOT_URL}/tree/main/pistes/tokamak/campagnes/{c['nom']}"
        lignes_c.append(f"<tr><td><a href='{lien}'>{E(c['numero'])}</a></td><td>{E(desc)}</td>"
                        f"<td class='num'>{fais}</td><td><span class='pill {cls}'>{lib}</span></td></tr>")

    # Journal
    lignes_j = "".join(
        f"<li><div class='jtete'><span class='jdate'>{E(e['date'])} {E(e['heure'])}</span> {md_inline(e['titre'])}</div>"
        f"<div class='jconc'>{md_inline(e['conclusion']) if e['conclusion'] else ''}</div></li>"
        for e in reversed(journal[-6:]))

    return GABARIT.format(
        genere_le=E(genere_le),
        depot=DEPOT_URL,
        av_global=f"{av_global:.0f}",
        nb_valides=nb_valides, nb_unites=len(toutes),
        calculees=calculees, analysees=analysees, nb_campagnes=len(campagnes),
        nb_cfg=nb_cfg, nb_faisables=nb_faisables,
        derniere_date=E(f"{derniere['date']} {derniere['heure']}".strip()) if derniere else "—",
        derniere_titre=md_inline(derniere["titre"]) if derniere else "",
        legende=legende,
        objectifs="".join(lignes_obj),
        resume=resume_html, suite=suite_html, source_resume=source_resume,
        actions=actions_html,
        verrous=verrous_html,
        campagnes="".join(lignes_c),
        journal=lignes_j,
    )


GABARIT = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>fusion-ia — tableau de bord</title>
<style>
:root {{
  color-scheme: light;
  --page: #f9f9f9; --surface: #ffffff; --surface-2: #efefef; --bord: #e2e2e2;
  --ink: #191919; --ink-2: #666666; --lien: #1b64be;
  --s-valide: #0f4a96; --s-relire: #2370cd; --s-calcul: #519ced; --s-cours: #84b9f3;
  --barre: #257de0;
  --good: #0aac23; --warn: #fbb315; --crit: #dc3c3d;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    color-scheme: dark;
    --page: #0b0b0b; --surface: #191919; --surface-2: #383838; --bord: #2c2c2c;
    --ink: #efefef; --ink-2: #9c9c9c; --lien: #84b9f3;
    --s-valide: #84b9f3; --s-relire: #519ced; --s-calcul: #2370cd; --s-cours: #1757ac;
    --barre: #338ced;
  }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--page); color: var(--ink);
  font: 15px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
a {{ color: var(--lien); }}
code {{ font-size: .9em; background: var(--surface-2); padding: 0 .3em; border-radius: 4px; }}
.page {{ max-width: 1080px; margin: 0 auto; padding: 28px 20px 60px; }}
header h1 {{ margin: 0; font-size: 26px; letter-spacing: -.01em; }}
header p {{ margin: 4px 0 0; color: var(--ink-2); }}
.carte {{ background: var(--surface); border: 1px solid var(--bord); border-radius: 12px; padding: 18px 20px; margin-top: 18px; }}
.carte h2 {{ margin: 0 0 12px; font-size: 17px; }}
.muted {{ color: var(--ink-2); font-size: 13px; margin: 0 0 10px; }}
.tuiles {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; margin-top: 18px; }}
.tuile {{ background: var(--surface); border: 1px solid var(--bord); border-radius: 12px; padding: 14px 16px; }}
.tuile .val {{ font-size: 30px; font-weight: 650; letter-spacing: -.02em; font-variant-numeric: tabular-nums; }}
.tuile .lib {{ color: var(--ink-2); font-size: 13px; }}
.tuile .sub {{ color: var(--ink-2); font-size: 12px; margin-top: 2px; }}
.legende {{ display: flex; flex-wrap: wrap; gap: 14px; color: var(--ink-2); font-size: 12px; margin-bottom: 8px; }}
.leg {{ display: inline-flex; align-items: center; gap: 6px; }}
.sw {{ width: 12px; height: 12px; border-radius: 3px; display: inline-block; }}
.s-valide {{ background: var(--s-valide); }} .s-relire {{ background: var(--s-relire); }}
.s-calcul {{ background: var(--s-calcul); }} .s-cours {{ background: var(--s-cours); }}
.s-afaire {{ background: var(--surface-2); }}
.objectif {{ border-top: 1px solid var(--bord); }}
.objectif:first-of-type {{ border-top: 0; }}
.objectif summary {{ list-style: none; cursor: pointer; display: grid;
  grid-template-columns: 1fr auto; gap: 4px 12px; padding: 12px 0; }}
.objectif summary::-webkit-details-marker {{ display: none; }}
.obj-nom {{ font-weight: 600; }}
.obj-chiffre {{ font-variant-numeric: tabular-nums; font-weight: 600; }}
.obj-sous {{ grid-column: 1 / -1; color: var(--ink-2); font-size: 12px; }}
.track {{ grid-column: 1 / -1; display: flex; gap: 2px; height: 12px; background: var(--surface-2);
  border-radius: 6px; overflow: hidden; }}
.seg {{ height: 100%; }}
.seg:first-child {{ border-radius: 6px 0 0 6px; }}
.unites {{ margin: 0 0 12px; padding-left: 18px; }}
.unites li {{ margin: 4px 0; }}
.sous {{ padding-left: 18px; font-size: 13px; }}
.uid {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12px; color: var(--ink-2); margin-right: 4px; }}
.pill {{ display: inline-block; font-size: 11px; padding: 1px 8px; border-radius: 999px; margin-left: 4px;
  border: 1px solid var(--bord); color: var(--ink-2); white-space: nowrap; }}
.p-valide {{ border-color: var(--s-valide); color: var(--ink); }}
.p-valide::before {{ content: "✓ "; }}
.p-relire::before {{ content: "◐ "; }} .p-calcul::before {{ content: "⧗ "; }}
.p-cours::before {{ content: "▸ "; }} .p-bloque {{ border-color: var(--crit); }} .p-bloque::before {{ content: "⚠ "; }}
.deux {{ display: grid; grid-template-columns: 3fr 2fr; gap: 18px; }}
.deux .carte {{ margin-top: 0; }}
@media (max-width: 760px) {{ .deux {{ grid-template-columns: 1fr; }} }}
.resume p, .resume ul {{ margin: 0 0 8px; }}
.vchart {{ display: grid; gap: 6px; }}
.vrow {{ display: grid; grid-template-columns: minmax(160px, 38%) 1fr 44px; gap: 10px; align-items: center; font-size: 13px; }}
.vnom {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
.vtrack {{ height: 10px; }}
.vbar {{ display: block; height: 100%; background: var(--barre); border-radius: 0 4px 4px 0; }}
.vval {{ text-align: right; font-variant-numeric: tabular-nums; color: var(--ink-2); }}
table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
th {{ text-align: left; color: var(--ink-2); font-weight: 500; border-bottom: 1px solid var(--bord); padding: 6px 8px; }}
td {{ border-bottom: 1px solid var(--bord); padding: 7px 8px; vertical-align: top; }}
td.num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
.journal {{ list-style: none; margin: 0; padding: 0; }}
.journal li {{ padding: 10px 0; border-top: 1px solid var(--bord); }}
.journal li:first-child {{ border-top: 0; }}
.jdate {{ color: var(--ink-2); font-variant-numeric: tabular-nums; margin-right: 6px; }}
.jtete {{ font-weight: 600; }}
.jconc {{ color: var(--ink-2); font-size: 13px; margin-top: 2px; }}
footer {{ color: var(--ink-2); font-size: 12px; margin-top: 24px; }}
#tip {{ position: fixed; pointer-events: none; background: var(--ink); color: var(--surface); font-size: 12px;
  padding: 6px 9px; border-radius: 6px; max-width: 320px; opacity: 0; transition: opacity .1s; z-index: 10; }}
</style>
</head>
<body>
<div class="page">
<header>
  <h1>fusion-ia</h1>
  <p>Comprendre les verrous de la fusion en simulant un tokamak par couches, avec des agents IA aux heures creuses.
     · <a href="{depot}">dépôt GitHub</a> · <a href="tokamak.html"><b>vue 3D du tokamak</b></a></p>
</header>

<div class="tuiles">
  <div class="tuile"><div class="lib">Avancement global</div><div class="val">{av_global} %</div>
    <div class="sub">{nb_valides} unités validées sur {nb_unites}</div></div>
  <div class="tuile"><div class="lib">Campagnes de simulation</div><div class="val">{calculees}</div>
    <div class="sub">calculées sur {nb_campagnes} · {analysees} analysées</div></div>
  <div class="tuile"><div class="lib">Configurations simulées</div><div class="val">{nb_cfg}</div>
    <div class="sub">dont {nb_faisables} faisables</div></div>
  <div class="tuile"><div class="lib">Dernière exécution de l'agent</div><div class="val" style="font-size:19px;padding-top:8px">{derniere_date}</div>
    <div class="sub">{derniere_titre}</div></div>
</div>

<section class="carte">
  <h2>Avancement par objectif</h2>
  <div class="legende">{legende}</div>
  {objectifs}
</section>

<div class="deux" style="margin-top:18px">
  <section class="carte resume">
    <h2>Où on en est</h2>
    {resume}
    <h2 style="margin-top:16px">Suite prévue</h2>
    {suite}
    <p class="muted" style="margin-top:12px">{source_resume}</p>
  </section>
  <section class="carte">
    <h2>À faire de ton côté</h2>
    {actions}
  </section>
</div>

<section class="carte">
  <h2>Contraintes qui saturent le plus souvent</h2>
  {verrous}
</section>

<section class="carte">
  <h2>Campagnes</h2>
  <table>
    <thead><tr><th>N°</th><th>Question</th><th style="text-align:right">Faisables</th><th>État</th></tr></thead>
    <tbody>{campagnes}</tbody>
  </table>
</section>

<section class="carte">
  <h2>Dernières exécutions</h2>
  <ul class="journal">{journal}</ul>
</section>

<footer>Page générée automatiquement le {genere_le} (heure de Paris) à partir du dépôt, sans IA :
  à chaque push sur <code>main</code>, après chaque calcul, et chaque matin.</footer>
</div>
<div id="tip" role="tooltip"></div>
<script>
(function () {{
  var tip = document.getElementById('tip');
  document.addEventListener('mouseover', function (e) {{
    var el = e.target.closest('[data-tip]');
    if (!el) {{ tip.style.opacity = 0; return; }}
    tip.textContent = el.getAttribute('data-tip'); tip.style.opacity = 1;
  }});
  document.addEventListener('mousemove', function (e) {{
    var x = Math.min(e.clientX + 14, window.innerWidth - tip.offsetWidth - 8);
    tip.style.left = x + 'px'; tip.style.top = (e.clientY + 16) + 'px';
  }});
}})();
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sortie", type=Path, default=RACINE / "site")
    parser.add_argument("--prs", type=Path, default=None)
    args = parser.parse_args()

    desk = lire_desk((RACINE / "DESK.md").read_text(encoding="utf-8"))
    statut = lire_statut(RACINE / "STATUT.md")
    journal = lire_journal((RACINE / "JOURNAL.md").read_text(encoding="utf-8"))
    campagnes = lire_campagnes(RACINE / "pistes" / "tokamak" / "campagnes")
    verrous, nb_f = verrous_frequents(campagnes)
    prs = []
    if args.prs and args.prs.exists():
        try:
            prs = json.loads(args.prs.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            prs = []
    try:
        from zoneinfo import ZoneInfo
        maintenant = dt.datetime.now(ZoneInfo("Europe/Paris"))
    except Exception:  # noqa: BLE001
        maintenant = dt.datetime.now()
    page = construire_html(desk, statut, journal, campagnes, verrous, nb_f, prs,
                           domaines_en_attente(RACINE / "docs" / "domaines_a_autoriser.md"),
                           maintenant.strftime("%d/%m/%Y à %H:%M"))
    args.sortie.mkdir(parents=True, exist_ok=True)
    (args.sortie / "index.html").write_text(page, encoding="utf-8")
    print(f"→ {args.sortie / 'index.html'} ({len(page) // 1024} Ko)")
    try:
        vue, avert = construire_tokamak(desk, statut, campagnes, maintenant.strftime("%d/%m/%Y à %H:%M"))
    except (OSError, json.JSONDecodeError, KeyError) as err:  # la vue 3D ne doit jamais bloquer le tableau de bord
        print(f"! vue 3D non générée : {err}")
    else:
        (args.sortie / "tokamak.html").write_text(vue, encoding="utf-8")
        print(f"→ {args.sortie / 'tokamak.html'} ({len(vue) // 1024} Ko)")
        for a in avert:
            print(f"! {a}")


if __name__ == "__main__":
    main()
