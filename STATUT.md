# Statut du projet

Mis à jour : 2026-12-09 01:30

## Où on en est
- La chaîne fonctionne de bout en bout : 24 campagnes PROCESS calculées et analysées sur GitHub Actions, une nouvelle (025, 30 configurations) en calcul.
- **SPARC est reproduit en 0D** (A-02). **ITER ne l'est pas encore** (Pfus +30 %, Q +25 % au courant publié, A-03) : les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (015-021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m) ; coût minimal vers 900 MWe (330 m$/kWh). **Divertor** (022) : son prix dépend de la puissance (−2,3 % de R0 à 400 MWe, −17,8 % à 1350 MWe pour une limite relevée de 40 %).
- **Densité** (023-024) : le plancher de densité vient de l'hypothèse de piédestal du cas, plancher = 0,97 × f_ped + 0,015 (en fraction de Greenwald). Confirmé à f_ped 0,85 (0,8395) et 0,75 (0,7425) à 1e-10 près, scripts commités.
- **Nouveau (024)** : à limite de densité égale, la valeur du piédestal ne change presque pas la machine (R0 ±0,43 % au plus). Ce qui coûte, c'est la limite de densité : de 1,0 à 0,75 n_GW, R0 +12,6 % et coût de l'électricité +11,5 %.

## Suite prévue
- Analyser 025 : avec R0 jusqu'à 12 m, le piédestal à 0,65 n_GW permet-il de descendre jusqu'à 0,6455 n_GW, et à quel coût ?
- Lire les sources sur la densité de piédestal mesurée (JET, ASDEX Upgrade) pour choisir une valeur réaliste.
- A-06, le « prix » de chaque verrou, à 400 et ~1350 MWe.
- A-03b : compléter ITER (géométrie, profils) pour valider la chaîne.
- Relectures de la veille (V-02, V-07).
