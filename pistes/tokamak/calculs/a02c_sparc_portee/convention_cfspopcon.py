"""A-02c, relecture des PR #3 et #4 (2026-12-22) : le point publie de SPARC (Creely 2020, tableau 2)
dans les conventions du code POPCON ouvert de CFS, cfspopcon 9.0.2 (PyPI, licence MIT) :
 - formulas/energy_confinement/plasma_stored_energy.py : W = 3/2 (<ne><Te> + (<ni>+<nz>)<Ti>) V, moyennes volumiques ;
 - energy_confinement_scalings.yaml (ITER98y2, C = 0,0562 non corrige) et solve_for_input_power.py :
   IPB98(y,2) evaluee avec average_electron_density = densite moyenne VOLUMIQUE (variables.yaml).
Creely 2020 ecrit pourtant n ligne dans l'eq. (4.1). Impuretes negligees dans W (<nz> non publie).
Lancer : python3 -I convention_cfspopcon.py > convention_cfspopcon.txt"""
R0, A, B0, IP, KA, M = 1.85, 0.57, 12.2, 8.7, 1.75, 2.5
EPS, KEV = A / R0, 1.602176634e-16
TAU, TE, NE, NI = 0.77, 7.3, 3.1e20, 2.7e20
PSEP = 191 * R0 / B0


def tau98(p, n19):
    return 0.0562 * IP**0.93 * B0**0.15 * p**-0.69 * n19**0.41 * M**0.19 * R0**1.97 * EPS**0.58 * KA**0.78


print(f"P_sep publie {PSEP:.2f} MW")
for v, lab in [(20.76, "V ellipse (verif_bilan_sparc.py)"), (21.12, "V de PROCESS (031)")]:
    w = 1.5 * (NE + NI) * TE * KEV * v / 1e6
    p = w / TAU
    print(f"{lab} {v} m3 : W = {w:.2f} MJ, W/tau_E = {p:.2f} MW ; "
          f"H98 (n vol) = {TAU/tau98(p, NE/1e19):.3f} ; H98 (n vol, P_sep) = {TAU/tau98(PSEP, NE/1e19):.3f}")
