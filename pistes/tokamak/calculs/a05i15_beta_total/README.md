# A-05i15 — La limite de β 4 lᵢ s'applique-t-elle au β thermique ou au β total ?

**Statut** : VALIDE (2026-12-26). Question (1) répondue par la source ci-dessous ; question (2) par la campagne
`campagnes/072_beta_total_figure7/` (`analyse.md`) : limite sur le β total = **+3,67 %** de capex au point
densité ×2 + q95 2,0 (au lieu de +4,5 % interpolés), +1,39 % à densité ×2 ; le levier q95 2,0 n'apporte plus rien
(+0,014 %). Convention retenue : β total (`i_beta_component = 0`), provisoire ; bascule des bases : A-05i16.

## (1) Source

Documentation de PROCESS v3.4.2, `documentation/source/physics-models/plasma_beta/plasma_beta.md`
(<https://github.com/ukaea/PROCESS/blob/v3.4.2/documentation/source/physics-models/plasma_beta/plasma_beta.md>,
lue le 2026-12-25), section « Troyon Beta Limit », mot pour mot :

> By default, $\beta$ is defined with respect to the total equilibrium B-field. This can be changed depending on the setting of `i_beta_component` seen below:
>
> | 0 (default) | Apply the $\beta$ limit to the total plasma beta (including the contribution from fast alphas and  neutral beams) |
> | 1 | Apply the $\beta$ limit to only the thermal component of beta |

Même page, « Wesson Relation » : `beta_norm_max_wesson = g = 4l_i`, « based off of data taken from DIII-D shots
for β_N ≥ 2.5 » (réf. [^7] de la page : Taylor et al., OSTI 6194284, 1990) et « only recommended for high aspect
ratio tokamaks » (Wesson, *Tokamaks*, 4e éd., p. 116). Les deux références de la limite de Troyon citées par la page
sont Troyon et al., PPCF 30 (1988) 1597 (doi:10.1088/0741-3335/30/11/019) et les *ITER Physics Design Guidelines 1989*.

Sips, *Advanced scenarios for ITER operation* (arXiv:physics/0410263), p. 19-20 : la limite βN ~ 4 lᵢ est tracée
sur des βN mesurés de la base ITPA (déjà cité dans S-03).

**Lecture** : le code applique par défaut la limite au β **total** (α rapides et faisceaux compris), et les données
qui fondent 4 lᵢ sont des βN mesurés, donc totaux. Les 8 bases du projet écrivent `i_beta_component = 1`
(thermique), écart au défaut du code dont l'origine n'est pas documentée dans le dépôt. Convention retenue
(**provisoire**, confirmée par l'analyse de 072 le 2026-12-26) : `i_beta_component = 0` (total). Changer les bases sera une unité
dédiée, avec contrôles.

## Portée sur les reproductions (colonne `betaN` = βN total, `campagnes/049_arc_calage_h98/analyse.md` § 7)

βN total maximal dans les `resultats.csv` (calcul du 2026-12-25 sur les fichiers cités) : SPARC 057 1,106 ; 061 1,394 ;
ITER 028 1,900 ; ARC 047 3,029, 049 3,381, 052 3,428, **055 3,565** (base Wesson, sous 3,6 de 1 %). Les reproductions
sont en mode évaluation (pas de contrainte 24 active) ; avec la limite sur le β total, ARC sur la base Wesson
tournerait à moins de 1 % de la limite : à vérifier à l'analyse (quelle configuration de 055).

## (2) Campagne 072

9 configurations sur `references/large_tokamak_rr10_IN.DAT` (figure 7, capex) : chaîne de 059 (`ref` → `c7` →
`p7_dn2_00` → `d_dn2_q2_00`, contrôles au bit près), puis `i_beta_component = 0` depuis `c7`, `p7_dn2_00`,
`d_dn2_q2_00`, et continuation `s_bn3_80` → `s_bn3_60` (valeur saisie, β total). Valeur à remplacer :
capex +4,5 % (interpolation de `calculs/s03_relecture/relecture.txt`, point densité ×2 + q95 2,0).
