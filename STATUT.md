# Statut du projet

Mis à jour : 2026-12-13 00:45

## Où on en est
- La chaîne fonctionne de bout en bout : 38 campagnes PROCESS analysées sur GitHub Actions ; en calcul : **039** (plancher du confinement `hfact` sous 0,55, pas de 0,01).
- **SPARC et ITER sont reproduits en 0D avec le réglage de rayonnement 1,0**, celui qu'imposent les définitions publiées. ITER : Pfus +3,9 %, Q −0,7 %. SPARC : Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; reste un τE trop long de 14 % à expliquer.
- **Les verrous de la machine de 400 MWe tiennent au réglage 1,0** (campagne 037, provisoire) : même classement ; champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; q95 2,25 : R0 −5,6 %. Changement : la limite de β n'arrête plus rien. La branche économique (chauffage 75 MW) se contente de 11,06 T de champ crête.
- **Plafond de puissance fixé par le divertor** (provisoire, ARC non reproduit) : **1138 MWe** avec la limite de base (10), **1296 MWe** avec 12, **1387 MWe** avec 14 ; à 1000 MWe, abaisser q95 à 2,5 réduit R0 de 12 % et le coût de 19 %.
- **Densité** : une limite à 0,65 n_GW coûte R0 +33,5 % et coût +63,3 % au réglage 1,0.
- **Confinement dégradé** (campagne 038, provisoire) : la machine de 400 MWe reste faisable jusqu'à H = 0,55 (R0 13,34 m, coût ×2,08) ; l'échec apparent à H = 0,60 venait d'une borne de taille de l'outil.

## Suite prévue
- Analyser 039 : où est le vrai plancher du confinement sous H = 0,55 (A-05i3) ?
- Reproduire ARC (A-04) pour lever le « provisoire » ; puis A-06, le « prix » de chaque verrou.
- Divertor 14 avec 150 kA : où se ferme la fenêtre de Psep (A-05f6) ?
- Comprendre l'écart de τE sur SPARC (A-05g2) ; relectures de la veille (V-02, V-07).
