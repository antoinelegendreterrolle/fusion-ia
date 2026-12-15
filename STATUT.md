# Statut du projet

Mis à jour : 2026-12-15 04:22

## Où on en est
- **Couche 0D (PROCESS)** : 41 campagnes calculées sur GitHub Actions et analysées ; aucune en calcul. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10). **SPARC avec QLKNN et les entrées publiées** (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %, dans le seuil de 30 %). Le modèle de dents de scie compte pour ~35 % de Q.
- **Machine de 400 MWe en 1,5D** (A-11b, provisoire) : l'oscillation vue en A-11 venait du xénon à fraction fixe, pas du cœur. Avec dents de scie, le cœur à 29 keV supposé par PROCESS disparaît (~16 keV) : 520 à 660 MW de fusion contre 1625 en 0D (−59 à −68 %), H98 ≈ 0,78 contre H = 1,2 supposé. Avec le xénon de PROCESS, le plasma s'effondre par rayonnement (seuil entre 0,75 et 0,9 × ce xénon).
- **Passerelle PROCESS → TORAX** (A-11) : les hypothèses 0D les plus fragiles sont le piédestal (SPARC sans piédestal : 1,8 MW de fusion), le facteur H = 1,2 et, désormais, la forme très piquée du cœur et le rayonnement calé en 0D.
- **Verrous de la machine de 400 MWe (0D, provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).

## Suite prévue
- A-11f : piloter le rayonnement dans la passerelle (cible Prad de PROCESS) pour comparer 0D et 1,5D à rayonnement égal ; puis A-11g : relire la cartographie 0D au H ≈ 0,8 trouvé.
- A-12 : marge L–H de SPARC avec TORAX.
- A-11e : sensibilité de QLKNN au piédestal ; A-11d : vraie géométrie SPARC (q95 4,1 contre 3,4).
- V-03 (fiche tritium) ; V-02b (8 chiffres de l'état de l'art) ; reproduire ARC (A-04) pour lever le « provisoire » 0D.
