# Statut du projet

Mis à jour : 2026-12-07 01:00

## Où on en est
- La chaîne fonctionne de bout en bout : 16 campagnes PROCESS calculées et analysées sur GitHub Actions (jusqu'à 016), 2 nouvelles (017, 018) en calcul.
- **SPARC est reproduit en 0D** (A-02). **ITER ne l'est pas encore** : au courant publié, Pfus est 30 % trop haut et Q 25 % trop haut, un écart compatible avec les profils et la géométrie non publiés (A-03). Tant qu'ITER n'est pas reproduit, les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (campagne 015) : le plafond de fusion de 3000 MW du fichier d'entrée expliquait la perte de faisabilité à 925 MWe ; relevé à 4000 MW, la machine reste faisable jusqu'à 1200 MWe (R0 11,7 m, Pfus 3791 MW). Le coût de l'électricité est minimal vers 900 MWe (330 m$/kWh) et remonte de 5,5 % à 1200 MWe : l'économie d'échelle s'arrête là dans ce modèle.
- **Limites qui pèsent le plus** : limite de densité (×1,2 : R0 −8 %, coût −11,6 %) et q95 minimal (2,25 : R0 −6 % ; à 1000 MWe, q95 ≥ 2,5 : R0 −9,7 %, coût −11,9 %), puis confinement (H = 1,4 : R0 −6,5 %). Les aimants TF et le solénoïde saturent presque partout.
- **Densité vers le bas** (campagne 016) : faisable jusqu'à ×0,84 de la limite (R0 +8,1 %) ; sur la branche à faible chauffage (75 MW) le coût ne monte que de 1,1 %. Au-delà (×0,82, 1250 MWe) les calculs échouent sans déplacement du solveur : ce n'est pas une infaisabilité démontrée.

## Suite prévue
- Analyser 017 (1200 → 1250 MWe, pas fins) et 018 (limite de densité sous ×0,84, pas fins).
- A-03b : compléter ITER (géométrie, profils) pour valider la chaîne. Plusieurs sources sont bloquées : voir les domaines à autoriser.
- A-05e : refaire les points clés avec le coût de l'électricité comme critère (la branche à faible chauffage y gagne).
- Relectures de la veille (V-01, V-02, V-07).
- Ensuite : A-06, le « prix » de chaque verrou.
