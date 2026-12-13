# Statut du projet

Mis à jour : 2026-12-13 04:40

## Où on en est
- La chaîne fonctionne de bout en bout : 40 campagnes PROCESS analysées sur GitHub Actions ; en calcul : **041** (plancher du confinement sous H = 0,49, courant TF relâché ; prix de la borne du solénoïde).
- **SPARC et ITER sont reproduits en 0D avec le réglage de rayonnement 1,0**, celui qu'imposent les définitions publiées. ITER : Pfus +3,9 %, Q −0,7 %. SPARC : Pfus −7,7 %, Q −10,8 % (tolérance 15 %) ; reste un τE trop long de 14 % à expliquer.
- **Les verrous de la machine de 400 MWe tiennent au réglage 1,0** (campagne 037, provisoire) : même classement ; champ crête TF en plateau à 12,2 T ; densité ×2 : R0 −15,6 % ; confinement H 1,5 : R0 −8,8 % ; q95 2,25 : R0 −5,6 %. Changement : la limite de β n'arrête plus rien. La branche économique (chauffage 75 MW) se contente de 11,06 T de champ crête.
- **Plafond de puissance fixé par le divertor** (provisoire, ARC non reproduit) : **1138 MWe** avec la limite de base (10), **1296 MWe** avec 12, **1387 MWe** avec 14 ; à 1000 MWe, abaisser q95 à 2,5 réduit R0 de 12 % et le coût de 19 %.
- **Densité** : une limite à 0,65 n_GW coûte R0 +33,5 % et coût +63,3 % au réglage 1,0.
- **Confinement dégradé** (campagnes 038-040, provisoire) : la machine de 400 MWe reste faisable jusqu'à H = 0,49 (R0 15,43 m, +86 % ; coût ×2,52) si le solénoïde peut descendre sous 0,30 m ; le saut de coût de +21,7 % vu à H = 0,51 venait de cette borne d'épaisseur, pas de la physique (sans elle : −15,1 % à H = 0,51, pente régulière).

## Suite prévue
- Analyser 041 : plancher de H sous 0,49 avec 150 kA par spire TF, et prix de la borne du solénoïde de H 0,55 à 0,52 (A-05i5).
- Reproduire ARC (A-04) pour lever le « provisoire » ; puis A-06, le « prix » de chaque verrou.
- Divertor 14 avec 150 kA : où se ferme la fenêtre de Psep (A-05f6) ?
- Comprendre l'écart de τE sur SPARC (A-05g2) ; relectures de la veille (V-02, V-07).
