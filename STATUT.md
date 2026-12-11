# Statut du projet

Mis à jour : 2026-12-11 01:15

## Où on en est
- La chaîne fonctionne de bout en bout : 29 campagnes PROCESS analysées sur GitHub Actions ; **030** (grand tokamak au-dessus de 1100 MWe) et **031** (SPARC avec le réglage de rayonnement 1,0) en calcul.
- **SPARC et ITER sont reproduits en 0D.** ITER : Pfus +3,9 %, Q −0,7 %, robuste à l'incertitude de lecture (±15 %). SPARC : +5,6 % / +8,0 % avec le réglage 0,6 ; or la publication retire tout le rayonnement (réglage 1,0, ~13 MW retirés) : vérification en cours (031).
- **Grand tokamak avec le réglage 1,0** (029, provisoire) : à 400 MWe R0 +4,8 %, coût +6,8 % ; mais l'écart grandit avec la puissance : R0 +15,7 % / coût +27,4 % à 900 MWe, +31,7 % / +43,0 % à 1100 MWe. Coût minimal vers 700 MWe (et non plus 900). Au-delà de 1100 MWe : plantage numérique, à refaire (030).
- **Verrous** : mêmes contraintes actives et mêmes seuils qu'avec 0,6. Le divertor pèse plus : relever sa limite de 40 % rend −8,1 % de R0 et −13,3 % de coût à 900 MWe (deux fois plus qu'avec 0,6).
- **Densité** : plancher de piédestal inchangé (0,97 × f_ped + 0,015 n_GW) ; une limite à 0,65 n_GW coûte désormais R0 +33,5 % et coût +63,3 %.

## Suite prévue
- Analyser 030 (faisabilité et prix du divertor jusqu'à 1375 MWe) et 031 (SPARC avec 1,0).
- Si SPARC tient avec 1,0 : passer les bases au réglage 1,0 (unité dédiée) et relire les conclusions chiffrées de A-05.
- Clore A-05 (A-05a5, A-05e), puis A-06 : le « prix » de chaque verrou ; ARC (A-04).
- Relectures de la veille (V-02, V-07).
