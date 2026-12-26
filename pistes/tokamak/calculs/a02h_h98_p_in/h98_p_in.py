"""A-02h : hfact (convention des bases, P_loss sans rayonnement de coeur retire) -> H98 dans la
convention de la base de donnees d'IPB98 (P_in, rien retire ; A-02g, campagne 063).

H98(P_in) = hfact x (P_in / P_loss)^-0,31, P_in = Ploss_MW + Prad_coeur_soustrait_MW (exact, 063).
Controle du bilan : Palpha + Pinj + Pohm - Ploss - retire = reste, compare a 5 % de Palpha
(f_p_alpha_plasma_deposited = 0,95 par defaut dans PROCESS v3.4.2).
Usage : python -I h98_p_in.py ; ecrit h98_p_in.txt a cote.
"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
CAMP = ICI.parents[1] / "campagnes"
POINTS = [  # (libelle, campagne, configuration)
    ("SPARC, entrees publiees, hfact 1", "057_sparc_piquage_publie", "an33_q3_44"),
    ("ITER, reproduction (A-03c)", "028_iter_rr10_robustesse", "rr10"),
    ("ARC, reproduction (A-04)", "047_arc_eval_v2", "q95_5_6"),
    ("400 MWe, reference rr 1,0 (hfact max 1,2)", "043_hfact_branche_basse", "ref"),
    ("400 MWe, reference rr 0,6", "043_hfact_branche_basse", "ref_rr06"),
    ("400 MWe, coherence 0D/1,5D, alphan 1,0", "043_hfact_branche_basse", "m_c077"),
    ("400 MWe, coherence, alphan 0,5 lisse (A-11l : H 0,7637)", "062_piquage_coherence", "an05_c077"),
    ("400 MWe, coherence, alphan 1,5 (A-11l : H 0,7834)", "062_piquage_coherence", "an15_c077"),
    ("400 MWe, coherence, bornes de la bande", "043_hfact_branche_basse", "m_c076"),
    ("400 MWe, coherence, bornes de la bande", "043_hfact_branche_basse", "m_c078"),
    ("400 MWe, hfact 1,0 (branche h)", "043_hfact_branche_basse", "h_c100"),
    ("400 MWe, figure 7, densite x2 (beta thermique)", "072_beta_total_figure7", "p7_dn2_00"),
    ("400 MWe, figure 7, densite x2 + q95 2,0 (beta thermique)", "072_beta_total_figure7", "d_dn2_q2_00"),
    ("400 MWe, figure 7, densite x2 + q95 2,0 (beta total)", "072_beta_total_figure7", "t_dn2_q2_00"),
]


def ligne(camp):
    d = next(CAMP.glob(camp + "*"))
    return d.name, {r["nom"]: r for r in csv.DictReader((d / "resultats.csv").open())}


out = ["| point | fichier | hfact | P_loss MW | retire MW | part retiree | H98(P_in) | facteur | reste / (0,05 Palpha) |",
       "|---|---|---|---|---|---|---|---|---|"]
for lab, camp, nom in POINTS:
    dn, rs = ligne(camp)
    r = rs[nom]
    f = lambda k: float(r[k])
    pl, rt, h = f("Ploss_MW"), f("Prad_coeur_soustrait_MW"), f("H")
    fac = ((pl + rt) / pl) ** -0.31
    reste = f("Palpha_MW") + f("Pinj_MW") + f("Pohm_MW") - pl - rt
    out.append(f"| {lab} | `{dn}/{nom}` | {h:.4f} | {pl:.2f} | {rt:.2f} | {rt/(pl+rt):.3f} | **{h*fac:.4f}** | {fac:.4f} | {reste:.3f} / {0.05*f('Palpha_MW'):.3f} |")
t = "\n".join(out) + "\n"
(ICI / "h98_p_in.txt").write_text(t)
print(t)
