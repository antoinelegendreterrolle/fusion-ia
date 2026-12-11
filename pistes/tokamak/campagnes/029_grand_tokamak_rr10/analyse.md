# Analyse — 029_grand_tokamak_rr10 (A-05f, **provisoire**)

Question (voir `campagne.json`) : les conclusions tirées du grand tokamak (base
`references/large_tokamak_IN.DAT`, `f_p_plasma_core_rad_reduction` = 0,6 hérité de l'exemple
PROCESS) tiennent-elles avec rr = 1,0, la valeur qui reproduit le bilan de puissance publié
d'ITER (A-03, campagnes 027-028) ?

Toutes les valeurs ci-dessous viennent de `resultats.csv` / `resultats.jsonl` de cette
campagne, et pour les homologues rr 0,6 des `resultats.csv` de 022 (puissance, divertor,
densité) et 025 (piédestal). **Provisoire** : ARC (A-04) n'est pas reproduit et SPARC n'a pas
été revérifié à rr 1,0 (A-05g).

## Bilan

51 configurations, 40 faisables. Les 11 non faisables : `fp65_064` (attendu, sous le seuil
de piédestal) et toute la série puissance à partir de 1150 MWe (voir § 2, non informatif).

## Contrôles

- `p400` et `ref` : R0 7,92605 m, coût 565,11, Pfus 2142,97 MW, identiques à 022 et 025.
- Continuation rr 0,6 → 0,8 → 1,0 réussie depuis `p400` et depuis `ref` (deux chemins,
  résultats identiques) : `p400_rr08` R0 8,09848 m (+2,18 %) ; `p400_rr10` R0 8,30607 m
  (**+4,79 %**), coût 603,60 (**+6,81 %**), Pfus 2156,96 MW (+0,65 %). Conforme au test local
  du 2026-12-10.
