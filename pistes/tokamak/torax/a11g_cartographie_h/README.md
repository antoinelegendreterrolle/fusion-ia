# A-11g — La cartographie 0D relue avec la passerelle 1,5D (provisoire)

**Question (DESK, A-11g).** A-11f trouve qu'au point de 400 MWe de PROCESS (`ref`, H = 1,2 supposé,
R0 8,3477 m), TORAX avec dents de scie et rayonnement piloté ne donne que 462,6 MW de fusion
(contre 1624,9) et H98 0,741 ; Te0 14,59 keV contre 29,36 dans le profil PROCESS. Que deviennent
la taille et le coût de la machine si l'on prend le `hfact` correspondant dans la cartographie
A-05i (campagne 037) ? Et le Te0 de PROCESS y devient-il compatible avec les dents de scie ?

**Scripts.**
- `te0_process.py` : reconstruit le profil Te de PROCESS (piédestal de la base `large_tokamak_rr10_IN.DAT`,
  même fonction `profil_process` que la passerelle A-11) depuis ⟨Te⟩ des points `ref` (035) et
  `h_c065` … `h_c110` (037). Pure relecture → `te0_process.json`.
- `cas_h.py` : passerelle A-11 inchangée + dents de scie (modèle simple) + rayonnement
  `P_in_scaled_flat_profile` (mêmes choix que A-11f) sur un point de 037. f_imp = fraction rayonnée
  PROCESS − 0,283 (bremsstrahlung + cyclotron de A-11f rapportés au chauffage). 3 calculs locaux de
  100 s simulées, 13-22 s chacun (vérification de 3 points, pas une exploration) → `h_c0*_scie_*.json`.
- `tableau.py` → `tableau.md` (tous les chiffres ci-dessous en viennent).

**Résultats** (`tableau.md`).
1. *Forme du profil.* Te0/⟨Te⟩ vaut 1,865 dans TORAX avec dents de scie sur `ref` et 1,847-1,875 sur
   les trois points de 037 ; PROCESS : 1,841 (H 0,65), 1,876 (0,70), 2,015 (0,75), 2,130 (1,2).
   **Le Te0 de 29,4 keV de `ref` venait du ⟨Te⟩ élevé (13,79 keV) imposé par H = 1,2, pas d'une forme
   incompatible** : aux `hfact` 0,65-0,70, la forme PROCESS est celle de TORAX à 1 % près, et Te0 PROCESS
   (17,53-18,54 keV) est même sous Te0 TORAX (21,41-22,01 keV).
2. *Fusion.* Écart TORAX / PROCESS : `ref` (H 1,2) −71,5 % ; `h_c075` (H 0,75, R0 10,5876 m) −8,3 % ;
   `h_c070` (H 0,70, R0 10,9098 m) +19,8 % ; `h_c065` (H 0,65, R0 11,4285 m) +36,7 %. Tous stationnaires
   (ΔW/W 10 % finaux ≤ 2,2e-4).
3. *Cohérence.* L'écart s'annule entre H 0,70 et 0,75 (interpolation linéaire : H ≈ 0,735, R0 ≈ 10,68 m,
   coût ≈ 867 m$/kWh 1990, soit **R0 +28 % et coût +62 %** par rapport à `ref` : 8,3477 m et 535,52).
   Interpolation grossière : PROCESS change de branche entre ces deux points (Pinj 75,0 → 199,2 MW,
   coût 859,35 → 870,85 non monotone) ; d'où la campagne 042 (A-11h).
4. *H98 n'est pas le bon critère.* TORAX donne H98 0,619-0,651 sur les points de 037, plus bas que sur
   `ref` (0,741) alors que la fusion y est égale ou supérieure à PROCESS : les deux codes ne calculent
   pas τE avec la même puissance perdue ni le même volume (V TORAX / PROCESS 0,960). « Relire la
   cartographie à H = 0,74 » (formulation de l'unité) est donc remplacé par « trouver le `hfact` où la
   fusion TORAX égale la fusion PROCESS ».

**Limites.** Fraction rayonnée TORAX 0,461-0,466 contre 0,542-0,546 pour PROCESS sur `h_c065` et
`h_c070` (le décalage de 0,283 calibré sur `ref` est trop faible quand le chauffage double) ; d'après
A-11f, passer de 0,33 à 0,74 ne change la fusion que de −6 %, donc ≈ −1 à −2 % ici. Géométrie ITER
hybride remise à l'échelle ; QLKNN ; densité prescrite ; grand tokamak = cas d'exemple PROCESS, pas
une machine publiée. Chaîne 0D non validée sur ARC : **provisoire**.

**Mise à jour (A-11h, 2026-12-16).** Le point 3 (« cohérence vers H ≈ 0,735, R0 +28 %, coût +62 % ») est
remplacé : la campagne 042 montre que `h_c075` est un optimum local moins bon ; sur la bonne branche
(Pinj 75 MW), l'écart nul est extrapolé à H ≈ 0,767, R0 +23,7 %, coût +43,9 %
(`../a11h_coherence/README.md`, `../../campagnes/042_hfact_coherence_torax/analyse.md`).
