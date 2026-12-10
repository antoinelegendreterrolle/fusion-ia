# Statut du projet

Mis à jour : 2026-12-10 04:55

## Où on en est
- La chaîne fonctionne de bout en bout : 28 campagnes PROCESS analysées sur GitHub Actions ; **029 (grand tokamak avec le réglage de rayonnement 1,0) en calcul**.
- **SPARC et ITER sont reproduits en 0D.** ITER (scénario inductif 2, IAEA 2002) : Pfus 415,7 MW pour 400 publiés (+3,9 %), Q 9,93 pour 10 (−0,7 %), entrées toutes sourcées (`fiches/iter_0D.md`). **Robuste** (028) : sur toute l'incertitude de lecture des profils et de calage du courant, Pfus 382-451 MW et Q 9,1-10,7, dans ±15 %. Seul le confinement fait sortir de la tolérance (H ±5 % → Pfus −22 % / +23 %). SPARC : +5,6 % / +8,0 % (A-02).
- Le réglage de rayonnement 0,6 des bases du grand tokamak et de SPARC surestime la fusion d'environ 10 % ; un premier essai à 400 MWe avec 1,0 donne R0 +4,8 % et coût +6,8 %. Les conclusions du grand tokamak restent **provisoires** jusqu'à l'analyse de 029.
- **Puissance** (015-021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m) ; coût minimal vers 900 MWe. **Divertor** (022) : −2,3 % de R0 à 400 MWe, −17,8 % à 1350 MWe pour une limite relevée de 40 %.
- **Densité, série close** (016-025) : plancher = 0,97 × f_ped + 0,015 (fraction de Greenwald) ; une limite de densité à 0,65 n_GW coûte R0 +30 % et coût de l'électricité +52 % (à refaire avec 1,0 dans 029).

## Suite prévue
- Analyser 029 : les classements de verrous, le coût minimal et les « prix » (divertor, piédestal) tiennent-ils avec le réglage 1,0 ? Si oui, lever le « provisoire ».
- A-05g : SPARC avec le réglage 1,0, à partir du bilan de puissance publié.
- Clore A-05 (A-05a5, A-05e), puis A-06 : le « prix » de chaque verrou ; ARC (A-04).
- Relectures de la veille (V-02, V-07).
