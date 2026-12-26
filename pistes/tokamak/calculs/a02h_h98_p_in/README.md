# A-02h — Les H du projet dans la convention de la base de données d'IPB98 (P_in)

**Question.** A-02g a établi que la base de données d'IPB98 ne retire pas le rayonnement du cœur de la
puissance de perte (P_loss = P_in − dW/dt), alors que les bases du projet le retirent (`f_p_plasma_core_rad_reduction`
1,0 ou 0,6), et que la conversion est exacte : H98(P_in) = hfact × (P_in/P_loss)^−0,31, avec
P_in = `Ploss_MW` + `Prad_coeur_soustrait_MW` (`campagnes/063_sparc_hfact_p_in/analyse.md`). Que deviennent les H cités
par le projet ?

**Script.** `h98_p_in.py` → `h98_p_in.txt` (lit les `resultats.csv` cités ; aucun calcul nouveau de PROCESS).

## Tableau (`h98_p_in.txt`)

| point | fichier | hfact | P_loss MW | retire MW | part retiree | H98(P_in) | facteur | reste / (0,05 Palpha) |
|---|---|---|---|---|---|---|---|---|
| SPARC, entrees publiees, hfact 1 | `057_sparc_piquage_publie/an33_q3_44` | 1.0000 | 25.76 | 9.89 | 0.277 | **0.9042** | 0.9042 | 1.057 / 1.136 |
| ITER, reproduction (A-03c) | `028_iter_rr10_robustesse/rr10` | 1.0000 | 95.48 | 26.11 | 0.215 | **0.9278** | 0.9278 | 3.883 / 4.180 |
| ARC, reproduction (A-04) | `047_arc_eval_v2/q95_5_6` | 1.8000 | 99.79 | 17.46 | 0.149 | **1.7122** | 0.9512 | 3.892 / 4.203 |
| 400 MWe, reference rr 1,0 (hfact max 1,2) | `043_hfact_branche_basse/ref` | 1.2000 | 258.55 | 129.08 | 0.333 | **1.0584** | 0.8820 | 15.053 / 16.336 |
| 400 MWe, reference rr 0,6 | `043_hfact_branche_basse/ref_rr06` | 1.2000 | 441.80 | 169.95 | 0.278 | **1.0848** | 0.9040 | 19.648 / 21.541 |
| 400 MWe, coherence 0D/1,5D, alphan 1,0 | `043_hfact_branche_basse/m_c077` | 0.7700 | 268.50 | 135.58 | 0.336 | **0.6784** | 0.8810 | 15.949 / 17.159 |
| 400 MWe, coherence, alphan 0,5 lisse (A-11l : H 0,7637) | `062_piquage_coherence/an05_c077` | 0.7700 | 270.96 | 133.37 | 0.330 | **0.6801** | 0.8833 | 15.962 / 17.171 |
| 400 MWe, coherence, alphan 1,5 (A-11l : H 0,7834) | `062_piquage_coherence/an15_c077` | 0.7700 | 267.86 | 135.98 | 0.337 | **0.6780** | 0.8805 | 15.935 / 17.147 |
| 400 MWe, coherence, bornes de la bande | `043_hfact_branche_basse/m_c076` | 0.7600 | 268.83 | 136.00 | 0.336 | **0.6694** | 0.8808 | 15.985 / 17.196 |
| 400 MWe, coherence, bornes de la bande | `043_hfact_branche_basse/m_c078` | 0.7800 | 268.19 | 135.18 | 0.335 | **0.6873** | 0.8811 | 15.914 / 17.124 |
| 400 MWe, hfact 1,0 (branche h) | `043_hfact_branche_basse/h_c100` | 1.0000 | 366.45 | 253.47 | 0.409 | **0.8496** | 0.8496 | 20.202 / 21.951 |
| 400 MWe, figure 7, densite x2 (beta thermique) | `072_beta_total_figure7/p7_dn2_00` | 1.2000 | 199.14 | 178.76 | 0.473 | **0.9839** | 0.8199 | 14.760 / 15.859 |
| 400 MWe, figure 7, densite x2 + q95 2,0 (beta thermique) | `072_beta_total_figure7/d_dn2_q2_00` | 1.2000 | 194.65 | 183.00 | 0.485 | **0.9771** | 0.8143 | 14.744 / 15.845 |
| 400 MWe, figure 7, densite x2 + q95 2,0 (beta total) | `072_beta_total_figure7/t_dn2_q2_00` | 1.2000 | 201.19 | 178.40 | 0.470 | **0.9856** | 0.8214 | 14.844 / 15.949 |

