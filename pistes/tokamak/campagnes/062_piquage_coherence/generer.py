"""Génère campagne.json de 062 (A-11i) : piquage de densité αn de PROCESS sur la branche Pinj 75 MW (043)."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(ICI, '..', '043_hfact_branche_basse', 'campagne.json')))
# Contrôle : chaîne de 043 jusqu'à m_c080, attendue au bit près (m_c075 R0 10,47083 m, m_c077 10,31544 m, m_c080 10,09962 m)
noms = [c['nom'] for c in src['configs']]
configs = src['configs'][:noms.index('m_c080') + 1]
B = {"boundu(3)": 12.0, "boundl(3)": 5.0}
for h in (75, 77, 80):
    for sens, pas in (('b', [0.9, 0.8, 0.7, 0.6, 0.5]), ('h', [1.1, 1.2, 1.3, 1.4, 1.5])):
        dep = f'm_c{h:03d}'
        for an in pas:
            n = f'an{int(round(an * 10)):02d}_c{h:03d}'
            configs.append({"nom": n, "params": B | {"boundu(10)": h / 100, "hfact": round(h / 100 - 0.01, 2), "alphan": an},
                            "depart_de": dep})
            dep = n
desc = ("A-11i (provisoire). Question : quand le piquage de densité de PROCESS passe de αn 1,0 (base) à 0,5 ou 1,5, "
        "comment changent Pfus, R0 et coût des optima de la branche Pinj 75 MW (043 : m_c075, m_c077, m_c080, H 0,75 / 0,77 / 0,80) ? "
        "Sert à réestimer le H de cohérence 0D/1,5D (A-11h, H ≈ 0,769) : TORAX seul (passerelle, αn prescrit) donne Pfus ×0,486 à αn 0,5 "
        "et ×1,078 à αn 1,5 sur m_c077 (`torax/a11i_piquage/tableau.md`) ; proxy PROCESS à ⟨T⟩ et machine fixés ×0,954 / ×1,038. "
        "Chaînes de continuation par pas de 0,1 en αn depuis chaque m_c0xx. Contrôle : chaîne de 043 jusqu'à m_c080 au bit près. "
        "Base large_tokamak_rr10_IN.DAT, R0 <= 12 m.")
json.dump({"base": src['base'], "description": desc, "configs": configs},
          open(os.path.join(ICI, 'campagne.json'), 'w'), indent=1, ensure_ascii=False)
print(len(configs), [c['nom'] for c in configs][-30:])
