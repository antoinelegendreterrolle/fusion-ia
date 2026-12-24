"""A-05i13 : audit de la limite de beta dans toutes les campagnes (sans calcul).

Lit chaque campagnes/*/resultats.jsonl et, pour chaque configuration faisable, la marge
de la contrainte 24 (« <beta> upper limit »). Toutes les bases portent beta_norm_max = 3.0
sans i_beta_norm_max : PROCESS v3.4.2 applique 4 x l_i = 3,6 (058/analyse.md, § 3).
Avec marge = 1 - beta/beta_max (vérifié ici sur 058 : k_c7, marge 0,33 pour betaN
thermique 2,422 / 3,6), un point aurait violé la limite « 3,0 » si marge < 1 - 3,0/3,6.
Usage : python -I audit_beta.py > audit_beta.txt (depuis ce dossier).
"""
import glob, json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
CAMP = os.path.join(ICI, "..", "..", "campagnes")
SEUIL_SAT = 1e-3          # marge < 1e-3 : contrainte saturée
SEUIL_30 = 1 - 3.0 / 3.6  # 0,1667 : aurait violé une limite 3,0

def lire(fichier):
    with open(fichier) as f:
        for ligne in f:
            ligne = ligne.strip()
            if ligne:
                yield json.loads(ligne)

total = {"faisables": 0, "sat": 0, "sous30": 0}
camp_sat, camp_30 = [], []
print(f"{'campagne':42s} {'fais':>5s} {'b24':>5s} {'sat':>4s} {'<1/6':>5s} {'marge min':>10s} {'betaN@min':>9s}  point")
for d in sorted(glob.glob(os.path.join(CAMP, "*", "resultats.jsonl"))):
    nom_c = os.path.basename(os.path.dirname(d))
    n_f = n_b = n_sat = n_30 = 0
    mmin, pmin, bmin = None, "", None
    for r in lire(d):
        if r.get("statut") != "ok" or r.get("faisable") is False:
            continue
        if r.get("faisable") is None and r.get("ifail") not in (1, 1.0):
            continue
        n_f += 1
        m = None
        for c in r.get("contraintes", []) or []:
            if c.get("id") == "ineq_con024":
                m = c.get("marge")
        if m is None:
            continue
        n_b += 1
        if m < SEUIL_SAT:
            n_sat += 1
        if m < SEUIL_30:
            n_30 += 1
        if mmin is None or m < mmin:
            mmin, pmin, bmin = m, r.get("nom"), r.get("betaN")
    total["faisables"] += n_f; total["sat"] += n_sat; total["sous30"] += n_30
    if n_sat: camp_sat.append(nom_c)
    if n_30: camp_30.append(nom_c)
    ms = f"{mmin:10.4f}" if mmin is not None else f"{'-':>10s}"
    bs = f"{bmin:9.3f}" if bmin is not None else f"{'-':>9s}"
    print(f"{nom_c:42s} {n_f:5d} {n_b:5d} {n_sat:4d} {n_30:5d} {ms} {bs}  {pmin}")
print()
print(f"seuil de saturation : marge < {SEUIL_SAT} ; seuil « 3,0 » : marge < {SEUIL_30:.4f}")
print(f"total faisables : {total['faisables']} ; beta saturée : {total['sat']} ; marge < 1/6 : {total['sous30']}")
print("campagnes avec beta saturée :", ", ".join(camp_sat))
print("campagnes avec au moins un point sous la limite 3,0 :", ", ".join(camp_30))

# Détail : points sous le seuil « 3,0 » (hors 056, 058, 059 déjà analysées pour beta)
print()
print("Détail des points à marge < 1/6 (007, 011, 014, 037, 044, 048) :")
for c in ("007", "011", "014", "037", "044", "048"):
    for d in glob.glob(os.path.join(CAMP, c + "_*", "resultats.jsonl")):
        for r in lire(d):
            if r.get("statut") != "ok" or r.get("faisable") is False:
                continue
            m = next((x.get("marge") for x in r.get("contraintes", []) or [] if x.get("id") == "ineq_con024"), None)
            if m is not None and m < SEUIL_30:
                bn = r.get("betaN")
                bth = 3.6 * (1 - m)
                print(f"  {c} {r.get('nom'):22s} marge {m:.4f}  betaN_th(limite 3,6) {bth:.3f}  betaN total {bn if bn is None else round(bn, 3)}  R0 {r.get('R0_m'):.3f}  capex {r.get('capex_MUSD1990'):.1f}")
