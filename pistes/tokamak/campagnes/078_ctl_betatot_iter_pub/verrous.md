# Verrous — 078_ctl_betatot_iter_pub

_A-05i16, controle de base. La base references/iter_pub_IN.DAT ecrit maintenant i_beta_component = 0 (limite de Wesson betaN <= 4 li = 3,6 appliquee au beta TOTAL, alphas rapides compris, defaut de PROCESS v3.4.2 ; convention de A-05i15, calculs/a05i15_beta_total/README.md). Question : ce changement laisse-t-il inchanges les points dont le betaN total est sous 3,6 ? Les configurations rr10, rr10_at13 sont copiees a l'identique de la campagne 069_ctl_beta_iter_pub (betaN total rr10 1.711, rr10_at13 1.677). Critere (A-05i14) : R0, Pfus, Q et capex identiques au bit pres a un calcul anterieur de la meme configuration, ou a moins de 1e-12 en relatif. Sinon : CIMETIERE et retour a A-05i15._

Configurations : 2 · faisables : 2 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|
