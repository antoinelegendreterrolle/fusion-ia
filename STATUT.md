# Statut du projet

Mis à jour : 2026-12-11 04:45

## Où on en est
- La chaîne fonctionne de bout en bout : 32 campagnes PROCESS analysées sur GitHub Actions ; **033** (plafonds fins de puissance du grand tokamak) en calcul.
- **SPARC et ITER sont reproduits en 0D avec le réglage de rayonnement 1,0**, celui qu'imposent les définitions publiées. ITER : Pfus +3,9 %, Q −0,7 %. SPARC : Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; reste un τE trop long de 14 % à expliquer.
- **Grand tokamak avec le réglage 1,0** (provisoire, ARC non reproduit) : à 400 MWe, R0 +4,8 % et coût +6,8 % ; à 1100 MWe, +31,7 % / +43,0 %. Coût minimal vers 700 MWe. **Dernier point faisable : 1135 MWe** (R0 14,76 m) ; au-dessus, la fenêtre de puissance au bord (seuil du mode H en bas, divertor en haut) se ferme.
- **Le divertor est le verrou de la haute puissance** : le plafond passe de 1135 MWe (limite 10) à ≥ 1275 (12) et ≥ 1375 (14) ; relever la limite de 40 % rend aussi −17,5 % de R0 et −18,0 % de coût à 1100 MWe.
- **Densité** : plancher de piédestal inchangé (0,97 × f_ped + 0,015 n_GW) ; une limite à 0,65 n_GW coûte R0 +33,5 % et coût +63,3 %.

## Suite prévue
- Analyser 033 : plafonds exacts à divertor 10, 12 et 14.
- Passer les bases au réglage 1,0 (A-05h), puis relire les conclusions chiffrées de A-05.
- Reproduire ARC (A-04) pour lever le « provisoire » ; puis A-06, le « prix » de chaque verrou.
- Comprendre l'écart de τE sur SPARC (A-05g2) ; relectures de la veille (V-02, V-07).
