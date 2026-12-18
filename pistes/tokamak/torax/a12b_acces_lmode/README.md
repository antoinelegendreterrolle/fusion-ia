# A-12b — Accès à la H-mode de SPARC depuis la L-mode (TORAX 2.0.0, provisoire)

**Question.** À la densité d'accès visée par l'équipe SPARC (⟨n⟩_vol ≈ 1,9-2,2e20 ; n_th,min ≈ 1,9e20 de
Hughes et al. 2025, lu en A-12c), les 25 MW d'ICRF installés suffisent-ils à franchir le seuil L–H, et l'alpha
aide-t-il ?

**Cas.** `cas_lmode.py` : cas A-11c `scie` (entrées de Rodriguez-Fernandez 2020, dents de scie) passé en L-mode :
piédestal supprimé (`no_pedestal`), QLKNN de ρ 0,15 à 0,9 puis χ prescrit au bord (1,0 ou 0,5 m²/s : **choix de
cette unité, non publié**), ou QLKNN jusqu'au bord (`q1`). Densité : profil de la fig. 3(b) de l'article
multiplié pour atteindre ⟨n⟩_vol (nominal 3,188e20, `../a12c_hughes2025/relecture.json`). Critère (A-12c) :
P_net = P_ICRF + P_ohm + P_α − P_rad face à Martin 2008 × 2/2,5 (DT) à ⟨n⟩_vol, S = g0 TORAX (61,37 m²) ;
et face à P_min EPFL (25,68 MW, `../a12_marge_lh/seuils_epfl.json`). 5 calculs locaux (6 s simulées, 16-24 s
chacun), tous stationnaires (ΔW/W ≤ 3,9e-3 sur les derniers 10 %). Résultats : `l_*.json`, `tableau.md`
(`tableau.py`).

## Résultats (`tableau.md`)
- **25 MW à ⟨n⟩_vol 2,0e20** : P_net 24,30-25,07 MW selon le modèle de bord, soit **1,056-1,090 × Martin DT**
  (23,01 MW), 1,26-1,30 × avec la loi paroi métallique (× 0,84), mais **0,946-0,976 × P_min EPFL**.
- **25 MW à 2,2e20** : P_net 24,17 MW = 0,981 × Martin DT (24,63 MW). Croisement P_net = Martin DT à
  **⟨n⟩_vol ≈ 2,16e20** (interpolation linéaire, `tableau.md`).
- **15 MW à 2,0e20** : P_net 16,19 MW = 0,704 × Martin DT : insuffisant.
- **L'alpha n'aide pas en L-mode** : P_α 0,31-1,00 MW (⟨Te⟩ 2,3-3,4 keV), contre 4,35-7,14 MW d'ohmique et
  6,03-7,42 MW de rayonnement. L'accès repose sur l'ICRF seul.
- Confinement L-mode de TORAX + QLKNN : H98 0,265-0,349 ; le modèle de bord change P_net de 3 % seulement
  (P_net ≈ P_ICRF + P_ohm − P_rad, dominé par l'injecté).
- Comparaison à Hughes 2025 (tableau 1, PORTALS-CGYRO, P_in 18,3 MW → P_net 13-17,5 MW, soit P_net/P_in
  0,71-0,96, lu en A-12c) : ici P_net/P_in = 25,07/30,54 = 0,82 (25 MW) et 16,19/22,14 = 0,73 (15 MW), dans la
  même plage. L'ohmique TORAX (4,3-7,1 MW) dépasse les 3,3 MW déduits de l'article (plasma L-mode plus froid).

## Conclusion (provisoire)
Avec la convention de l'équipe SPARC (Martin DT à densité volumique), 25 MW d'ICRF franchissent le seuil
jusqu'à ⟨n⟩_vol ≈ 2,16e20, avec 6-9 % de marge à 2,0e20 : c'est cohérent avec l'accès à n ≈ 1,9e20 annoncé
par Hughes 2025, mais la marge est mince, et elle **disparaît avec le seuil théorique EPFL** (−2 à −6 % sous
P_min, qui est le minimum en densité : aucune densité ne passe avec 25 MW). Les deux verdicts sont
à l'intérieur de la barre ±7 MW du seuil EPFL (A-12). 15 MW ne suffisent dans aucune convention. Pas de
désaccord avec une publication : pas de PR.

Limites : géométrie d'ITER hybride remise à l'échelle (q95 3,83 contre 3,4, A-11d) ; χ de bord choisi ;
densité prescrite (profil H-mode remis à l'échelle, non évolué) ; pas d'hystérésis ni de dynamique de transition.
