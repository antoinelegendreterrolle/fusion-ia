# Analyse — campagne 051 : limites d'ingénierie de la bobine TF relâchées une à une (A-05a6, Nb3Sn, base rr 1,0)

> **Provisoire** (règle 3 de CLAUDE.md). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl`
> de cette campagne (et de `../050_tf_borne_wp/resultats.csv` pour `r20`) ; elles sont recalculées par
> `verif_051.py` (sortie `verif_051.txt`). Figure de mérite de la base : R0 minimal.
> Question : au bout de 050 (`t20`), quatre contraintes TF sont saturées — c31 contrainte du boîtier
> (`sig_tf_case_max` 750 MPa), c33 courant critique (`f_j_tf_wp_critical_max` 0,7), c34 tension de
> décharge (`v_tf_coil_dump_quench_max_kv` 10 kV), c35 point chaud (`temp_tf_conductor_quench_max` 150 K).
> Laquelle commande le plateau de champ crête (B_pk ≈ 11,26 T) et R0 ?

## 1. Résultat brut : 27 faisables sur 27
Contrôle : `t20` R0 8,253959 m, identique à `050/t20` (écart −2e-6 %). Départ parallèle `tout_130_dir`
= `tout_130` à +0,0029 % de R0 : les chaînes de continuation ne sont pas restées sur un optimum local.

| série (limite +30 %) | R0 (m) | ΔR0 vs t20 | B_pk (T) | coût (m$/kWh) | Δcoût | contrainte qui prend le relais |
|---|---|---|---|---|---|---|
| `t20` (contrôle) | 8,2540 | — | 11,256 | 542,53 | — | — |
| c31 boîtier (`c31_130`) | 8,2093 | −0,541 % | 11,310 | 532,41 | −1,865 % | c32 contrainte du conduit (marge 0) ; acier libre, 4,79 mm |
| c33 courant critique (`c33_130`) | 8,2529 | −0,012 % | 11,256 | 542,15 | −0,069 % | c36 marge en température TF (0,1072 → 0) |
| c34 tension de décharge (`c34_130`) | 8,2385 | −0,188 % | 11,255 | 540,29 | −0,412 % | aucune : c34 reste saturée |
| c35 point chaud (`c35_130`) | 8,2310 | −0,278 % | 11,271 | 539,01 | −0,648 % | aucune : c35 reste saturée |
| c34 + c35 (`c3435_130`) | 8,2166 | −0,452 % | 11,270 | 537,00 | −1,018 % | c34, c35 restent saturées |
| les quatre (`tout_130`) | 8,1621 | −1,113 % | 11,335 | 525,35 | −3,166 % | c32, c36 ; c34, c35 saturées ; c31 (0,1385) et c33 (0,2040) libres |

## 2. Lecture par limite
1. **Boîtier (c31) : le levier le plus fort, mais court.** À +5 % : R0 −0,313 % ; à +10 % : −0,538 %, coût
   −1,790 %. Dès +10 %, la contrainte du conduit (c32) sature (marge 0,0678 → 0) et l'acier quitte sa borne
   de 4 mm (4,57 mm à `c31_110`, 4,79 mm à `c31_120`) ; à +20 % et +30 % c31 n'est plus active (marges
   0,0796 et 0,1504) et R0 ne bouge plus (8,2093 m aux deux pas).
2. **Courant critique (c33) : faux levier.** La marge de c33 s'ouvre (0,0066 à +5 %, 0,1976 à +30 %) mais
   la marge en température du supraconducteur TF (c36) sature dès +5 % (0,1072 → 0) : gain de R0 −0,012 %,
   le même de +5 à +30 %. Ce qui borne le conducteur est la marge en température, pas la fraction de
   courant critique.
3. **Décharge (c34) et point chaud (c35) : leviers continus et faibles.** Elles restent saturées à chaque
   pas ; à +30 % : −0,188 % (c34), −0,278 % (c35), −0,452 % ensemble. Le courant par spire baisse
   (176,5 → 157,4 kA à `c3435_130`) et l'épaisseur du bobinage aussi (0,2845 → 0,2630 m).
4. **Les quatre ensemble** (+30 %) : R0 −1,113 %, coût −3,166 % ; relais c32 et c36, c34 et c35 toujours
   saturées. Par rapport à `050/r20` (bornes du conducteur non relâchées) : R0 −2,177 %, coût −1,780 %,
   B_pk +2,696 %.

## 3. Le champ crête ne monte presque pas
B_pk vaut au plus **11,338 T** (`tout_130_dir`), contre 11,256 T à `t20` (+0,7 %) ; le champ sur l'axe
passe de 4,918 à 4,922 T (`tout_130`). Plafond 14 T remis (`tout_130_p14`) : marge c25 0,1904, R0 à
−4,6e-4 % de `tout_130` : le plafond de champ n'est toujours pas actif.

Neuf contraintes sont saturées dans les 27 configurations : Pnet minimal, densité, PsepBt/qAR, τα/τE,
durée de combustion, point chaud TF (c35), tension de décharge TF (c34), et **deux contraintes du
solénoïde central** (Tresca, marge en température du CS) ; `hfact` (max) et q95 (min) sont à leur borne
partout (`verrous.md`).

## 4. Conclusion (provisoire)
- Aucune des quatre limites ne commande seule le plateau : le boîtier (c31) est le levier le plus fort mais
  la contrainte du conduit (c32) le relaie dès +10 % ; le courant critique (c33) est un faux levier,
  relayé par la marge en température (c36) ; décharge et point chaud donnent des gains continus de
  ≈ 0,2-0,3 % de R0 pour +30 %.
- Lever de 30 % les quatre limites à la fois ne gagne que 1,1 % de R0 (3,2 % de coût) et laisse le champ
  crête à 11,3 T, loin des 14 T. Sur cette base, à H 1,2 et q95 3,0, **la taille du grand tokamak Nb3Sn
  n'est pas commandée par la bobine TF** mais par le plasma (H, q95, densité, divertor) et le solénoïde
  central. Ce n'est pas une surprise (même tendance que 005, 010 et 050) : pas de PR.
- Conséquence pour le pari HTS : sur cette base, un champ plus fort n'aide que si l'on relâche aussi les
  contraintes plasma (q95, densité) ou du solénoïde ; la question devient celle du couple B0 / q95 / CS,
  pas du seul aimant.

## 5. Suite
A-05a7 (nouvelle, P3) : depuis `tout_130`, relâcher les deux contraintes du solénoïde central (Tresca,
marge en température du CS) puis q95 min, et voir si B_pk monte enfin vers 14 T.
