"""Consommation de tritium d'un réacteur D-T (unité V-03).

Chaque réaction D + T -> He4 + n libère 17,59 MeV et consomme un triton.
Constantes : CODATA 2018 (e, u) ; masse du triton 3,01550 u (masse atomique
de ³H 3,016049 u moins un électron) ; année julienne. Lancer : python -I ce_fichier.py
"""
# Énergie de la réaction tirée des masses atomiques (AME2020, u) et de 931,49410242 MeV/u
M_D, M_T, M_HE4, M_N = 2.014101778, 3.016049281, 4.002603254, 1.00866491595
E_DT_MEV = (M_D + M_T - M_HE4 - M_N) * 931.49410242   # ≈ 17,59 MeV
EV = 1.602176634e-19        # J
U = 1.66053906660e-27       # kg
M_TRITON_U = M_T - 5.48579909e-4  # masse atomique ³H moins un électron
ANNEE = 365.25 * 86400      # s

def kg_par_an(p_fus_w, disponibilite=1.0):
    reactions = p_fus_w * ANNEE * disponibilite / (E_DT_MEV * 1e6 * EV)
    return reactions * M_TRITON_U * U

if __name__ == "__main__":
    print(f"Q(D-T) = {E_DT_MEV:.4f} MeV")
    for nom, p in [("1 GW de fusion", 1e9), ("ARC, 525 MW", 525e6),
                   ("ITER, 500 MW", 500e6), ("réacteur 3 GW", 3e9)]:
        print(f"{nom:16s} : {kg_par_an(p):6.2f} kg/an à pleine puissance, "
              f"{kg_par_an(p) / 365.25 * 1000:6.1f} g/jour")
