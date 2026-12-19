# A-04, relecture (2026-12-19 03:15) — le terme de température d'ARC

Calcul à la main, sans simulation : `terme_confinement.py` (sortie : `terme_confinement.txt`,
`python3 -I terme_confinement.py > terme_confinement.txt`). Données : `../../campagnes/049_arc_calage_h98/resultats.jsonl`
(PROCESS v3.4.2) ; W thermique du point publié : `../a04c_arc_pfus_beta/bilan.txt` ; point publié :
Sorbom et al. 2015, tableau 1 et texte ([arXiv:1409.3540](https://arxiv.org/abs/1409.3540)).

## Question
A-04c a ramené l'écart de Pfus d'ARC (`a_h1_80`, −20,4 %) à −5,1 % de volume et de composition et à −16,1 %
de température (⟨Te⟩ 12,37 keV à H98 1,8 ; 14 keV demande H98 ≈ 2,02). La campagne 047 notait que « le terme
précis qui porte ces 11 % [de H98] n'est pas isolé ». Ce terme est-il chiffrable ?

## Résultats (`terme_confinement.txt`)
1. **IPB98(y,2) à la main redonne le τ98 de PROCESS à 0,11 % près** sur les 19 points de 049, avec la densité
   moyenne ligne (1,1378 × la moyenne volumique pour αn 0,38), M = 2,5 et κ_a = V/(2π²Ra²). Les autres
   combinaisons s'écartent de 0,7 à 9 %. (L'estimation de 047, n volumique et κ 1,84, était donc à −5/+3 %.)
2. **À ⟨Te⟩ 14 keV (interpolé entre `a_h2_00` et `a_h2_05`), PROCESS a P_loss = 101,8 MW** : Pα 100,2 MW
   (dont ≈ 95 % déposé), Pinj 28,3 MW seulement (le courant non inductif est pris en charge par un bootstrap
   plus grand), et 22,0 MW de rayonnement de cœur soustrait (`f_p_plasma_core_rad_reduction` 1,0).
   H98 requis 2,024 (formule à la main : 2,026).
3. **Au point publié, H98 1,8 correspond à P_loss = Pα + Pext sans rayonnement soustrait** : H98 requis
   1,826 (W 137,8 MJ, V 141 m³) ou 1,817 (W 134,9 MJ, V 138,06) à 143,1 MW ; 1,904 à P_heat 125 MW du texte
   (500/5 + 25, sans les 13,6 MW d'ICRF) ; 1,923 en soustrayant le rayonnement comme PROCESS.
   La correction de 047 (« H98 ≈ 1,68 » avec W = 3⟨n⟩⟨T⟩V = 123 MJ) sous-estimait W (profils piqués) et τ98.

## Décomposition (terme par terme, au même ⟨Te⟩ 14 keV, W 134,9 MJ, V 138,06 m³)
H98 PROCESS / H98 publié = 2,019 / 1,8 = 1,122 =
- × 1,009 : résidu de définition (Pα + Pext = 143,1 MW, Ip 7,8 MA : H98 1,817 au lieu de 1,8) ;
- × 1,053 : rayonnement de cœur soustrait de P_loss par PROCESS (143,1 → 121,0 MW), pas dans le H98 publié ;
- × 1,055 : moins de chauffage dans PROCESS (121,0 → 101,8 MW : Pinj 28,3 au lieu de 38,6 MW, Pα déposé à 95 %).
Avec H ∝ P^−0,31 (τ98 ∝ P^−0,69), ces deux termes de puissance valent ensemble P 143 → 102 MW.

L'écart de Pfus de `a_h1_80` est donc expliqué terme par terme : 0,979 (volume) × 0,969 (composition et
profils non publiés) × 0,839 (⟨Te⟩, soit H98 effectif ×1,12 = 1,009 × 1,053 × 1,055). L'écart de Q (−17,1 %)
s'en déduit, Pinj étant à −3,9 % (Q = Pfus/Pinj : 0,796/0,961 = 0,829).

## Réserves
- Décomposition statique (à ⟨T⟩ fixé) : dans PROCESS, Pinj et le rayonnement varient avec ⟨T⟩ (047 :
  `ip_rr_0_6` ne donne que +1,1 % de Pfus), donc les facteurs ne se transposent pas tels quels en Pfus.
- Le terme « Pinj 28 MW » est lié au bootstrap de PROCESS, plus grand que publié (A-04d, ouvert).
- Coefficients d'IPB98(y,2) de mémoire **[à vérifier]** (ITER Physics Basis, Nucl. Fusion 39 (1999) 2175),
  mais contrôlés par l'accord à 0,11 % avec PROCESS.
- Le τE publié (0,64 s) reste incohérent avec W ≈ 135-138 MJ (W/τE ≈ 215 MW).
