# Verrous — 070_ctl_beta_arc

_A-05i14, controle de base. La base references/arc_IN.DAT ecrit maintenant explicitement i_beta_norm_max = 1 (limite de Wesson, betaN thermique <= 4 li = 3,6 ; Sips, arXiv:physics/0410263, p. 19-20), qui etait la valeur par defaut de PROCESS v3.4.2 (campagnes/058_figure7_levier_betaN/analyse.md, section 3). Question : ce changement d'ecriture laisse-t-il les resultats inchanges ? Les configurations ctl_h1_80, aj_h1_80 sont copiees a l'identique de la campagne 052_arc_bootstrap_cale ; R0, Pfus, Q et cout doivent etre identiques au bit pres. Sinon : CIMETIERE et retour a S-03._

Configurations : 2 · faisables : 2 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 0 | 1 | 0% |
