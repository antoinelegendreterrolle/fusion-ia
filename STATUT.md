# Statut du projet

Mis à jour : 2026-12-08 12:00

## Où on en est
- La chaîne fonctionne de bout en bout : 22 campagnes PROCESS calculées et analysées sur GitHub Actions, une nouvelle (023, 23 configurations) en calcul.
- **SPARC est reproduit en 0D** (A-02). **ITER ne l'est pas encore** : au courant publié, Pfus est 30 % trop haut et Q 25 % trop haut, un écart compatible avec les profils et la géométrie non publiés (A-03). Tant qu'ITER n'est pas reproduit, les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (campagnes 015 à 021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m) ; 1400 MWe passe dès qu'on relâche une borne d'ingénierie, donc pas de mur dur. Le coût est minimal vers 900 MWe (330 m$/kWh). Modèle extrapolé bien au-delà d'ITER : à lire comme un indicateur de verrous, pas une prédiction.
- **Nouveau (022) : le prix du divertor dépend de la puissance.** Relever de 40 % la limite d'évacuation de puissance PsepBt/(q95·A·R0) (10 → 14, seuil propre au cas) réduit R0 de 2,3 % à 400 MWe, 4,3 % à 900, 10,2 % à 1200 et 17,8 % à 1350 MWe. Au-dessus de ~1200 MWe, la puissance au séparatrice est coincée entre le seuil du mode H et la limite du divertor : c'est là que le divertor devient le verrou dominant, et c'est lui qui fait remonter le coût au-delà de 900 MWe.
- **Autres limites qui pèsent** (à 400 MWe) : limite de densité (×1,2 : R0 −8 %), q95 minimal (2,25 : R0 −6 %), confinement (H = 1,4 : R0 −6,5 %). Vers le bas, la densité reste faisable jusqu'à ×0,84 ; en dessous le solveur ne fait aucun pas, et aucun relâchement testé (6 contraintes ou bornes) ni le redémarrage n'y change rien.

## Suite prévue
- Analyser 023 : descente de la limite de densité depuis deux autres branches (400 MWe avec divertor relâché, 900 MWe).
- A-06, le « prix » de chaque verrou, à deux puissances (400 et ~1350 MWe), puisque le classement en dépend.
- A-03b : compléter ITER (géométrie, profils) pour valider la chaîne ; plusieurs sources sont bloquées (voir les domaines à autoriser).
- A-05e : refaire les points clés avec le coût de l'électricité comme critère.
- Relectures de la veille (V-02, V-07).
