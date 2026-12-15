# Statut du projet

Mis à jour : 2026-12-15 01:30

## Où on en est
- **Couche 0D (PROCESS)** : 41 campagnes calculées sur GitHub Actions et analysées ; aucune en calcul. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0)** : cas publié ITER L-mode reproduit à ≤ 1,5 % (A-10, transport constant). **Passerelle PROCESS → TORAX** en place (A-11, 2026-12-15, provisoire) : avec QLKNN, la machine de 400 MWe donne Pfus 1034 MW contre 1625 en 0D (−36 %) et H98 0,88 au lieu du H = 1,2 supposé ; le cœur oscille (pas de modèle de dents de scie).
- **SPARC dans la passerelle** : PROCESS le décrit sans piédestal ; avec cette condition au bord, TORAX/QLKNN ne donne que 1,8 MW de fusion (30 MW avec un piédestal à 5 keV). La publication (Q = 9 avec TGLF + piédestal EPED) n'est pas contredite : ses entrées ne sont pas encore reproduites.
- **Verrous de la machine de 400 MWe (provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; q95 2,25 : R0 −5,6 %. Confinement dégradé faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60) : ce sont les bobines qui arrêtent.
- **Plafond de puissance fixé par le divertor** : 1138 MWe (limite 10), 1296 MWe (12), 1387 MWe (14).

## Suite prévue
- A-11c : SPARC dans la passerelle avec les entrées publiées (piédestal EPED, densité de piédestal ~3e20 m⁻³) ; retrouve-t-on Q ≈ 9 ?
- A-11b : modèle de dents de scie dans TORAX pour stabiliser le cœur du grand tokamak, puis refaire la comparaison 0D / 1,5D.
- V-02b : relire les 8 chiffres de l'état de l'art maintenant que les domaines sont autorisés.
- Reproduire ARC (A-04) pour lever le « provisoire » 0D ; fiche tritium (V-03).
