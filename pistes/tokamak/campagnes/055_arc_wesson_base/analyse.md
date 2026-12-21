# Analyse — campagne 055 (A-04f, ARC : base basculée sur le profil de courant de Wesson)

> **Provisoire** (règle 3 de CLAUDE.md ; aimant ARTIFICIEL et composition non publiée, voir A-04).
> Toutes les valeurs viennent de `resultats.csv` (et de `../052_arc_bootstrap_cale/resultats.csv`,
> `../049_arc_calage_h98/resultats.csv` pour les comparaisons). Écarts, interpolations linéaires en H98 et
> fenêtres sont recalculés par `verif_055.py` (sortie `verif_055.txt`). Cible : Sorbom et al. 2015,
> arXiv:1409.3540, tableau 1 (Pfus 525 MW, Pext 38,6 MW → Q 13,6, fBS 0,63, βN 2,59, ⟨T⟩ 14 keV, H98 1,8,
> V 141 m³).

**Réponse : oui. Avec la base Wesson (`references/arc_wes_IN.DAT`, `i_alphaj` 1), Pfus 525 MW s'obtient avec
Q, Pinj et fBS à ±5 % de la publication pour les trois lectures à hélium 5 % ; les seuls écarts au-delà de 5 %
sont H98 (+6,5 à +11,9 %) et le βN de PROCESS (+14,1 à +24,0 %, α rapides compris : voir § 6). Les quatre lectures ont maintenant une fenêtre où Pfus et
Q tiennent ensemble à ±15 % (en 049, avec alphaj 1,0, la lecture κ = κ95 n'en avait pas).**

## 1. Contrôles
21/21 faisables. `q95_5_6`, `a_h1_80`, `a_h1_90`, `a_h2_00` et `a_h2_10` sont identiques à
`052/wes_h1_80`, `wes_h1_80`, `wes_h1_90`, `wes_h2_00`, `wes_h2_10` sur les 40 colonnes communes (écart
numérique maximal 0, `verif_055.txt` § 1) : la nouvelle base équivaut bien à `arc_IN.DAT` + `i_alphaj = 1`.
Contraintes signalées violées : les mêmes familles qu'en 049 et 052 (bobine TF ARTIFICIELLE 21/21,
PsepBt/qAR 20/21, τα/τE 17/21, `wall load` 3/21 aux plus fortes puissances, Pnet 1/21 pour `pub_q7_2`),
`verif_055.txt` § 6. Le mode évaluation ne les impose pas : pas de nouveau problème de base.

## 2. Au point Pfus = 525 MW (interpolation linéaire en H98, `verif_055.txt` § 3)

| Lecture | H98 | Q | Pinj (MW) | fBS | βN | ⟨Te⟩ (keV) | V (m³) | alphaj |
|---|---|---|---|---|---|---|---|---|
| a : κ 1,84 séparatrice, δ 0,4 | 2,013 (+11,9 %) | 12,93 (−5,0 %) | 40,64 (+5,3 %) | 0,6108 (−3,0 %) | 3,212 (+24,0 %) | 14,56 (+4,0 %) | 138,1 (−2,1 %) | 3,606 |
| k : κ95 = 1,84 | 1,918 (+6,5 %) | 14,01 (+3,0 %) | 37,59 (−2,6 %) | 0,6413 (+1,8 %) | 2,954 (+14,1 %) | 13,55 (−3,2 %) | 152,1 (+7,8 %) | 4,465 |
| t : δ 0,6 | 1,986 (+10,3 %) | 13,11 (−3,6 %) | 40,11 (+3,9 %) | 0,6175 (−2,0 %) | 3,151 (+21,6 %) | 14,36 (+2,6 %) | 140,6 (−0,3 %) | 3,968 |
| he3 : lecture a, He 3 % | 1,873 (+4,0 %) | 11,94 (−12,2 %) | 44,09 (+14,2 %) | 0,5777 (−8,3 %) | 3,055 (+18,0 %) | 13,63 (−2,7 %) | 138,1 (−2,1 %) | 3,606 |

Points calculés qui encadrent (`resultats.csv`) : `a_h2_00` Pfus 520,28 MW, Q 12,664 ; `a_h2_05` 537,88 MW,
Q 13,643 (+0,3 %) ; `k_h1_90` 517,81 MW (−1,4 %), Q 13,535 (−0,5 %), Pinj 38,26 MW, fBS 0,6349 ;
`t_h2_00` 530,20 MW (+1,0 %), Q 13,380 (−1,6 %) ; `he3_h1_90` 536,80 MW, Q 12,449 (−8,5 %).

- La lecture a (retenue depuis 049) redonne la ligne `wes` de 052 (H98 2,014, Q 12,94) : rien de neuf pour
  elle, c'est le contrôle.
