# Statut du projet

Mis à jour : 2026-12-07 04:50

## Où on en est
- La chaîne fonctionne de bout en bout : 20 campagnes PROCESS calculées et analysées sur GitHub Actions (jusqu'à 020), une nouvelle (021, 36 configurations) en calcul.
- **SPARC est reproduit en 0D** (A-02). **ITER ne l'est pas encore** : au courant publié, Pfus est 30 % trop haut et Q 25 % trop haut, un écart compatible avec les profils et la géométrie non publiés (A-03). Tant qu'ITER n'est pas reproduit, les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (campagnes 015, 017, 019) : la machine reste faisable jusqu'à 1350 MWe (R0 13,84 m, Pfus 4281 MW, coût 384,6 m$/kWh) ; les « échecs » vus plus tôt venaient de bornes du fichier d'entrée (plafond de fusion, R0 max), pas de la physique. À 1400 MWe, deux essais s'arrêtent à moins de 0,7 % de violation avec des bornes d'ingénierie atteintes (solénoïde, nez du boîtier TF, courant par spire). Le coût est minimal vers 900 MWe (330 m$/kWh) puis remonte de 16 % à 1350 MWe : l'économie d'échelle s'arrête là. Modèle extrapolé bien au-delà d'ITER : à lire comme un indicateur de verrous, pas une prédiction.
- **Limites qui pèsent le plus** : limite de densité (×1,2 : R0 −8 %, coût −11,6 %) et q95 minimal (2,25 : R0 −6 % ; à 1000 MWe, q95 ≥ 2,5 : R0 −9,7 %, coût −11,9 %), puis confinement (H = 1,4 : R0 −6,5 %). Les aimants TF et le solénoïde saturent presque partout ; relâcher les bornes du conducteur TF ne rend presque rien (R0 −0,1 % à 1250 MWe).
- **Densité vers le bas** (campagnes 016 et 018) : faisable jusqu'à ×0,84 de la limite (R0 +8,1 %, coût +1,1 % sur la branche à faible chauffage de 75 MW). Au-delà, le solveur ne bouge plus, même pour −0,6 % ; relâcher `hfact` max (1,5) et `c_tf_turn` max (campagne 020) ne change rien (hypothèse réfutée). Les descendants du point ×0,84 le voient violer le boîtier TF de 0,84 % alors qu'il est faisable : on teste si le redémarrage par continuation est lui-même en cause (campagne 021).

## Suite prévue
- Analyser 021 : quelle borne fait passer 1400 MWe, et le test `rep084` du redémarrage (si `rep084` échoue, une partie des échecs « sans déplacement » de 014 à 020 est un artefact de la méthode).
- A-03b : compléter ITER (géométrie, profils) pour valider la chaîne. Plusieurs sources sont bloquées : voir les domaines à autoriser.
- A-05e : refaire les points clés avec le coût de l'électricité comme critère (la branche à faible chauffage y gagne).
- Relectures de la veille (V-01, V-02, V-07).
- Ensuite : A-06, le « prix » de chaque verrou.
