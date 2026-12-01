# Analyse — campagne 001 : montée en puissance de 400 à 700 MWe

> Lecture préliminaire (29/11/2026), faite pendant la mise en place du moteur. Les
> interprétations physiques sont à confirmer par l'unité A-01. Les coûts sont en dollars
> de 1990 (modèle de coûts de PROCESS) : seules les variations relatives ont un sens ici.

## Ce que montre la campagne

| Config | R0 (m) | B0 (T) | Pfus (MW) | Q | Coût d'investissement | Coût de l'électricité |
|---|---|---|---|---|---|---|
| p400 (référence) | 8,00 | 5,08 | 2064 | 11,4 | 11,1 G$ | 555 m$/kWh |
| p500 | 8,16 | 5,36 | 2406 | 12,0 | 11,9 G$ | 482 |
| p600 | 8,41 | 5,54 | 2669 | 13,3 | 12,6 G$ | 430 |
| p700 | 8,66 | 5,72 | 2934 | 14,6 | 13,5 G$ | 394 |
| p600 à froid | — | — | — | — | non faisable | — |

1. **La continuation est indispensable.** Demander 600 MWe directement depuis le point de
   départ par défaut échoue (aucune solution faisable trouvée). En passant par 500 MWe,
   la même demande converge en une vingtaine de secondes. Un échec de PROCESS ne prouve donc pas qu'une machine est
   impossible : il faut toujours tenter une continuation avant de conclure.
2. **Économie d'échelle.** De 400 à 700 MWe (+75 %), le rayon ne croît que de 8 % et
   l'investissement de 22 %, alors que le coût de l'électricité baisse de 29 %.
3. **Les mêmes verrous saturent partout.** Les 4 points faisables sont tous bloqués par :
   - **les aimants TF** : densité de courant critique du supraconducteur, tension de décharge
     et point chaud en cas de quench, contrainte mécanique du boîtier. Quatre des sept
     contraintes toujours saturées concernent les aimants ;
   - **la limite de densité** (de type Greenwald) ;
   - **le rapport τα/τE ≥ 5** (évacuation des cendres d'hélium) ;
   - la puissance nette demandée (normal, c'est l'objectif imposé).
   Trois points sur quatre saturent aussi le solénoïde central (contrainte de Tresca, marge en
   température) et la charge sur le divertor (PsepBt/q95AR0).
4. **Deux hypothèses sont en butée** dans tous les cas : le facteur de confinement H = 1,2
   (borne max) et q95 = 3 (borne min, stabilité). La machine est donc dimensionnée par ce
   qu'on *suppose* possible en confinement et en stabilité, autant que par la technologie.

## Ce qu'on en tire pour la suite
- Les aimants dominent → la campagne **A-05a** (champ maximal de 12 à 20 T) est la plus
  prometteuse : elle teste directement le pari des aimants HTS (SPARC, ARC).
- H et q95 en butée → **A-05b/A-05c** et le « prix des verrous » (**A-06**) diront combien vaut
  chaque hypothèse.
