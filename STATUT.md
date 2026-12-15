# Statut du projet

Mis à jour : 2026-12-15 02:55

## Où on en est
- **Couche 0D (PROCESS)** : 41 campagnes calculées sur GitHub Actions et analysées ; aucune en calcul. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10, transport constant). **SPARC avec QLKNN et les entrées publiées** (A-11c, provisoire) : Q 11,1 contre 9,0 pour TRANSP + TGLF (+23 %, dans le seuil de 30 %), H98 1,09 contre 1,0, ⟨Te⟩ 8,8 contre 8,2 keV. Le modèle de dents de scie compte pour ~35 % de Q.
- **Passerelle PROCESS → TORAX** (A-11, provisoire) : l'hypothèse 0D la plus fragile est le piédestal. SPARC décrit par PROCESS (sans piédestal) ne donne que 1,8 MW de fusion ; avec le piédestal publié, on retrouve l'article. TORAX + QLKNN est deux fois plus sensible au piédestal que TRANSP + TGLF (Q ÷5,9 contre ÷3,0 pour un piédestal deux fois plus froid).
- **Machine de 400 MWe** : avec QLKNN, Pfus 1034 MW contre 1625 en 0D (−36 %), H98 0,88 au lieu du H = 1,2 supposé ; le cœur oscille faute de dents de scie (A-11b).
- **Verrous de la machine de 400 MWe (0D, provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60). Plafond de puissance fixé par le divertor : 1138 / 1296 / 1387 MWe (limite 10 / 12 / 14).

## Suite prévue
- A-11b : ajouter les dents de scie (modèle simple, déjà testé sur SPARC) au grand tokamak et refaire la comparaison 0D / 1,5D.
- A-12 : marge L–H de SPARC avec TORAX (dépendances maintenant validées).
- A-11e : comprendre pourquoi QLKNN est plus sensible au piédestal que TGLF ; A-11d : vraie géométrie SPARC (q95 4,1 contre 3,4).
- V-02b : relire les 8 chiffres de l'état de l'art ; reproduire ARC (A-04) pour lever le « provisoire » 0D ; fiche tritium (V-03).
