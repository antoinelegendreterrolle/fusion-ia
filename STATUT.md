# Statut du projet

Mis à jour : 2026-12-08 04:45

## Où on en est
- La chaîne fonctionne de bout en bout : 23 campagnes PROCESS calculées et analysées sur GitHub Actions, une nouvelle (024, 24 configurations) en calcul.
- **SPARC est reproduit en 0D** (A-02). **ITER ne l'est pas encore** : au courant publié, Pfus est 30 % trop haut et Q 25 % trop haut, un écart compatible avec les profils et la géométrie non publiés (A-03). Tant qu'ITER n'est pas reproduit, les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (campagnes 015 à 021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m) ; 1400 MWe passe dès qu'on relâche une borne d'ingénierie. Le coût est minimal vers 900 MWe (330 m$/kWh). Modèle extrapolé bien au-delà d'ITER : à lire comme un indicateur de verrous, pas une prédiction.
- **Le prix du divertor dépend de la puissance** (022) : relever de 40 % la limite PsepBt/(q95·A·R0) réduit R0 de 2,3 % à 400 MWe mais de 17,8 % à 1350 MWe ; au-dessus de ~1200 MWe, c'est le verrou dominant.
- **Nouveau (023) : le « mur » de densité à ×0,84 est expliqué.** Le cas fixe la densité du piédestal à 85 % de la limite de Greenwald (valeur par défaut de PROCESS) et impose une densité centrale au moins égale ; le profil le plus creux possible a alors une densité moyenne de 0,8395 fois la limite. Sous ×0,84, le problème n'a pas de solution : ce n'était ni un défaut du solveur ni une limite physique, mais deux hypothèses d'entrée incompatibles (vérifié à 8e-12 près sur 20 points, script commité).

## Suite prévue
- Analyser 024 : le seuil se déplace-t-il comme prévu quand on abaisse le piédestal (0,75 → 0,7425 ; 0,65 → 0,6455), et combien coûte cette hypothèse en taille et en coût ?
- A-06, le « prix » de chaque verrou, à deux puissances (400 et ~1350 MWe), puisque le classement en dépend.
- A-03b : compléter ITER (géométrie, profils) pour valider la chaîne ; plusieurs sources sont bloquées (voir les domaines à autoriser).
- A-05e : refaire les points clés avec le coût de l'électricité comme critère.
- Relectures de la veille (V-02, V-07).
