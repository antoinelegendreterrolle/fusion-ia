"""Génère campagne.json de 044 (A-05i7) : refait la cartographie hfact / q95 / densité de 037 sur la branche « Pinj 75 MW »."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(ICI, '..', '043_hfact_branche_basse', 'campagne.json')))
configs = list(src['configs'])  # contrôle : chaîne complète de 043 (ref ... m_c085), attendue au bit près
B = {"boundu(3)": 12.0, "boundl(3)": 5.0}
def hcfg(nom, h, dep):
    return {"nom": nom, "params": B | {"boundu(10)": round(h, 2), "hfact": round(h - 0.01, 2)}, "depart_de": dep}
# 1) chaîne montante m_c086 .. m_c120 depuis m_c085 (pas 0,01) ; m_c120 doit retrouver ref (borne de base 1,2)
dep = 'm_c085'
for i in range(86, 121):
    n = f'm_c{i:03d}'; configs.append(hcfg(n, i / 100, dep)); dep = n
# 2) chaîne descendante l_c118 .. l_c086 depuis ref (pas 0,02) : même branche, sens opposé
dep = 'ref'
for i in range(118, 85, -2):
    n = f'l_c{i:03d}'; configs.append(hcfg(n, i / 100, dep)); dep = n
# 3) densité : chaîne fine depuis ref (037 : l_dnh1_2 saute sur la branche Pinj 200 MW)
dep = 'ref'
for v in [1.05, 1.10, 1.15, 1.20, 1.25, 1.30, 1.35, 1.40, 1.50, 1.60, 1.70, 1.80, 1.90, 2.00]:
    n = f'l_dn{v:.2f}'.replace('.', '_')
    configs.append({"nom": n, "params": B | {"f_nd_plasma_electron_limit_max": v}, "depart_de": dep}); dep = n
# 4) q95 : chaîne fine depuis ref (037 : l_q2_25 saute sur la branche Pinj 200 MW)
dep = 'ref'
for v in [2.90, 2.80, 2.70, 2.60, 2.50, 2.45, 2.40, 2.35, 2.30, 2.25, 2.20, 2.15, 2.10, 2.05, 2.00]:
    n = f'l_q{v:.2f}'.replace('.', '_')
    configs.append({"nom": n, "params": B | {"boundl(18)": v}, "depart_de": dep}); dep = n
desc = ("A-05i7 (provisoire). Question : la cartographie de A-05i (037) a suivi pour hfact < 1,2 la branche « Pinj 200 MW » "
        "de PROCESS (chaîne h_c, départ ref_h), plus chère de 9 à 11 % que la branche « Pinj 75 MW » (043 : m_c085 R0 9,77902 m, "
        "coût 695,81 contre h_c085 9,85356 m, 771,75 ; ref 535,52 contre ref_h 603,61 à 1,2) ; en 037, les chaînes l_dnh (densité) "
        "et l_q (q95) parties de ref sautent aussi sur la branche Pinj 200 MW (l_dnh1_2, l_q2_25). Sur la branche Pinj 75 MW : "
        "(1) quels R0 et coût de hfact 0,86 à 1,20 (m_c086..m_c120, chaîne montante depuis m_c085 ; m_c120 doit retrouver ref) "
        "et la chaîne descendante depuis ref (l_c118..l_c086, pas 0,02) donne-t-elle les mêmes points ? (2) quel gain de R0 et de "
        "coût pour une densité ×1,05 à ×2,0 (l_dn*, pas fins) et un q95 minimal 2,9 à 2,0 (l_q*, pas 0,05-0,10), et ces chaînes "
        "restent-elles à Pinj ≈ 75 MW ? Les écarts relatifs de A-05i (densité ×2 : R0 −15,6 % ; hfact 1,5) changent-ils ? "
        "Contrôle : chaîne de 043 (ref … m_c085) au bit près (m_c085 R0 9,779021685779508 m). "
        "Base large_tokamak_rr10_IN.DAT, R0 <= 12 m. hfact > 1,2 : déjà sur la branche Pinj 75 MW en 037 (l_hf*), non refait.")
out = {"base": src['base'], "description": desc, "configs": configs}
json.dump(out, open(os.path.join(ICI, 'campagne.json'), 'w'), indent=1, ensure_ascii=False)
print(len(configs))
