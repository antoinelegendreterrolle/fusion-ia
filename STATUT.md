# Statut du projet

Mis à jour : 2026-12-14 03:05

## Où on en est
- La chaîne fonctionne de bout en bout : 41 campagnes PROCESS calculées sur GitHub Actions et analysées ; aucune en calcul.
- **SPARC et ITER sont reproduits en 0D avec le réglage de rayonnement 1,0**, celui qu'imposent les définitions publiées. ITER : Pfus +3,9 %, Q −0,7 %. SPARC : Pfus −7,7 %, Q −10,8 % (tolérance 15 %). Il reste à expliquer un τE trop long de 14 % sur SPARC. ARC n'est pas encore reproduit : les conclusions ci-dessous restent **provisoires**.
- **Les verrous de la machine de 400 MWe tiennent au réglage 1,0** (campagne 037) : même classement ; champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; q95 2,25 : R0 −5,6 % ; la limite de β n'arrête plus rien.
- **Plafond de puissance fixé par le divertor** : **1138 MWe** avec la limite de base (10), **1296 MWe** avec 12, **1387 MWe** avec 14.
- **Confinement dégradé** (campagnes 038-041) : la machine de 400 MWe reste faisable jusqu'à **H = 0,42** (R0 18,9 m, ×2,28 ; coût ×3,60) si on relâche les bornes des bobines (solénoïde ≥ 0,20 m, 150 kA par spire TF). Le coût monte de façon régulière, de 4 à 6 % par centième de H. Aucune limite plasma n'arrête la descente : ce sont les bobines qui arrêtent, la dernière fois la protection au quench (100 s, 10 kV).
- **Densité** : une limite à 0,65 n_GW coûte R0 +33,5 % et coût +63,3 % au réglage 1,0.
- **État de l'art relu (V-02, 2026-12-14)** : 13 corrections (NIF à 12 ignitions, 7 modules d'ITER sur 9, stratégie fusion de l'UE présentée en décembre, TAE pas encore cotée) ; 8 chiffres non relus faute d'accès à leur site.

## Suite prévue
- Reproduire ARC (A-04) pour lever le « provisoire » ; puis A-06, le « prix » de chaque verrou.
- Divertor 14 avec 150 kA par spire : où se ferme la fenêtre de Psep (A-05f6) ?
- Comprendre l'écart de τE sur SPARC (A-05g2).
- Premier cas TORAX publié (A-10) ; relecture de la veille V-07 ; sites à autoriser listés dans `docs/domaines_a_autoriser.md`.
