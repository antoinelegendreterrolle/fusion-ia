# A-11f — Grand tokamak dans la passerelle, avec dents de scie et rayonnement piloté (TORAX 2.0.0)

**Statut : provisoire** (chaîne 0D non validée sur ARC ; QLKNN validé seulement indirectement,
SPARC à +23 % sur Q en A-11c ; modèle de dents de scie « simple » de TORAX 2.0.0).

## Question
En A-11b, la fraction de xénon fixée par PROCESS (n_Xe/n_e = 6,30e-4) faisait s'effondrer le
point `ref` (campagne 035, 400 MWe) une fois les dents de scie ajoutées, ou le faisait osciller
avec moins de xénon. Une machine pilote l'injection d'impuretés en rétroaction. Que deviennent
Pfus et H98 quand le rayonnement suit le chauffage, à fraction rayonnée égale à celle de PROCESS ?
(Critère du DESK : ΔW/W < 1 % sur les 10 % finaux et Prad à ±10 % de PROCESS.)

## Méthode
- TORAX 2.0.0 n'a pas de rétroaction sur une impureté (seulement sur la densité, source
  `generic_particle` en mode feedback). Le seul modèle qui fait suivre le rayonnement au
  chauffage est `impurity_radiation` = `P_in_scaled_flat_profile` (classe
  `ConstantFractionImpurityRadiationHeatSink`) : P_rad,imp = f × (alpha + auxiliaire + ohmique),
  en densité de puissance uniforme. C'est l'équivalent d'une rétroaction parfaite sur la
  fraction rayonnée.
- `cas_rad.py` reprend `construire()` de A-11b sans changement (variante `scie` ou `sans`), garde
  le xénon dans la composition (dilution, Zeff) et remplace seulement le modèle de rayonnement
  des impuretés. Le bremsstrahlung reste calculé à part ; sans Mavrin, TORAX y inclut les
  impuretés (Zeff complet, `exclude_impurity_bremsstrahlung` n'est mis à vrai qu'avec Mavrin) :
  d'où ~43 MW contre ~15 MW en A-11b.
- **La cible absolue du DESK (231,5 MW ±10 %) est hors d'atteinte** : avec dents de scie, le
  chauffage total n'est que de 167 à 173 MW (`tableau.md`) ; rayonner 231,5 MW en régime
  stationnaire est impossible (c'est l'effondrement de A-11b). La cible retenue est donc la
  **fraction rayonnée** de PROCESS : 231,5 / 402,7 = 0,575 (totale), ou 129,1 / 402,7 = 0,321
  (rayonnement de cœur que PROCESS soustrait de Ploss, `Prad_coeur_soustrait_MW` dans
  `035/resultats.jsonl`). f est ajusté en une itération (estimation brems + cyclo ≈ 28 % du
  chauffage d'après le premier calcul).
- 5 calculs de 100 s simulées, 15 à 27 s chacun (`tableau.py` → `tableau.md`) :
```
.venv-torax/bin/python -I pistes/tokamak/torax/a11f_rayonnement_pilote/cas_rad.py --fraction 0.297 --variante scie
python3 -I pistes/tokamak/torax/a11f_rayonnement_pilote/tableau.py > pistes/tokamak/torax/a11f_rayonnement_pilote/tableau.md
```

## Résultats (provisoire ; tous les chiffres viennent de `tableau.md`)
1. **Avec rayonnement piloté, tous les cas sont stationnaires** (ΔW/W 3,4e-5 à 1,6e-4 sur les
   10 % finaux) : l'effondrement et les cycles de A-11b étaient bien dus à la fraction de xénon
   fixe (rayonnement de Mavrin qui croît quand T baisse).
2. **À fraction rayonnée totale égale à PROCESS** (`scie_cf0.297` : 0,580 contre 0,575) :
   Pfus **462,6 MW** contre 1624,9 (−71,5 %), H98 **0,741** contre H = 1,2 supposé, ⟨Te⟩ 7,82 keV,
   Te0 14,59 keV, q_min 0,953 ; Prad total 98,1 MW (contre 231,5 : le chauffage n'est que 169,3 MW).
3. **À fraction de cœur égale** (`scie_cf0.043` : 0,327 contre 0,321) : Pfus 480,4 MW, H98 0,754.
4. **La fraction rayonnée compte peu** : de f = 0,043 à 0,455 (fraction totale 0,327 → 0,737),
   Pfus 480,4 → 451,7 MW (−6,0 %), H98 0,754 → 0,733. Ce sont les dents de scie qui pèsent :
   au même f = 0,297, sans dents de scie (`sans_cf0.297`), Pfus 1085,7 MW, H98 0,905, Te0
   30,72 keV, q_min 0,384 (÷2,35 avec dents de scie).
5. Comparaison avec A-11b sans xénon du tout (521,6 MW, H98 0,771) : garder le xénon dans la
   composition (dilution, Zeff 2,67) coûte ~8 % de fusion à rayonnement faible.

## Lecture et limites
- La conclusion de A-11b est confirmée et précisée : **H98 ≈ 0,73 – 0,75** pour ce point, quel que
  soit le rayonnement dans la plage utile, contre H = 1,2 supposé par PROCESS ; la fusion est
  2,9 à 3,6 fois plus faible qu'en 0D. La raison principale est la limite de Te0 par les dents
  de scie (~14,6 keV contre 29,4 keV dans le profil PROCESS).
- Profil de rayonnement plat : une partie (volume au-delà de ρ_top = 0,94) tombe dans le
  piédestal imposé et ne refroidit pas le cœur. Un vrai rayonnement de xénon est plus piqué au
  centre ; le cas réel est entre ce calcul et A-11b.
- Critère du DESK reformulé (fraction au lieu de valeur absolue), raison chiffrée ci-dessus.
