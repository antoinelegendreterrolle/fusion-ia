"""A-02c, campagne 060 : lecture de resultats.csv / resultats.jsonl (pas une simulation).
1) Controle contre 057 et effet de f_c_plasma_non_inductive (fni) sur le controle parabolique.
2) Chaque forme a piedestal : Pfus, Q, <Te>, tauE, W, Ploss, rayonnement de coeur retire, Pinj, fBS ;
   rapport a la prediction a la main (Pfus 140 MW a <T> 7,3 keV, choix_060.txt) et au controle de meme fni.
3) Extrapolation lineaire en fni vers la valeur de la base (0,2) : X(0,2) ~ 2 X(0,25) - X(0,30),
   validee sur le controle (dont la valeur a 0,2 est calculee).
Publie (Creely 2020, doi:10.1017/S0022377820001257, voir fiches/sparc_0D.md) : Pfus 140 MW, Q 11,
tau_E 0,77 s, <T> 7,3 keV, P_sep 28,96 MW.
Lancer : python3 -I verif_060.py"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
r = {x["nom"]: x for x in csv.DictReader(open(ICI / "resultats.csv"))}
r57 = {x["nom"]: x for x in csv.DictReader(open(ICI.parent / "057_sparc_piquage_publie" / "resultats.csv"))}
g = lambda n, c: float(r[n][c])
PUB = {"Pfus": 140.0, "Q": 11.0, "tauE": 0.77, "T": 7.3, "Psep": 28.96}
MAIN = {"r90_t18": 141.0, "r90_t22": 139.8, "r90_t37": 140.0, "r94_t15": 140.0, "r94_t22": 140.0, "r94_t37": 140.4}

print("1) Controle et effet de fni (parabolique alphan 0,33, q95 3,44)")
print(f"   ctrl_an33_q3_44 Pfus {g('ctrl_an33_q3_44','Pfus_MW'):.4f} / 057 an33_q3_44 {float(r57['an33_q3_44']['Pfus_MW']):.4f}")
print("   fni   Pinj   Pfus    Q      Te    tauE   fBS   Ploss  Prad_coeur_retire")
for s, f in [("", 0.20), ("_fni25", 0.25), ("_fni30", 0.30)]:
    n = "ctrl_an33_q3_44" + s
    print(f"   {f:.2f}  {g(n,'Pinj_MW'):5.2f}  {g(n,'Pfus_MW'):6.2f}  {g(n,'Q'):5.3f}  {g(n,'Te_keV'):5.3f} {g(n,'tauE_s'):.4f} "
          f"{g(n,'fBS'):.3f} {g(n,'Ploss_MW'):5.2f}  {g(n,'Prad_coeur_soustrait_MW'):5.2f}")
for c in ["Pfus_MW", "Q", "Te_keV", "tauE_s"]:
    ex = 2 * g("ctrl_an33_q3_44_fni25", c) - g("ctrl_an33_q3_44_fni30", c)
    print(f"   extrapolation a 0,2 de {c} : {ex:.4f} contre calcule {g('ctrl_an33_q3_44', c):.4f} "
          f"({ex/g('ctrl_an33_q3_44', c)-1:+.2%})")

print("2) Formes a piedestal (valeurs PROCESS)")
print("   nom                   Pinj   Pfus   /main  /ctrl  Q     Te    /7,3   tauE   W_MJ  Ploss  Pr_ret fBS")
for n in r:
    if n.startswith("ctrl"):
        continue
    forme, fni = n.split("_q")[0], n[-2:]
    ctrl = f"ctrl_an33_q3_44_fni{fni}" if "_q3_44_" in n else None
    rc = f"{g(n,'Pfus_MW')/g(ctrl,'Pfus_MW'):5.3f}" if ctrl else "  -  "
    print(f"   {n:21s} {g(n,'Pinj_MW'):5.2f} {g(n,'Pfus_MW'):6.2f} {g(n,'Pfus_MW')/MAIN[forme]:5.3f}  {rc}  "
          f"{g(n,'Q'):5.3f} {g(n,'Te_keV'):5.3f} {g(n,'Te_keV')/PUB['T']:5.3f} {g(n,'tauE_s'):.4f} "
          f"{g(n,'W_J')/1e6:5.2f} {g(n,'Ploss_MW'):5.2f}  {g(n,'Prad_coeur_soustrait_MW'):5.2f}  {g(n,'fBS'):.3f}")

print("3) Extrapolation a fni 0,2 (2 X(0,25) - X(0,30)), ecart au publie")
print("   forme     q95   Pfus(0,2)  ecart    Q(0,2)  ecart   Te(0,2)  tauE(0,2) ecart")
for forme in MAIN:
    for q in ["3_44", "3_3"]:
        a, b = f"{forme}_q{q}_fni25", f"{forme}_q{q}_fni30"
        ex = {c: 2 * g(a, c) - g(b, c) for c in ["Pfus_MW", "Q", "Te_keV", "tauE_s"]}
        print(f"   {forme}  {q.replace('_', ',')}  {ex['Pfus_MW']:7.2f}  {ex['Pfus_MW']/PUB['Pfus']-1:+7.1%}  "
              f"{ex['Q']:6.3f} {ex['Q']/PUB['Q']-1:+7.1%}  {ex['Te_keV']:6.3f}   {ex['tauE_s']:.4f} {ex['tauE_s']/PUB['tauE']-1:+6.1%}")
