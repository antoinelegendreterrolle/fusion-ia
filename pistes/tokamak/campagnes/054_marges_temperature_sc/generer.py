"""Génère campagne.json de la campagne 054 (A-05a8). Lancer : python -I generer.py

Les marges en température des supraconducteurs, saisies correctement. Dans la base
`large_tokamak_rr10_IN.DAT`, `tmargmin = 1.5` ; PROCESS v3.4.2 (`process/core/init.py`) remplace alors
`temp_tf_superconductor_margin_min` ET `temp_cs_superconductor_margin_min` par `tmargmin` et ignore
les valeurs saisies (c'est pourquoi la chaîne `c60_*` de 053 n'a pas bougé). Ici : `tmargmin = 0`
(le contrôle « > 1e-4 » n'est plus déclenché) et les deux marges saisies séparément.
Contraintes : c36 (TF, `temp_tf_superconductor_margin` >= min) et c60 (CS) ; `i_plant_availability` 0
dans la base, donc les marges n'entrent pas dans la disponibilité.

Départs : solutions de 053 relues dans son resultats.jsonl et injectées comme valeurs de départ
(même mécanisme que 051/053) : `ctl` (= 051/tout_130), `cs_150` (Tresca du CS ×1,5), `csq2_5`
(Tresca ×1,5 et q95 ≥ 2,5, branche Pinj 200 MW).
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
R053 = {d["nom"]: d for d in map(json.loads, (ICI.parent / "053_cs_q95_depuis_tout130" / "resultats.jsonl").read_text().splitlines())}
MARGES = [1.35, 1.2, 1.05, 0.75]   # K (base : 1,5 K pour les deux)
cfgs = []


def m(tf, cs):
    return {"tmargmin": 0.0, "temp_tf_superconductor_margin_min": tf, "temp_cs_superconductor_margin_min": cs}


def racine(nom, src):
    d = R053[src]
    cfgs.append({"nom": nom, "params": {**d["params"], **d["solution"], **m(1.5, 1.5)}})


def chaine(prefixe, dep, src, marge):
    prec = dep
    for x in MARGES:
        nom = f"{prefixe}_{round(x * 100):03d}"
        cfgs.append({"nom": nom, "depart_de": prec, "params": {**R053[src]["params"], **marge(x)}})
        prec = nom


racine("ctl", "ctl")              # contrôle : doit redonner 053/ctl (R0 8,162017 m) -> le basculement tmargmin est neutre
chaine("cs", "ctl", "ctl", lambda x: m(1.5, x))   # marge du CS seule
chaine("tf", "ctl", "ctl", lambda x: m(x, 1.5))   # marge du TF seule
chaine("mb", "ctl", "ctl", lambda x: m(x, x))     # les deux
racine("t150", "cs_150")          # contrôle : 053/cs_150 (R0 7,960237 m)
chaine("tb", "t150", "cs_150", lambda x: m(x, x))
racine("q25", "csq2_5")           # contrôle : 053/csq2_5 (R0 7,610629 m)
chaine("qb", "q25", "csq2_5", lambda x: m(x, x))
# Départs parallèles (indépendance au chemin)
cfgs.append({"nom": "mb_075_dir", "depart_de": "ctl", "params": {**R053["ctl"]["params"], **m(0.75, 0.75)}})
cfgs.append({"nom": "qb_075_dir", "depart_de": "q25", "params": {**R053["csq2_5"]["params"], **m(0.75, 0.75)}})

spec = {
    "base": "references/large_tokamak_rr10_IN.DAT",
    "description": (
        "A-05a8 (Nb3Sn, base rr 1,0). En 051 et 053, les marges en temperature des supraconducteurs TF (c36) et CS (c60) "
        "sont saturees partout a 1,5 K ; la chaine c60_* de 053 etait sans effet car tmargmin = 1.5 de la base ecrase "
        "les deux marges saisies (PROCESS v3.4.2 core/init.py). Ici tmargmin = 0 et les marges sont saisies separement, "
        "1,5 -> 0,75 K. Question : la marge du CS seule, celle du TF seule, puis les deux, commandent-elles R0 et le champ "
        "crete B_pk ? B_pk monte-t-il au-dessus de 12 T ? Departs : 053/ctl (= 051/tout_130), 053/cs_150 (Tresca CS x1,5), "
        "053/csq2_5 (Tresca x1,5 et q95 2,5). Controles ctl, t150, q25 a 1,5 K (doivent redonner 053) ; departs paralleles "
        "mb_075_dir, qb_075_dir. Si B_pk reste sous 12 T, la ligne << champ TF >> est close pour le Nb3Sn sur cette base. "
        "Reponse provisoire."
    ),
    "configs": cfgs,
}
noms = [c["nom"] for c in cfgs]
assert len(noms) == len(set(noms))
(ICI / "campagne.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
print(len(cfgs), "configurations")