- Le δ 0,6 (lecture t) redonne Pfus, Q, Pinj, fBS et V à ±4 % avec H98 1,99 : δ non publié reste une
  incertitude du second ordre (V −0,3 % contre −2,1 % pour δ 0,4).
- Avec He 3 %, le chauffage nécessaire monte (fBS plus faible au point 525 MW, Pinj +14,2 %) : Q −12,2 %.
  À l'inverse de 049, l'hélium réduit n'aide plus Q.

## 3. Fenêtre où Pfus et Q sont à ±15 % (`verif_055.txt` § 4)
- a : H98 1,939-2,141 ; k : 1,812-1,979 ; t : 1,906-2,100 (fin de la plage calculée) ; he3 : 1,853-2,000
  (fin de la plage calculée).
- Le H98 publié 1,8 reste hors de toutes les fenêtres (`a_h1_80` Pfus −15,2 %, Q −31,6 % ; `k_h1_80`
  −9,5 % / −17,0 % ; `he3_h1_80` −6,0 % / −22,3 %), mais la lecture k en est à 0,012 près.

## 4. Effet de Wesson à H98 égal, par lecture (055 contre 049, `verif_055.txt` § 5)
Pfus +5,7 à +9,1 %, Q nettement plus bas, Pinj +10,8 à +15,6 MW (`a_h1_80` 37,08 → 47,86 ; `k_h2_10` 15,22 → 30,78) (par ex. `k_h1_90` : Pfus 475,66 → 517,81 MW,
Q 19,771 → 13,535, Pinj 24,06 → 38,26 MW). Le profil de courant plus piqué de Wesson réduit le bootstrap,
donc augmente le courant à entraîner et le chauffage : même mécanisme qu'en 052 § 4. L'alphaj de Wesson
dépend de la géométrie (3,606 en a et he3, 3,968 en t, 4,465 en k), et c'est la lecture k qui gagne le plus.

## 5. Lecture « κ 1,84 = κ95 » : l'argument de 049 tombe en partie
En 049, cette lecture était écartée pour deux raisons : volume +7,8 % et fBS déduit trop fort (0,727,
Q +12 % pour Pfus −17 %). Avec Wesson, le second argument disparaît : au point 525 MW, Q +3,0 %, Pinj −2,6 %,
fBS +1,8 %, et c'est la lecture qui demande le H98 le plus proche du publié (1,918) et le βN le plus faible
(+14,1 %). Reste l'argument du volume (152,05 m³ contre 141 publié, +7,8 %), qui à lui seul la rend moins
compatible avec le tableau 1 que la lecture a (−2,1 %). On garde la lecture a comme base, en notant que
l'écart de βN (+14 à +24 %) et de H98 (+6,5 à +12 %) dépend en partie de la lecture de κ (βN +14,1 % en k contre +24,0 % en a).

## 6. Conclusion (provisoire)
- La base `references/arc_wes_IN.DAT` est désormais la base ARC à utiliser (choix de modèle, pas calage :
  alphaj calculé par PROCESS). Elle reproduit Pfus 525 MW, Q 13,6 (−5,0 %), Pext (+5,3 %) et fBS (−3,0 %),
  au prix d'un H98 calé à 2,01 et d'un βN de PROCESS +24 %.
- Réponse à la question d'A-04f : **oui**, H98 et βN sont les seuls écarts restants au-delà de 5 % (⟨Te⟩
  +4,0 %, V −2,1 % en lecture a). Les deux sont déjà expliqués par des unités validées :
  - βN : dans le `betaN` de PROCESS, 14,0-17,1 % de la pression est non thermique (α rapides), le βN publié
    est thermique (A-04c, `calculs/a04c_arc_pfus_beta/README.md` ; 16,2 % à `049/a_h2_10`, 524 MW,
    `bilan.txt`). Estimation (fraction d'A-04c appliquée à 3,212, non recalculée sur 055) : βN thermique
    ≈ 3,212 × (0,829 à 0,860) = 2,66-2,76, soit +2,8 à +6,6 % sur 2,59 (A-04c : 525 MW à V 141 m³ demandent
    βN thermique 2,640).
  - H98 : le H98 publié se rapporte à P_loss = Pα + Pext sans rayonnement soustrait ; facteurs ×1,053
    (rayonnement de cœur soustrait) et ×1,055 (moins de chauffage) dans `calculs/a04_relecture/README.md`.
    Avec Wesson, Pinj au point 525 MW monte à 40,64 MW (publié 38,6) : le second facteur ne joue plus dans
    le même sens, ce qui n'a pas été recalculé ici.
- Pas un résultat surprenant (écarts déjà chiffrés par A-04b, A-04c et la relecture d'A-04) : pas de PR.
- Reste ouvert : recalculer la décomposition du H98 (relecture d'A-04) sur la base Wesson, pour vérifier que
  le résidu reste ≈ 1 (A-04g, P3).
