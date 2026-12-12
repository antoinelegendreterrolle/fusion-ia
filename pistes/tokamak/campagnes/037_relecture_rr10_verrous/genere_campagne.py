"""Génère campagne.json de la campagne 037 (A-05i). Lancer : python -I genere_campagne.py"""
import json, pathlib

R12 = {"boundu(3)": 12.0, "boundl(3)": 5.0}
configs = []

def add(nom, params, depart=None):
    c = {"nom": nom, "params": dict(params)}
    if depart:
        c["depart_de"] = depart
    configs.append(c)

# Contrôles et deux branches de chauffage à 400 MWe
add("ref", R12)                                                    # à froid, rr 1,0 (035 : 8,34772 m, Pinj 75 MW)
add("ref_rr06", {**R12, "f_p_plasma_core_rad_reduction": 0.6})     # à froid, rr 0,6 (= ref de 005-009 : 7,92606 m)
add("ref_rr08", {**R12, "f_p_plasma_core_rad_reduction": 0.8}, "ref_rr06")
add("ref_h", R12, "ref_rr08")                                      # rr 1,0 branche Pinj 200 MW (029 : 8,30607 m)

def chaine(prefixe, depart, pas, cle, extra=None):
    prec = depart
    for etiquette, val in pas:
        p = {**R12, cle: val, **(extra(val) if extra else {})}
        nom = f"{prefixe}{etiquette}"
        add(nom, p, prec)
        prec = nom

# A-05a : champ TF max (005), branche Pinj 200 (ref_h) et branche Pinj 75 (ref)
for pre, dep in (("h_", "ref_h"), ("l_", "ref")):
    chaine(pre + "b", dep, [("15", 15.0), ("16", 16.0), ("17", 17.0), ("18", 18.0), ("20", 20.0)], "b_tf_inboard_max")
chaine("h_b", "ref_h", [("12", 12.0), ("11_5", 11.5), ("11", 11.0), ("10_5", 10.5), ("10", 10.0)], "b_tf_inboard_max")

# A-05b : borne de hfact vers le haut (007)
for pre, dep in (("h_", "ref_h"), ("l_", "ref")):
    chaine(pre + "hf", dep, [("1_25", 1.25), ("1_3", 1.3), ("1_35", 1.35), ("1_4", 1.4), ("1_5", 1.5)], "boundu(10)")
# A-05b3 : bas de plage de hfact (009), hfact de départ sous la borne
bas = [1.18, 1.16, 1.14, 1.12, 1.10, 1.08, 1.06, 1.04, 1.02, 1.00, 0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.65, 0.60]
ecart = {v: (0.01 if v > 0.99 else 0.02) for v in bas}
chaine("h_c", "ref_h", [(f"{round(v*100):03d}", v) for v in bas], "boundu(10)",
       extra=lambda v: {"hfact": round(v - ecart[v], 2)})

# A-05c : q95 min et limite de densité vers le haut (014)
for pre, dep in (("h_", "ref_h"), ("l_", "ref")):
    chaine(pre + "q", dep, [("2_75", 2.75), ("2_5", 2.5), ("2_25", 2.25), ("2_0", 2.0)], "boundl(18)")
    chaine(pre + "dnh", dep, [("1_1", 1.1), ("1_2", 1.2), ("1_4", 1.4), ("1_6", 1.6), ("2_0", 2.0)], "f_nd_plasma_electron_limit_max")

# A-05d2 : q95 2,5 à 1000 MWe (015). Bornes R0 5-25 m et plafond de fusion 8000 MW comme en 029/035
# (en 015 : R0 ≤ 12 m et 4000 MW, inactifs à 1000 MWe ; à rr 1,0 R0 dépasse 12 m vers 1050 MWe, 029)
R25 = {"boundu(3)": 25.0, "boundl(3)": 5.0}
P = lambda mw: {"p_plant_electric_net_required_mw": mw, "p_fusion_total_max_mw": 8000}
prec = "ref"
for mw in (500, 600, 700, 800, 900, 925, 950, 975, 1000):
    nom = f"p{mw}"
    add(nom, {**R25, **P(mw)}, prec)
    prec = nom
add("p1000_q25", {**R25, **P(1000), "boundl(18)": 2.5}, "p975")

desc = (
    "A-05i (provisoire). Question : les conclusions de A-05 obtenues avec l'ancienne base (rr = "
    "f_p_plasma_core_rad_reduction 0,6) et non refaites en 029-034 tiennent-elles avec la nouvelle base "
    "references/large_tokamak_rr10_IN.DAT (rr 1,0) ? Contrôles : ref (à froid, attendu 035 : R0 8,34772 m, coût 535,52, "
    "Pinj 75 MW) ; ref_rr06 (à froid, rr 0,6, attendu = ref de 005-009 : 7,92606 m, 565,11, Pinj 200 MW) ; ref_h "
    "(continuation rr 0,6 → 0,8 → 1,0, attendu 029 ref_rr10 : 8,30607 m, 603,61, Pinj 200 MW). Les chaînes h_* partent "
    "de ref_h (même branche que les campagnes historiques), les chaînes l_* de ref (branche à faible Pinj). Séries : "
    "champ TF max 10-20 T (005), borne de hfact 1,25-1,5 (007) et 1,18-0,60 (009), q95 min 2,75-2,0 et limite de "
    "densité ×1,1-×2,0 (014), puissance 500-1000 MWe depuis ref (R0 5-25 m, plafond de fusion 8000 MW ; contrôle 029 r1000) et q95 2,5 à 1000 MWe depuis p975 (015). "
    "À l'analyse : mêmes contraintes actives et même classement ? écarts de R0 et de coût rr 1,0 vs rr 0,6 à branche "
    "égale ; plateau de B_pk (12,2 T en 005), plancher de hfact (0,6 faisable en 009), prix de q95 2,5 à 1000 MWe (015 : R0 −9,7 %, coût −11,9 %)."
)
camp = {"base": "references/large_tokamak_rr10_IN.DAT", "description": desc, "configs": configs}
noms = [c["nom"] for c in configs]
assert len(noms) == len(set(noms))
for i, c in enumerate(configs):
    if "depart_de" in c:
        assert c["depart_de"] in noms[:i], c
pathlib.Path(__file__).with_name("campagne.json").write_text(json.dumps(camp, ensure_ascii=False, indent=1))
print(len(configs), "configurations")
