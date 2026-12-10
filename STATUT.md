# Statut du projet

Mis à jour : 2026-12-10 00:22

## Où on en est
- La chaîne fonctionne de bout en bout : 26 campagnes PROCESS analysées sur GitHub Actions ; **027 (ITER, profils à piédestal) en calcul**.
- **SPARC est reproduit en 0D** (A-02). **ITER presque** (A-03) : avec des profils paraboliques, 026 donne Pfus 598 MW pour 400 publiés (+49,5 %) ; la cause est la forme du profil (+16 % de fusion à moyennes égales, calcul à la main), pas un désaccord avec la publication. Avec des profils à piédestal ajustés à la figure publiée, un test local donne **416-464 MW et Q 9,9-11,4** (cible 400 MW, Q 10). Conclusions sur le grand tokamak encore **provisoires**.
- **Puissance** (015-021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m) ; coût minimal vers 900 MWe (330 m$/kWh). **Divertor** (022) : −2,3 % de R0 à 400 MWe, −17,8 % à 1350 MWe pour une limite relevée de 40 %.
- **Densité, série close** (016-025) : plancher = 0,97 × f_ped + 0,015 (fraction de Greenwald), confirmé à trois valeurs ; une limite de densité à 0,65 n_GW coûte R0 +30 % et coût de l'électricité +52 %.

## Suite prévue
- Analyser 027 : si Pfus et Q tiennent ±15 % avec l'incertitude de lecture, valider A-03 (fiche `iter_0D.md`) et lever le « provisoire ».
- Justifier par une source la part du rayonnement retirée de la puissance de perte (seul paramètre non publié qui compte encore).
- Clore A-05 (A-05a5, A-05e), puis A-06 : le « prix » de chaque verrou à 400 et ~1350 MWe.
- Relectures de la veille (V-02, V-07).
