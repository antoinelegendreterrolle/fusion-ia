# Verrous — 052_arc_bootstrap_cale

_A-04e (suite de 049 et A-04d). En 049, Pfus 525 MW demande H98 2,03-2,10 et Q y depasse de +32 a +115 % parce que le bootstrap de PROCESS (Wilson, alphaj 1,0 par defaut) monte a 0,74-0,86 contre 0,63 publie, donc Pinj baisse. A-04d : alphaj 2,79 redonne fBS 0,63 au point publie. Question : avec un bootstrap cale (alphaj 2,79 ; alphaj de Wesson calcule par PROCESS ; modele de Sauter), Q revient-il dans +-15 % de 13,6 la ou Pfus vaut 525 MW (ou dans +-15 %), et Pinj se rapproche-t-elle de 38,6 MW ? alphaj ne change ici que le bootstrap (Ip par la loi ITER i_plasma_current 4, li saisi 0,9). Lecture a de 049 (kappa 1,84 separatrice, delta 0,4, q95 5,6, Ip 7,77 MA). Controle : ctl_h1_80 = 049/a_h1_80. Test local : Sauter sature sur f_c_plasma_bootstrap_max 0,95 des H98 1,8 (Pinj 5,3 MW) : la serie sau_ montre jusqu ou va ce plafond. Colonnes fBS et alphaj ajoutees a campagne.py. Base references/arc_IN.DAT non modifiee._

Configurations : 19 · faisables : 19 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
| Neutron wall load upper limit | 1 | 1 | 5% |
| Alpha to energy confinement ratio (τ α/τₑ) lower limit | 0 | 1 | 0% |
