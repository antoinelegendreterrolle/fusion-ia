# A-11p — Audit du facteur 200 de diffusion du courant dans les résultats à dents de scie (provisoire)

**Question (DESK, A-11p).** A-11n a montré sur SPARC que le facteur `current_diffusion_time_reduction_factor` = 200
de la passerelle (`../a11_passerelle/passerelle.py`, l. 165) fait partir le déclencheur de dents de scie à chaque pas.
Les autres résultats à dents de scie de la passerelle (grand tokamak A-11b, machine de 400 MWe A-11g/A-11h, A-11i à
A-11m) changent-ils de plus de 2 % si l'on revient à la diffusion physique (facteur 1) ? Puis : pourquoi le cœur de
SPARC reste-t-il froid à T_ped/2 (Te(0) ≤ 9 keV) ?

**Scripts.**
- `cas_p.py` : reprend sans changement la configuration de A-11b (`../a11b_grand_tokamak_scie/cas_scie.py`, variantes
  `scie_sansxe` et `scie_xe075`) et celle de A-11h / A-11m (`m_c0NN` des campagnes 042/043, αn 1,0, rayonnement piloté
  f = fraction PROCESS − 0,203) ; seul changement : facteur 200 jusqu'à `--t_bascule`, puis 1. Crashs comptés par les
  pas < 1e-4 s (comme `../a11n_scie/cas_n.py`). Sorties `p_<cas>_<réglage>.json`.
- `sparc_p.py` : rejoue `../a11n_scie/cas_n.py` (runpy, sans le modifier) en changeant le χ du patch central.
- `tableau.py` → `tableau.txt` : **tous les chiffres ci-dessous en viennent.**
- 16 calculs TORAX 2.0.0 locaux (diagnostic de points existants, pas une exploration), 30-60 s chacun.

## Résultats (provisoire)
1. **Contrôles** : avec le facteur 200, `gt_sansxe` redonne le JSON commité de A-11b (521,65 MW, écart 0,00 %) et
   `m_c077` celui de A-11m / A-11h (1700,91 MW, 0,00 %). Comme sur SPARC, le déclencheur part presque à chaque pas :
   993 crashs sur 5090 pas (période 0,049 s) pour `gt_sansxe`, 193 sur 387 (0,259 s) pour `m_c077`.
2. **Avec la diffusion physique (facteur 1 après 50 s, fenêtre 75-100 s)**, la période passe à 4,5-6,6 s, q0 remonte
   de 0,896-0,973 à 1,000-1,007, Te0 de 15,9-20,1 à 24,3-26,1 keV, et la fusion monte nettement :
   - grand tokamak sans xénon (`gt_sansxe`) : 521,6 → **632,2 MW (+21,2 %)** ; H98 0,771 → 0,800 ;
   - grand tokamak, 0,75 × xénon (`gt_xe075`) : 663,2 → **771,7 MW (+16,4 %)** (toujours oscillant, 589-977 MW) ;
   - machine de 400 MWe, `m_c077` (H 0,77) : 1700,9 → **1889,5 MW (+11,1 %)** ; `m_c080` (H 0,80) : 1579,6 → 1757,7 MW
     (+11,3 %).
   Le critère de 2 % du DESK est dépassé partout.
3. **Stabilité** : prolongés jusqu'à 200 s (fenêtre 150-200 s), `gt_sansxe` donne 629,1 MW (−0,5 %) et `m_c077`
   1873,6 MW (−0,8 %) : l'écart au facteur 200 reste de +20,6 % et +10,2 %. Amplitude de W sur la fenêtre 1,7-3,9 %
   (cycles de dents de scie de 4-9 s), contre 0,02 % avec le facteur 200.
4. **Point de cohérence 0D/1,5D de la machine de 400 MWe** (branche Pinj 75 MW) : écart TORAX/PROCESS +10,72 %
   (H 0,77), +3,62 % (0,80), −0,61 % (0,82), −6,34 % (0,85). Écart nul interpolé à **H ≈ 0,817** (0,813 en appliquant
   la correction de fenêtre longue de `m_c077`), contre 0,769 dans A-11h. Interpolé dans `resultats.csv` de la campagne
   043 : R0 ≈ 9,985-10,011 m (**+19,6 à +19,9 %** contre `ref` 8,34772 m), coût ≈ 723,1-726,7 (**+35,0 à +35,7 %**
   contre 535,52), au lieu de +23,7 % et +43,9 % (`../../campagnes/043_hfact_branche_basse/analyse.md`).
5. **SPARC, cœur froid à T_ped/2** (réglage `n5` de A-11n) : diviser par 10 le χ du patch central (1 → 0,1 m²/s) ne
   change Te0 que de 8,91 à 9,02 keV et Q de 2,2216 à 2,2368 (+0,7 %) ; `flattening_factor` 1,01 → 1,001 : Te0 8,90 keV,
   Q 2,2183. Au point EPED, patch χ 0,1 : Q 12,05 (−0,7 %). Rapport Q(1/2)/Q(EPED) 0,186 (0,183 dans A-11n ; publié
   0,339). `mixing_radius_multiplier` = 1,0 est refusé par TORAX 2.0.0 (« All values must be greater than 1.0 »).
   Ni le patch ni l'aplatissement n'expliquent le cœur froid ; la fréquence non plus (A-11n : Te0 ≤ 8,90 keV à période
   0,544 s). Reste le profil de q dans le cœur (ρ(q=1) ≤ 0,27 contre r/a ≈ 0,5 publié), donc la géométrie (A-11d).

