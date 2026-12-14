# Statut du projet

Mis à jour : 2026-12-14 04:45

## Où on en est
- **Couche 0D (PROCESS)** : 41 campagnes calculées sur GitHub Actions et analysées ; aucune en calcul. SPARC et ITER sont reproduits avec le réglage de rayonnement 1,0 (ITER : Pfus +3,9 %, Q −0,7 % ; SPARC : Pfus −7,7 %, Q −10,8 %, tolérance 15 %). ARC n'est pas encore reproduit : les conclusions 0D restent **provisoires**.
- **Couche 1,5D (TORAX 2.0.0) validée sur le cas publié** (A-10, 2026-12-14) : le cas ITER L-mode comparé à RAPTOR dans l'article TORAX est reproduit à **≤ 1,5 %** sur les profils (Ti 1,30 %, Te 0,14 %, ne 0,04 %, q 0,55 %) et les traces temporelles, comme dans l'article. Limite : transport à coefficients constants seulement. 12 s de calcul.
- **Verrous de la machine de 400 MWe (provisoire)** : champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; q95 2,25 : R0 −5,6 %.
- **Plafond de puissance fixé par le divertor** : 1138 MWe (limite 10), 1296 MWe (12), 1387 MWe (14). **Confinement dégradé** : faisable jusqu'à H = 0,42 (R0 18,9 m, coût ×3,60) en relâchant les bornes des bobines ; ce sont les bobines qui arrêtent, pas le plasma.
- **État de l'art relu (V-02)** : 13 corrections ; 8 chiffres non relus faute d'accès à leur site.

## Suite prévue
- Passerelle PROCESS → TORAX (A-11) : comparer le Q prédit en 0D et en 1,5D sur SPARC et la machine de référence.
- Reproduire ARC (A-04) pour lever le « provisoire » 0D ; puis A-06, le « prix » de chaque verrou.
- Fiche tritium (V-03), qui prépare le calcul du TBR (A-20).
- Petits écarts TORAX 2.0.0 / 2024 (A-10b) et cas dynamique de 300 s (A-10c), en P3.