- Plancher de piédestal (`verif_seuil_piedestal.py`, copie de celui de 025) : zéro de la
  marge de con081 en f_lim = 0,64550 (f_ped 0,65, 8 points, écart 7,2e-12 à l'analytique) et
  0,83950 (f_ped 0,85, 5 points, écart −2,7e-12). `fp65_065` faisable, `fp65_064` non
  (densité et boîtier TF violés). **Les seuils sont indépendants de rr**, comme attendu (ils
  sont géométriques). La seconde partie de la sortie du script (« R0 à f_lim égal ») mélange
  ici des points de rr et de puissance différents : sans objet pour cette campagne.

## 1. Série puissance : l'économie d'échelle disparaît plus tôt

| Point rr 1,0 | R0 (m) | coût | Pinj (MW) | H | homologue rr 0,6 | R0 (m) | coût | Pinj | ΔR0 | Δcoût |
|---|---|---|---|---|---|---|---|---|---|---|
| `p400_rr10` | 8.3061 | 603.61 | 200.0 | 1.200 | `p400` (022) | 7.9261 | 565.11 | 200.0 | +4.8 % | +6.8 % |
| `r500` | 8.5818 | 520.10 | 200.0 | 1.200 | `p500` | 8.1587 | 482.14 | 200.0 | +5.2 % | +7.9 % |
| `r600` | 8.8387 | 414.94 | 76.2 | 1.200 | `p600` | 8.4102 | 429.52 | 200.0 | +5.1 % | −3.4 % |
| `r700` | 9.4205 | 403.57 | 75.3 | 1.091 | `p700` | 8.6639 | 394.03 | 200.0 | +8.7 % | +2.4 % |
| `r800` | 10.1494 | 408.38 | 75.0 | 0.973 | `p800` | 8.9257 | 344.98 | 121.7 | +13.7 % | +18.4 % |
| `r900` | 10.9077 | 420.67 | 75.1 | 0.877 | `p900` | 9.4268 | 330.32 | 84.1 | +15.7 % | +27.4 % |
| `r925` | 11.1225 | 425.63 | 75.0 | 0.857 | `g925` | 9.5533 | 330.80 | 86.1 | +16.4 % | +28.7 % |
| `r950` | 11.4436 | 436.48 | 75.0 | 0.839 | `g950` | 9.6831 | 334.34 | 100.6 | +18.2 % | +30.5 % |
| `r975` | 11.8210 | 439.55 | 75.0 | 0.819 | `g975` | 9.8149 | 334.79 | 101.9 | +20.4 % | +31.3 % |
| `r1000` | 12.2076 | 444.64 | 75.0 | 0.799 | `g1000` | 9.9477 | 335.67 | 104.2 | +22.7 % | +32.5 % |
| `r1050` | 13.0093 | 460.09 | 75.0 | 0.762 | `g1050` | 10.2153 | 337.63 | 107.4 | +27.4 % | +36.3 % |
| `r1100` | 13.8717 | 478.18 | 75.0 | 0.726 | `g1100` | 10.5293 | 334.38 | 75.0 | +31.7 % | +43.0 % |

- L'écart dû à rr croît avec la puissance : +4,8 % de R0 à 400 MWe, +15,7 % à 900,
  **+31,7 % à 1100 MWe** (coût +6,8 % → +27,4 % → **+43,0 %**).
- **Coût minimal** : vers **700 MWe** (`r700` 403,57) au lieu de 900 MWe (330,31 à rr 0,6) ;
  le minimum monte de 22,2 %. De 700 à 1100 MWe le coût remonte de **+18,5 %** (478,18),
  alors qu'à rr 0,6 il était plat de 900 à 1100 (334,38, +1,2 %).
- **Branche de chauffage** : à rr 1,0 la solution passe sur la branche à faible Pinj
  (≈ 75 MW) dès 600 MWe (`r600` Pinj 76,2 MW), contre 800-900 MWe à rr 0,6. Les écarts de
  coût à 600 et 700 MWe mélangent deux branches (le −3,4 % à 600 MWe n'est pas un gain dû à
  rr) ; les comparaisons à partir de 800 MWe sont faites entre points de la même branche.
- **Verrous** : au-dessus de 700 MWe, `hfact` quitte sa borne max (1,091 à 700, 0,726 à
  1100) : le confinement n'est plus limitant ; τα/τE, Pnet, PsepBt/qAR, densité et les
  contraintes de bobines restent actives. À 1100 MWe, Psep > PLH est active (comme `g1100`
  à rr 0,6), le TF Jcrit n'est plus active, et `dr_cs` min, quench max, `f_a_tf_turn_cable_copper`
  max sont atteintes (`r1100`, colonne `bornes_atteintes`) ; Te 14,01 keV et ne 5,375e19 m⁻³
  contre 16,59 keV et 7,2475e19 pour `g1100`. Hypothèse de mécanisme (non vérifiée) : à rr 1,0,
  le rayonnement de cœur (Prad 565 MW à 1100 MWe, colonne `Prad_MW`) est entièrement retiré de
  la puissance de perte, la fenêtre de Psep entre PLH et la limite de divertor se ferme plus
  tôt et la machine grossit pour l'élargir.

## 2. Au-dessus de 1100 MWe : non informatif

`r1150` (pas de 50 MWe depuis `r1100`) a planté : `code_1` en 11,4 s, exception
`scipy.optimize.newton` « Failed to converge after 50 iterations, value is nan » (colonne
`erreur` du jsonl). `campagne.py` a alors démarré **à froid** ses descendants (`r1200` à
`r1375`, `r1200_pd12/14`, `r1350_pd12/14`) : les 9 sorties sont identiques (R0 8,0 m, Pnet
96,2 MW, `ifail` 5, point de départ de la base). **Aucune infaisabilité n'est établie au-dessus
de 1100 MWe** (règle 4) → campagne 030 (pas fins depuis `r1100`, autre chemin depuis `r1050`).

## 3. Prix de la limite de divertor : il double à 900 MWe

| Puissance | rr 1,0, PsepBt/qAR 12 | rr 1,0, 14 | rr 0,6 (022), 14 |
|---|---|---|---|
| 400 MWe | R0 −1,61 %, coût −2,20 % | R0 −3,12 %, coût −4,22 % | −2,34 % / −3,13 % |
| 900 MWe | R0 −4,40 %, coût −7,48 % | R0 **−8,11 %**, coût **−13,31 %** | −4,27 % / −6,93 % |

(`p400_rr10_pd12` 8,1726 m / 590,33 ; `p400_rr10_pd14` 8,0468 m / 578,11 ; `r900_pd12`
10,4274 m / 389,20 ; `r900_pd14` 10,0232 m / 364,67 ; référence `p400_rr10` et `r900`.) À
1200 et 1350 MWe : non informatif (§ 2). La conclusion de A-05d6 (le divertor commande la
taille quand la puissance monte) tient et se renforce : à rr 1,0 il pèse déjà à 900 MWe
autant qu'à ~1200 MWe avec rr 0,6.

## 4. Densité et piédestal : seuils inchangés, prix un peu plus élevé

- Murs : 0,8395 n_GW (f_ped 0,85) et 0,6455 (f_ped 0,65) inchangés (Contrôles).
- `dnb084` R0 8,7513 m, coût 594,05 (+2,2 % / +4,0 % vs `dnb084` de 022). Comme à rr 0,6,
  la série descend sur la branche à faible Pinj, mais dès ×0,90 (`dnb0_90` Pinj 75,0 MW)
  au lieu de ×0,84 ; d'où des écarts de coût négatifs à ×0,90-0,86 (branches différentes).
- Prix d'une limite de densité à 0,65 n_GW (`fp65_065` vs `ref_rr10`) : R0 **+33,5 %**
  (11,0871 m), coût **+63,3 %** (985,62), contre +30,4 % / +52,1 % à rr 0,6 (025). À
  0,66 n_GW : +30,7 % / +55,8 %. `hfact` quitte sa borne dès f_lim ≈ 0,80 (1,178) au lieu de
  ≈ 0,72.
- À f_lim = 1 (Greenwald plein), abaisser f_ped de 0,85 à 0,65 coûte +1,2 % de R0 et +2,4 %
  de coût (`ref_fp65` vs `ref_rr10`) ; à rr 0,6 c'était −0,5 % (`ref_fp65` 7,8859 m de 025) :
  effet petit, de signe opposé, sur la même branche (Pinj 200 MW).

## Conclusion

1. **Classement des verrous** : inchangé dans sa forme (mêmes contraintes actives, mêmes
   seuils de densité, divertor dominant quand la puissance monte), mais **les chiffres
   changent beaucoup au-dessus de ~700 MWe**. Les conclusions chiffrées de A-05d (coût minimal
   vers 900 MWe à 330,3 ; coût plat jusqu'à 1350 MWe à +16,4 %) et de A-05d6 (prix du divertor
   par puissance) sont propres à rr 0,6 et doivent être lues avec rr 1,0 : minimum vers
   700 MWe à 403,57, +18,5 % dès 1100 MWe, prix du divertor doublé à 900 MWe.
2. À 400 MWe (point de la référence), l'effet est modéré et uniforme : R0 +4 à +7 %, coût
   +5 à +10 % sur toutes les variantes (divertor, piédestal, densité sur même branche).
3. La question « faisable jusqu'à quelle puissance à rr 1,0 » reste ouverte (crash
   numérique à 1150 MWe) → A-05f2, campagne 030.

Rien ne contredit une publication (le grand tokamak est un cas d'exemple de PROCESS, pas
une machine publiée) : pas de PR (règle 9). Toutes les conclusions restent **provisoires**.
