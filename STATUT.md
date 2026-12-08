# Statut du projet

Mis à jour : 2026-12-08 00:55

## Où on en est
- La chaîne fonctionne de bout en bout : 21 campagnes PROCESS calculées et analysées sur GitHub Actions, une nouvelle (022, 42 configurations) en calcul.
- **SPARC est reproduit en 0D** (A-02). **ITER ne l'est pas encore** : au courant publié, Pfus est 30 % trop haut et Q 25 % trop haut, un écart compatible avec les profils et la géométrie non publiés (A-03). Tant qu'ITER n'est pas reproduit, les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (campagnes 015 à 021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m, coût 391 m$/kWh) ; 1400 MWe passe dès qu'on relâche une des bornes d'ingénierie (solénoïde, quench, courant par spire), donc pas de mur dur. Le coût est minimal vers 900 MWe (330 m$/kWh) et remonte ensuite. Modèle extrapolé bien au-delà d'ITER : à lire comme un indicateur de verrous, pas une prédiction.
- **Nouveau (021) : le divertor commande la taille à haute puissance.** Relever de 20 % la limite d'évacuation de puissance PsepBt/(q95·A·R0) (10 → 12, seuil propre au cas) réduit R0 de 18 % et le coût de 14 % à 1400 MWe ; relâcher les bornes des bobines n'apporte presque rien en plus (−0,4 %). Provisoire, cohérent avec le classement qualitatif (divertor ★★★).
- **Autres limites qui pèsent** : limite de densité (×1,2 : R0 −8 %, coût −11,6 %), q95 minimal (2,25 : R0 −6 %), confinement (H = 1,4 : R0 −6,5 %). Vers le bas, la densité reste faisable jusqu'à ×0,84 ; en dessous le solveur ne bouge plus, et ce n'est ni le pas, ni les bornes `hfact`/`c_tf_turn`, ni la méthode de redémarrage (test `rep084` réussi en 021).

## Suite prévue
- Analyser 022 : prix de la limite de divertor à 400, 900, 1200 et 1350 MWe, et densité ×0,82 avec une deuxième contrainte relâchée.
- A-06, le « prix » de chaque verrou, en s'appuyant sur ces mesures.
- A-03b : compléter ITER (géométrie, profils) pour valider la chaîne ; plusieurs sources sont bloquées (voir les domaines à autoriser).
- A-05e : refaire les points clés avec le coût de l'électricité comme critère.
- Relectures de la veille (V-02, V-07) ; V-01 est validée (plus aucun « à vérifier » dans l'état de l'art et les verrous).
