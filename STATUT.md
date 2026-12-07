# Statut du projet

Mis à jour : 2026-12-07 02:45

## Où on en est
- La chaîne fonctionne de bout en bout : 18 campagnes PROCESS calculées et analysées sur GitHub Actions (jusqu'à 018), 2 nouvelles (019, 020) en calcul.
- **SPARC est reproduit en 0D** (A-02). **ITER ne l'est pas encore** : au courant publié, Pfus est 30 % trop haut et Q 25 % trop haut, un écart compatible avec les profils et la géométrie non publiés (A-03). Tant qu'ITER n'est pas reproduit, les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (campagnes 015 et 017) : la machine reste faisable jusqu'à 1250 MWe (R0 12,4 m, Pfus 3949 MW) ; les « échecs » vus plus tôt venaient de bornes du fichier d'entrée (plafond de fusion de 3000 MW, puis R0 max de 12 m), pas de la physique. Le coût de l'électricité est minimal vers 900 MWe (330 m$/kWh) et remonte de 8 % à 1250 MWe : l'économie d'échelle s'arrête là dans ce modèle.
- **Limites qui pèsent le plus** : limite de densité (×1,2 : R0 −8 %, coût −11,6 %) et q95 minimal (2,25 : R0 −6 % ; à 1000 MWe, q95 ≥ 2,5 : R0 −9,7 %, coût −11,9 %), puis confinement (H = 1,4 : R0 −6,5 %). Les aimants TF et le solénoïde saturent presque partout ; relâcher les bornes du conducteur TF ne rend presque rien (R0 −0,1 % à 1250 MWe).
- **Densité vers le bas** (campagnes 016 et 018) : faisable jusqu'à ×0,84 de la limite (R0 +8,1 %, coût +1,1 % sur la branche à faible chauffage de 75 MW). Au-delà, le solveur ne bouge plus, même pour −0,6 % : un coin du problème, pas une infaisabilité démontrée ; on teste si la borne de confinement (hfact max 1,2) est en cause.

## Suite prévue
- Analyser 019 (au-delà de 1250 MWe, bornes de taille et de fusion relâchées) et 020 (densité sous ×0,84, bornes de confinement et de conducteur relâchées).
- A-03b : compléter ITER (géométrie, profils) pour valider la chaîne. Plusieurs sources sont bloquées : voir les domaines à autoriser.
- A-05e : refaire les points clés avec le coût de l'électricité comme critère (la branche à faible chauffage y gagne).
- Relectures de la veille (V-01, V-02, V-07).
- Ensuite : A-06, le « prix » de chaque verrou.
