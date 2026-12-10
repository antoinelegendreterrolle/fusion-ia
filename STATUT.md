# Statut du projet

Mis à jour : 2026-12-10 02:21

## Où on en est
- La chaîne fonctionne de bout en bout : 27 campagnes PROCESS analysées sur GitHub Actions ; **028 (robustesse ITER) en calcul**.
- **SPARC et ITER sont reproduits en 0D.** ITER (scénario inductif 2, IAEA 2002) : Pfus 415,7 MW pour 400 publiés (+3,9 %), Q 9,93 pour 10 (−0,7 %), avec des entrées toutes sourcées et des profils à piédestal ajustés à la figure publiée (`fiches/iter_0D.md`). SPARC : +5,6 % / +8,0 % (A-02).
- Leçon ITER : la part du rayonnement retirée de la puissance de perte vaut ~10 % de fusion ; la publication en retire 73 %, PROCESS 71 % avec le réglage 1,0, 52 % avec le 0,6 hérité de l'exemple. Les bases du grand tokamak et de SPARC ont 0,6 : leurs conclusions restent **provisoires** jusqu'à la vérification A-05f.
- **Puissance** (015-021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m) ; coût minimal vers 900 MWe. **Divertor** (022) : −2,3 % de R0 à 400 MWe, −17,8 % à 1350 MWe pour une limite relevée de 40 %.
- **Densité, série close** (016-025) : plancher = 0,97 × f_ped + 0,015 (fraction de Greenwald) ; une limite de densité à 0,65 n_GW coûte R0 +30 % et coût de l'électricité +52 %.

## Suite prévue
- Analyser 028 : la reproduction d'ITER tient-elle ±15 % sur toute l'incertitude de lecture des profils ?
- A-05f : refaire les points clés du grand tokamak (et SPARC) avec le réglage de rayonnement 1,0 ; si les classements de verrous tiennent, lever le « provisoire ».
- Clore A-05 (A-05a5, A-05e), puis A-06 : le « prix » de chaque verrou à 400 et ~1350 MWe ; ARC (A-04).
- Relectures de la veille (V-02, V-07).
