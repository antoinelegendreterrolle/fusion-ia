# A-11b — Grand tokamak dans la passerelle, avec dents de scie (TORAX 2.0.0)

**Statut : provisoire** (chaîne 0D non validée sur ARC ; QLKNN validé seulement indirectement,
par SPARC à +23 % sur Q en A-11c ; modèle de dents de scie « simple » de TORAX 2.0.0, l'article
SPARC utilise Porcelli).

## Question
La passerelle A-11 donnait pour le point `ref` du grand tokamak (campagne 035, 400 MWe) une
fusion qui oscille de 800 à 1253 MW (période ~15 s) avec q_min 0,37, faute de modèle de dents
de scie. D'où vient l'oscillation, et que devient la comparaison 0D / 1,5D quand on ajoute les
dents de scie ? (Critère du DESK : ΔW/W < 1 % sur les 10 % finaux, ou oscillation expliquée.)

## Ce qui a été calculé
`cas_scie.py` reprend `construire()` de `../a11_passerelle/passerelle.py` **sans rien changer**
et ajoute seulement le bloc `mhd.sawtooth` (déclenchement et redistribution « simple », valeurs
par défaut de TORAX 2.0.0, même bloc que la variante `scie` de A-11c). Options de diagnostic :
`--facteur_T0`, `--facteur_xe`, `--sans_xe`. 8 calculs de 100 s simulées, 16 à 30 s chacun
(diagnostic d'un seul point, pas une exploration). `tableau.py` → `tableau.md` (tous les chiffres
ci-dessous en viennent ; JSON par cas : `grand_tokamak_<cas>_t100.json`).

```
.venv-torax/bin/python -I pistes/tokamak/torax/a11b_grand_tokamak_scie/cas_scie.py --variante scie --t_final 100
.venv-torax/bin/python -I pistes/tokamak/torax/a11b_grand_tokamak_scie/cas_scie.py --variante scie --facteur_xe 0.75 --suffixe _xe075 --t_final 100
.venv-torax/bin/python -I pistes/tokamak/torax/a11b_grand_tokamak_scie/tableau.py > pistes/tokamak/torax/a11b_grand_tokamak_scie/tableau.md
```

## Résultats (provisoire)
1. **Contrôle** : `sans` retrouve `grand_tokamak_ref.json` de A-11 au bit près (Pfus moyen
   1034,0 MW, 800,4 – 1253,0 ; H98 0,879). Le même calcul parti d'un profil de T initial ×0,8
   (`sans_T08`) retombe sur le même cycle (1034,5 MW, période 15,3 s) : pas de bistabilité.
2. **L'oscillation de A-11 vient du xénon, pas du cœur sous q = 1.** Sans xénon et sans dents
   de scie (`sans_sansxe`), le plasma est stationnaire (ΔW/W 7,6e-10 sur les 10 % finaux,
   Pfus 1235,5 MW, H98 0,965) alors que q_min reste à 0,349. C'est un cycle thermique entre la
   température et le rayonnement du xénon (Prad imp. 219 MW sur ~260 MW de chauffage), à
   fraction n_Xe/n_e fixée.
3. **Les dents de scie divisent la fusion par ~2,4 à composition égale.** Sans xénon :
   1235,5 MW sans dents de scie, 521,6 MW avec (`scie_sansxe`, stationnaire, ΔW/W 1,95e-5 :
   critère du DESK satisfait), H98 0,965 → 0,771, ⟨Te⟩ 12,44 → 8,35 keV, q_min 0,349 → 0,973.
   Rayon de q = 1 : ρ ≈ 0,32 avec dents de scie, ≈ 0,48 sans (`profil_final`).
4. **Avec le xénon de PROCESS, le point `ref` s'effondre.** `scie` : Pfus 1687 → 1003 MW en
   0,19 s (premiers effondrements du cœur), puis une baisse continue : à 1 s Palpha 142,8 MW
   pour Prad imp. 224,2 MW (le rayonnement du xénon croît quand T baisse), 8,5 MW de fusion à
   18,1 s, NaN à 18,6 s. Même chose avec 0,9 × le xénon (NaN à 26,2 s). Avec 0,75 × et 0,5 ×,
   le plasma survit mais oscille : Pfus moyen 663,2 MW (492,8 – 908,4, période 17,7 s) et
   624,5 MW (471,1 – 796,1, période 7,5 s), H98 0,786 – 0,787. Seuil d'effondrement entre 0,75
   et 0,9 × la fraction de xénon de PROCESS (6,30e-4).
5. **Conséquence pour la comparaison 0D / 1,5D** : avec dents de scie, le point `ref` ne tient
   qu'avec moins de xénon, et donne alors 520 à 660 MW de fusion en moyenne contre 1625 MW pour
   PROCESS (−59 % à −68 %) et H98 ≈ 0,77 – 0,79 contre H = 1,2 supposé (A-11 sans dents de scie :
   −36 %, H98 0,88).

## Lecture et limites
- PROCESS fixe la fraction de xénon pour atteindre son bilan de rayonnement ; dans une machine,
  l'injection d'impuretés est pilotée en rétroaction. La fraction fixe de la passerelle rend le
  cycle (point 2) et l'effondrement (point 4) plus brutaux qu'avec une rétroaction. Ce qui ne
  dépend pas de ce choix : à composition égale, les dents de scie coûtent ~58 % de la fusion
  (point 3), parce que PROCESS suppose un cœur à Te0 29,4 keV que le modèle de dents de scie
  limite à ~16 keV.
- Sans dents de scie, q_min 0,35 est non physique ; QLKNN dépend de q : une partie du cœur très
  chaud de A-11 venait de ce q bas.
- Modèle « simple » de TORAX 2.0.0, paramètres par défaut ; géométrie CHEASE d'ITER hybride
  remise à l'échelle ; QLKNN non validé seul sur un cas publié. Rien de cela n'est une
  conclusion sur une machine réelle : c'est l'écart entre les hypothèses 0D du cas d'exemple
  PROCESS et un modèle de transport 1,5D.
- Pas de désaccord avec une publication (le grand tokamak est un cas d'exemple de PROCESS, pas
  une machine publiée) : pas de PR. Le résultat confirme et durcit celui de A-11 (H = 1,2 non
  retrouvé), dans le même sens.

> **Note A-11p (2026-12-28, provisoire, PR à contre-expertiser)** — les cas `scie*` ont été calculés avec le facteur 200 de diffusion du courant de la passerelle : déclenchement presque à chaque pas (`scie_sansxe` : 993 crashs sur 5090 pas, période 0,049 s). Avec la diffusion physique (facteur 1 après 50 s), `scie_sansxe` donne 632,2 MW (+21,2 %, 629,1 MW sur 150-200 s) et `scie_xe075` 771,7 MW (+16,4 %) : les dents de scie coûtent ≈ 49 % de la fusion à composition égale (1235,5 → 632,2 MW), pas ≈ 58 %. Détail : `../a11p_audit_facteur200/README.md`, `tableau.txt`.
