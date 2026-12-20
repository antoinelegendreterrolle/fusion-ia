# Analyse — campagne 050 : borne d'épaisseur du bobinage TF relâchée (A-05a5, Nb3Sn, base rr 1,0, R0 libre)

> **Provisoire** (règle 3 de CLAUDE.md : A-03 n'est pas validée). Toutes les valeurs viennent de
> `resultats.csv` / `resultats.jsonl` de cette campagne ; elles sont recalculées par `verif_050.py`
> (sortie dans `verif_050.txt`). Figure de mérite de la base : R0 minimal.
> Question : le plateau de champ crête TF (005 : B_pk ≈ 12,2 T, ancienne base) tient-il quand on relâche
> les bornes du conducteur puis `dr_tf_wp_with_insulation` min (0,40 → 0,20 m) ? Qu'est-ce qui arrête ensuite ?

## Résultat brut : 25 faisables sur 25 (`ifail` = 1)
Contrôle : `ref` R0 8,347284 m, soit −0,0052 % par rapport à A-05h (8,34772 m) ; même valeur que le test
local (`test_local.md`), dans la tolérance de 0,1 % de S-01.

| config | bornes relâchées | R0 (m) | ΔR0 vs r20 | B0 (T) | B_pk (T) | marge c25 | dr_tf_wp (m) | c_tf_turn (kA) | acier (mm) | coût (m$/kWh) | Δcoût vs r20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ref | plafond 14 T | 8,3473 | +0,04 % | 4,812 | 11,058 | 0,2102 | 0,4824 | 90,0 | 8,00 | 535,45 | +0,11 % |
| r20 | plafond 20 T | 8,3437 | — | 4,814 | 11,037 | 0,4481 | 0,4811 | 90,0 | 8,00 | 534,87 | — |
| e4 | acier ≥ 4 mm | 8,3028 | −0,49 % | 4,830 | 11,077 | 0,4462 | 0,4000 | 90,0 | 5,28 | 534,78 | −0,02 % |
| i200 | courant ≤ 200 kA | 8,2998 | −0,53 % | 4,864 | 11,156 | 0,4422 | 0,4000 | 131,2 | 8,00 | 536,75 | +0,35 % |
| ie_4 | 120 kA + 4 mm | 8,2993 | −0,53 % | 4,855 | 11,136 | 0,4432 | 0,4000 | 120,0 | 7,32 | 535,90 | +0,19 % |
| w30 | wp ≥ 0,30 m seul | 8,3437 | +0,00 % | 4,814 | 11,037 | 0,4481 | 0,4811 | 90,0 | 8,00 | 534,87 | −0,00 % |
| iw30 | 200 kA + wp 0,30 | 8,2846 | −0,71 % | 4,924 | 11,276 | 0,4362 | 0,3359 | 200,0 | 8,00 | 544,94 | +1,88 % |
| iew30 | 120 kA + 4 mm + wp 0,30 | 8,2633 | −0,96 % | 4,870 | 11,161 | 0,4419 | 0,3254 | 120,0 | 4,00 | 536,33 | +0,27 % |
| t35 | 200 kA + 4 mm + wp 0,35 | 8,2752 | −0,82 % | 4,865 | 11,156 | 0,4422 | 0,3500 | 120,7 | 5,20 | 536,19 | +0,25 % |
| t30 | … + wp 0,30 | 8,2551 | −1,06 % | 4,897 | 11,216 | 0,4392 | 0,3000 | 150,1 | 4,00 | 539,31 | +0,83 % |
| t30_dir | idem, départ de r20 | 8,2554 | −1,06 % | 4,897 | 11,219 | 0,4391 | 0,3000 | 150,3 | 4,00 | 539,37 | +0,84 % |
| t25 | … + wp 0,25 | 8,2540 | −1,08 % | 4,918 | 11,256 | 0,4372 | 0,2845 | 176,5 | 4,00 | 542,53 | +1,43 % |
| t20 | … + wp 0,20 | 8,2540 | −1,08 % | 4,918 | 11,256 | 0,4372 | 0,2845 | 176,5 | 4,00 | 542,53 | +1,43 % |
| t30_p14 | t30 avec plafond 14 T | 8,2550 | −1,06 % | 4,897 | 11,215 | 0,1989 | 0,3000 | 150,1 | 4,00 | 539,29 | +0,83 % |
| t20_p14 | t20 avec plafond 14 T | 8,2540 | −1,08 % | 4,918 | 11,256 | 0,1960 | 0,2845 | 176,5 | 4,00 | 542,53 | +1,43 % |

(r14, r15, w35 = r20 ; e6, i120, i150, ie_6, iw35, iew35, t30_p16 : voir `verif_050.txt`.)

## Ce que disent les chiffres
1. **Le plateau de champ tient, plus bas qu'en 005** : sur la base rr 1,0, B_pk vaut 11,037 T à r20 et
   au plus 11,276 T (iw30) quand tout est relâché, soit +1,98 % entre r20 et t20 (B0 +2,17 %, Pfus +3,09 %).
   La valeur de 12,2 T de 005 était sur l'ancienne base ; elle n'est pas comparable directement.
   Contrôle de lecture : 20 × (1 − marge c25 de t20, 0,4372) = 11,2559 T = colonne `B_pk_T`.
2. **Le plafond de champ n'est jamais actif** : marge de la contrainte 25 ≥ 0,196 même avec un plafond de
   14 T (t20_p14 : 0,1960) ; t20_p14 et t20 ont le même R0 à 1,4e-7 % près, t30_p14 et t30_p16 à 3e-10 %.
   Remonter le plafond (pari des aimants à haut champ) ne sert à rien tant que ces autres limites tiennent.
3. **Relâcher `dr_tf_wp_with_insulation` seul ne fait rien** (w30 = r20) : la borne ne mord qu'une fois le
   conducteur relâché (e4, i150/i200, ie_4 finissent tous à 0,4000 m). Une fois tout relâché, le gain
   total est de **−1,08 % de R0** (t20 : 8,2540 m vs 8,3437 m), comme en 010 sur l'ancienne base (−1,3 %).
4. **Ce qui arrête au bout** : à t25/t20, `dr_tf_wp` (0,2845 m) et `c_tf_turn` (176,5 kA) sont à
   l'intérieur de leurs bornes ; seules restent `dx_tf_turn_steel` (min 4 mm), `hfact` max, `q95` min,
   et les 11 mêmes contraintes saturées que dans `ref` (dont, côté TF : courant critique, tension de
   décharge, point chaud, contrainte du boîtier). t25 et t20 sont identiques. Les contraintes TF qui se
   rapprochent sont la contrainte du conduit (c32 : marge 0,1339 → 0,0678) et la marge de température du
   supraconducteur (c36 : 0,2021 → 0,1072). Le verrou est le modèle d'ingénierie de la bobine, pas une borne.
5. **Le coût monte quand R0 baisse** : t20 coûte +1,43 % de plus que r20, iw30 +1,88 % ; le moins cher est
   e4 (−0,02 %). Gagner 1 % de rayon par des spires à fort courant ne paie pas.
6. **Robustesse** : t30_dir (départ direct de r20) retombe sur t30 à +0,0032 % de R0 ; i150 = i200 et
   t25 = t20 (la borne relâchée n'est plus active).

## Réponse (provisoire)
Avec Nb3Sn et la figure « R0 minimal », le champ crête TF plafonne vers 11,0-11,3 T sur la base rr 1,0, loin
de la limite de 14 T. Lever toutes les bornes du conducteur et du bobinage ne rend qu'environ 1 % de R0 et
coûte 1,4 % de plus ; ensuite, ce sont les contraintes de bobine (courant critique, décharge, point chaud,
boîtier) qui arrêtent, aucune borne. A-05a est donc close pour Nb3Sn : le levier « champ » passe par un autre
conducteur (A-05a2, HTS, nouvelle référence) ou par des limites d'ingénierie différentes (contrainte admissible
du boîtier, tension de décharge), pas par les bornes géométriques.

## Limites
- Provisoire (A-03 non validée). Une seule base (grand tokamak rr 1,0, 400 MWe, Pinj 75 MW).
- Les contraintes c31, c33, c34, c35 sont toutes saturées : la campagne ne dit pas laquelle commande ;
  il faudrait relâcher leurs limites une à une (nouvelle unité A-05a6).
- B_pk ici est le champ avec ondulation (`b_tf_inboard_peak_with_ripple`) ; sans ondulation : 10,960 T à t20.