Contrôle indépendant : SPARC 0,9042, ITER 0,9278 et ARC 1,7122 redonnent au 4e chiffre le tableau de 063 (calculé par
`verif_063.py`).

## Lecture

- **Machine de 400 MWe, cohérence 0D/1,5D** : le H ≈ 0,77 des bases (bande 0,764-0,783 de A-11l) vaut
  **H98 ≈ 0,68 dans la convention de la base de données** (0,669 à 0,687 pour hfact 0,76-0,78, `043/m_c076`, `m_c078` ;
  facteur 0,881-0,883 quel que soit le piquage, `062/an05_c077`, `an15_c077`). Un tiers de P_in (0,330-0,337) est
  du rayonnement de cœur que les bases retirent : c'est pour cela que le facteur est plus fort que pour ITER (0,928).
  Autrement dit, TORAX + QLKNN prédit pour cette machine un confinement **inférieur d'environ un tiers** à la moyenne
  des H-modes de la base IPB98 (provisoire : couche 1,5D).
- **Référence de la machine (hfact borné à 1,2)** : H98 1,058 (rr 1,0) et 1,085 (rr 0,6) dans la convention de la base :
  la machine de référence suppose un H-mode **meilleur que la moyenne de 6 à 8 %**, pas de 20 %.
- **Leviers densité ×2 et q95** (figure 7, hfact 1,2) : la densité doublée rayonne plus (part retirée 0,47-0,49 au lieu
  de 0,33), donc à hfact égal le confinement réel supposé **baisse** : H98(P_in) 0,977-0,986 au lieu de 1,058. Le gain
  de coût de ces leviers (−18 à −21 %, `072/analyse.md`) n'est donc pas obtenu en supposant un meilleur confinement,
  au contraire ; dans la convention de la base, ces points demandent un H-mode moyen (H98 < 1).
- **Branche h** (base à rayonnement de cœur plus fort, `h_c100`) : hfact 1,0 → 0,850 ; le facteur dépend de la base.
- **SPARC H98 1,10 (A-02d, modèle à la main)** : déjà converti par A-02d/063 : 0,985 en convention P_in
  (`calculs/a02d_convention_popcon/variante_p_in.txt`) ; reste à vérifier par A-02f.

## Reste du bilan de puissance (question de A-02g, « ≈ 4,6 % de Palpha »)

Code de PROCESS v3.4.2, `process/models/physics/confinement_time.py`, lignes 154-158 (lu le 2026-12-26 sur
<https://raw.githubusercontent.com/ukaea/PROCESS/v3.4.2/process/models/physics/confinement_time.py>) :

```
p_plasma_loss_mw = (
    self.data.physics.f_p_alpha_plasma_deposited * p_alpha_total_mw
    + p_non_alpha_charged_mw
    + self.data.physics.p_plasma_ohmic_mw
)
```

puis `+= p_hcd_injected_total_mw` si le plasma n'est pas ignité, et `-=` le rayonnement selon `i_rad_loss` (lignes
160-174). Défaut, `process/data_structure/physics_variables.py` l. 731-732 : `f_p_alpha_plasma_deposited: float = 0.95`,
« Fraction of alpha power deposited in plasma. Default of 0.95 taken from https://doi.org/10.1088/0029-5515/39/12/305 »
(ITER Physics Basis 1999). Aucune base ne le modifie (`grep` sur `references/`). Donc
Palpha + Pinj + Pohm − P_loss − retiré = 0,05 Palpha − P_chargés non α. Le tableau le vérifie : le reste vaut 92-94 %
de 0,05 Palpha sur tous les points (SPARC 1,057 / 1,136 MW ; ITER 3,883 / 4,180 ; 400 MWe 15,053 / 16,336) ; la
différence (0,08 MW pour SPARC, 1,3 MW pour la machine de 400 MWe) est la puissance des produits chargés hors α
(réactions D-D), déduite, non lue dans les résultats **[à vérifier]**. **Le reste de 4,6 % est bien la part des α non
absorbée** (5 %), moins les produits chargés hors α. Pour la convention P_in d'IPB98, qui compte la puissance
absorbée, ce choix est cohérent.

**Statut** : A-02h VALIDE (2026-12-26). Valeurs de la couche 1,5D (cohérence) provisoires.