## Lecture
- Le facteur 200, choisi pour atteindre vite l'équilibre du courant, **sous-estime la fusion de 10 à 21 %** dans tous
  les calculs à dents de scie de la passerelle : il fait crasher le cœur en permanence et le maintient sous q0 < 1
  au lieu de laisser des cycles de plusieurs secondes.
- Conséquences sur les résultats déjà validés : A-11b (« les dents de scie coûtent ≈ 58 % de la fusion », 1235,5 →
  521,6 MW) devient ≈ 49 % (1235,5 → 632,2 MW) ; le H de cohérence de la machine de 400 MWe passe de ≈ 0,77 à
  **≈ 0,81-0,82**, la pénalité de taille de +24 % à ≈ +20 % et celle de coût de +44 % à ≈ +35 %. A-11i à A-11l
  (sensibilité au piquage) ont été calculés avec le facteur 200 : leurs écarts relatifs sont à refaire (nouvelle unité).
- Les calculs sans dents de scie (A-11, A-11c sans `scie`) ne sont pas concernés par ce mécanisme.

## Limites
- Bascule à 50 s : le profil de courant hors de q = 1 est celui qu'a construit le facteur 200 ; le temps résistif de
  ces machines est bien plus long que 150 s, l'état n'est pas un équilibre résistif complet (même limite que A-11n).
- Fenêtres de 25 s : 4 à 6 crashs seulement ; contrôlé à 200 s pour 2 points (écart ≤ 0,8 %).
- Interpolation linéaire du H de cohérence entre 0,80 et 0,82 ; points 0,82 et 0,85 sans témoin facteur 200.
- Modèle de dents de scie « simple » de TORAX 2.0.0 (pas Porcelli) ; géométrie ITER hybride remise à l'échelle ;
  chaîne 0D non validée sur ARC : **provisoire** (règle 3).

## Relecture (contre-expertise A-11p, exécution différente, 2026-12-28 03:20) — confirmé (provisoire)
Scripts et sorties : `relecture/relecture.py` → `relecture/relecture.txt` ; 4 calculs TORAX 2.0.0 locaux
(`relecture/p_*_rel_*.json`, lancés avec `cas_p.py` sans le modifier, puis déplacés).
- **Source primaire** (code de TORAX 2.0.0 installé, `torax/_src/config/numerics.py`, docstring de `Numerics`) :
  « current_diffusion_time_reduction_factor: Factor dividing the transient term in the poloidal flux ($psi$) PDE to
  reduce the current diffusion timescale toward the energy confinement timescale, for testing purposes. Does not modify
  physical conductivity, loop voltage, or Ohmic heating. » Valeur par défaut : `ValidatedDefault(1.0)` (même fichier).
  Le déclencheur `simple` (`torax/_src/mhd/sawtooth/simple_trigger.py`, l. 101-105) part dès que ρ(q=1) > `minimum_radius`
  et s(q=1) > `s_critical` : accélérer 200 fois la remontée du cisaillement fait repartir la condition presque
  immédiatement après chaque crash. Le facteur 200 est donc un réglage de test, et la diffusion physique (1) est le défaut.
- **Chiffre clé refait** : `m_c082`, bascule à 50 s, fenêtre 75-100 s : **1680,0 MW** (écart PROCESS −0,61 %), identique
  au JSON de la PR ; crashs et périodes recomptés depuis les séries brutes : identiques pour les 7 fichiers `m_c`/`gt_xe075`
  non sous-échantillonnés (ex. `m_c077` facteur 200 : 193 crashs, 0,259 s).
- **Biais de fenêtre** : moyenne sur un nombre entier de cycles (crash à crash) au lieu de la fenêtre fixe : +0,05 à
  +0,13 % ; H de cohérence 0,8174 au lieu de 0,8171.
- **Interpolation** : linéaire 0,80-0,82 → H 0,8171 ; moindres carrés sur les 4 points → 0,8187 ; degré 2 → 0,8170.
- **Hypothèse qui pourrait renverser (profil de courant hérité du facteur 200)** : bascule à 20 s → 1681,7 MW (−0,51 %) ;
  à 80 s → 1680,0 MW (−0,60 %), même série décalée de 30 s à 0,67 % près (le plateau au facteur 200 est stationnaire :
  1507,9-1508,0 MW entre 40 et 50 s). L'instant de bascule ne change pas le résultat de plus de 0,1 point.
- **Fenêtre longue sur `m_c080`** (200 s, fenêtre 150-200 s) : 1744,5 MW (−0,75 %, comme −0,84 % pour `m_c077`) ;
  en appliquant cette correction aux deux points qui encadrent le zéro : **H ≈ 0,8135**, R0 10,009 m (+19,9 %), coût
  726,3 (+35,6 %), dans la fourchette de la PR (0,813-0,817 ; +19,6-19,9 % ; +35,0-35,7 %).
- **Dépassement** : aucune unité postérieure à la PR sur `main` (seul commit après : la mise EN COURS de cette relecture) ;
  A-11q (diffusion physique par défaut, refaire A-11i/A-11l) reste A FAIRE et ne contredit pas la PR.
- **Verdict** : chiffres exacts et robustes à l'instant de bascule, à la fenêtre et à la méthode d'interpolation
  (H de cohérence 0,813-0,819). Toujours **provisoire** (règle 3 : chaîne 0D non validée sur ARC, modèle de dents de scie
  « simple », géométrie remise à l'échelle). Recommandation : **fusionner**.
