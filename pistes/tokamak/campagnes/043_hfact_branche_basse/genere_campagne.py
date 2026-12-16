"""Génère campagne.json de 043 (A-11h) : prolonge la branche « Pinj 75 MW » de 042 au-delà de hfact 0,75."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(ICI, '..', '042_hfact_coherence_torax', 'campagne.json')))
# chaîne de contrôle de 042 jusqu'à m_c075 (sans la descente d_c*) : attendu au bit près
configs = [c for c in src['configs'] if not c['nom'].startswith('d_c')]
B = {"boundu(3)": 12.0, "boundl(3)": 5.0}
def cfg(nom, h, dep):
    return {"nom": nom, "params": B | {"boundu(10)": round(h, 2), "hfact": round(h - 0.01, 2)}, "depart_de": dep}
dep = 'm_c075'
for i in range(76, 86):
    n = f'm_c{i:03d}'; configs.append(cfg(n, i / 100, dep)); dep = n
desc = ("A-11h (provisoire). Question : sur la branche « Pinj 75 MW » de PROCESS (042 : m_c075, R0 10,4708 m, coût 791,81, "
        "meilleure que h_c075 de la branche Pinj 200 MW, R0 10,5876 m, coût 870,85), la passerelle TORAX donne encore +4,6 % de "
        "fusion à hfact 0,75 (+10,0 % à 0,73, +19,1 % à 0,70) : l'écart nul est extrapolé vers 0,77. Jusqu'où cette branche "
        "se prolonge-t-elle, et quels R0 et coût de 0,76 à 0,85 au pas de 0,01 (m_c076..m_c085 en chaîne depuis m_c075) ? "
        "Comparer à la branche Pinj 200 MW de 037/042 (h_c080 R0 10,1964 m, coût 816,54 ; h_c085 9,8536 m, 771,75). "
        "Contrôle : chaîne de 042 jusqu'à m_c075 inchangée, attendue au bit près (h_c070 R0 10,90975 m, m_c075 10,47083 m). "
        "Base large_tokamak_rr10_IN.DAT, R0 <= 12 m.")
out = {"base": src['base'], "description": desc, "configs": configs}
json.dump(out, open(os.path.join(ICI, 'campagne.json'), 'w'), indent=1, ensure_ascii=False)
print(len(configs), [c['nom'] for c in configs])
