"""A-03 : quelle part du rayonnement la publication retire-t-elle de la puissance de perte ?

Bilan stationnaire : P_perte = W / tauE = P_alpha,deposee + P_aux + P_ohm - P_rad,retiree.
Valeurs publiées : scénario inductif 2 d'ITER (ITER Technical Basis, IAEA 2002), tableau 1
d'arXiv 2408.14404 (https://arxiv.org/pdf/2408.14404) : Pfus 400 MW, Paux 40 MW, W 321 MJ,
tauE 3,7 s, Prad 47 MW. Pohm n'est pas dans le tableau : on prend la valeur PROCESS (~0,9-1,0 MW).
Valeurs PROCESS : MFILE des configurations `pub`, `ped`, `ped_rr10` de la campagne 027,
recalculées en local le 2026-12-10 (Pfus identiques à resultats.csv de 027 à 1e-12 près) ;
colonnes Palpha_MW, Ploss_MW, Prad_coeur_soustrait_MW, W_J ajoutées à campagne.py pour 028.
"""
E_ALPHA, E_DT = 3.52, 17.59  # MeV par réaction D-T

pub = dict(Pfus=400.0, Paux=40.0, W=321.0, tauE=3.7, Prad=47.0, Pohm=0.97)
p_alpha = pub["Pfus"] * E_ALPHA / E_DT
p_perte = pub["W"] / pub["tauE"]
retire = p_alpha + pub["Paux"] + pub["Pohm"] - p_perte
print(f"Publication : Palpha {p_alpha:.1f} MW, W/tauE {p_perte:.1f} MW -> retiré {retire:.1f} MW "
      f"= {100*retire/pub['Prad']:.0f} % de Prad (alphas tous déposés)")

# PROCESS v3.4.2 (MFILE) : f_p_alpha_plasma_deposited = 0,95
process = {
    #           Palpha   Pinj     Pohm    Pcharg  Ploss    Prad_coeur_retire Prad   W(MJ)
    "pub":      (120.267, 40.117, 0.8337, 0.4378, 134.024, 21.617,           79.04, 364.05),
    "ped":      (93.326,  39.815, 0.9061, 0.3335, 111.481, 18.233,           43.63, 344.32),
    "ped_rr10": (83.596,  40.899, 0.9736, 0.2972, 95.475,  26.111,           42.77, 328.17),
}
for nom, (pa, pinj, poh, pch, ploss, rcore, prad, w) in process.items():
    bilan = 0.95 * pa + pch + pinj + poh - rcore
    hors_transport = (pa + pch + pinj + poh) - ploss  # alphas perdus + rayonnement retiré
    print(f"{nom:9s}: bilan {bilan:.2f} vs Ploss MFILE {ploss:.2f} MW ; retiré du transport "
          f"{hors_transport:.1f} MW ({100*hors_transport/prad:.0f} % de Prad) ; W {w:.0f} MJ "
          f"({100*(w/pub['W']-1):+.1f} %), Ploss {100*(ploss/p_perte-1):+.1f} % vs publié")
