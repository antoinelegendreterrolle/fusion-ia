# Analyse — campagne 062 : piquage de densité de PROCESS et H de cohérence 0D/1,5D (A-11i) — **provisoire**

Question (`campagne.json`) : quand le piquage de densité αn de PROCESS passe de 1,0 (base) à 0,5 … 1,5 sur la branche
Pinj 75 MW de 043 (`m_c075`, `m_c077`, `m_c080`), comment changent Pfus, R0 et coût, et que devient le H de cohérence
0D/1,5D (A-11h : 0,7690) une fois TORAX et PROCESS au même αn ?

Toutes les valeurs viennent de `resultats.csv` (et de `../043_hfact_branche_basse/resultats.csv` pour le contrôle) via
`tables_analyse.py` → `tables_analyse.txt`. Les fusions TORAX viennent de `../../torax/a11i_piquage/tableau.md` et
`../../torax/a11k_lissage/tableau.md`. Provisoire : aucune machine publiée n'est reproduite dans la tolérance par cette
chaîne (règle 3).

## 1. Contrôle et faisabilité
- 60/60 configurations faisables (`faisable` True). Les 11 mêmes contraintes sont saturées partout (`verrous.md`), dont
  « Net electric power lower limit » (60/60) ; `hfact` et `q95` sont contre leur borne partout.
- Les 30 configurations communes avec 043 ne sont **pas identiques au bit près** comme annoncé dans `campagne.json`, mais à
  1,1e-9 près sur R0, 1,0e-8 sur le coût et 6,8e-9 sur Pfus (écart maximal sur `m_c078` / `m_c080`). Différence numérique
  de l'optimiseur sans effet sur les conclusions (les écarts physiques discutés ci-dessous sont ≥ 1e-4).

## 2. Réponse de PROCESS au piquage (optimum réoptimisé)
Chaîne `c077` (tableau complet des trois chaînes dans `tables_analyse.txt`) :

| αn | R0 (m) | Pfus (MW) | coût | ⟨Te⟩ (keV) | ⟨ne⟩ (1e19 m⁻³) |
|---|---|---|---|---|---|
| 0,5 (`an05_c077`) | 10,3368 | 1707,7 | 772,89 | 10,373 | 6,7388 |
| 1,0 (`m_c077`) | 10,3154 | 1706,5 | 769,17 | 10,406 | 6,6321 |
| 1,5 (`an15_c077`) | 10,2920 | 1705,3 | 765,42 | 10,453 | 6,5597 |

- **Pfus de PROCESS ne bouge presque pas** (×1,00071 à αn 0,5, ×0,99928 à αn 1,5) : la puissance électrique nette
  (400 MWe) est une contrainte saturée, la fusion est donc tenue. Le gain du piquage passe dans la taille de la machine :
  R0 +0,21 % / −0,23 %, coût +0,48 % / −0,49 % (×1,00484 / ×0,99513 à c077 ; mêmes ordres à c075 et c080 : coût
  795,95 / 787,64 contre 791,81 ; 741,95 / 735,48 contre 738,77).
- Le proxy « ⟨T⟩ et machine fixés » de A-11i (×0,954 / ×1,038 sur la fusion) ne décrit donc pas PROCESS réoptimisé : à
  l'optimum, la sensibilité de PROCESS au piquage est environ huit fois plus faible en coût (±0,5 %) qu’en fusion à machine fixée (−4,6 % / +3,8 %).
- Effet du piquage sur le coût de PROCESS (αn 0,5 → 1,5 : −0,97 % à c077) petit devant l'effet de H (H 0,77 → 0,80 :
  769,17 → 738,77, −3,95 %).

## 3. Écart TORAX/PROCESS au même αn et H de cohérence
TORAX tourné sur la géométrie de `m_c077` (αn prescrit, même ⟨n⟩) ; PROCESS = optimum réoptimisé au même αn (interpolé
en αn pour 0,75). H de cohérence = 0,7690 − Δ/(−2,330), où Δ est le décalage du log de l'écart par rapport à αn 1,0 et
−2,330 la pente de l'écart en H de A-11h (`../../torax/a11i_piquage/tableau.md`).

| cas TORAX | Pfus TORAX (MW) | Pfus PROCESS(αn) (MW) | écart | H de cohérence | décalage |
|---|---|---|---|---|---|
| αn 1,0 (A-11h) | 1700,9 | 1706,5 | −0,33 % | 0,7690 | — |
| αn 1,5 | 1833,8 | 1705,3 | **+7,53 %** | **0,8016** | **+0,0326** |
| αn 0,5 brut (marche de densité au piédestal) | 826,0 | 1707,7 | −51,63 % | 0,459 | −0,310 (hors plage, non fiable) |
| αn 0,75 brut | 848,3 | 1707,2 | −50,31 % | 0,470 | −0,299 (idem) |
| αn 0,75 lissé depuis ρ_a 0,75 (A-11k) | 1669,4 | 1707,2 | −2,21 % | 0,7608 | −0,0082 |
| αn 0,5 lissé depuis ρ_a 0,75 (A-11k) | 1634,6 | 1707,7 | −4,28 % | 0,7516 | −0,0174 |

- **Réponse à la question de A-11i : oui, le H de cohérence bouge de plus de 0,02** à αn 1,5 (+0,033). Côté αn < 1, une
  fois retiré l'artefact de bord de la passerelle (A-11j, A-11k), il baisse de 0,008 (αn 0,75) et 0,017 (αn 0,5). Plage :
  **H de cohérence 0,752-0,802 pour αn 0,5-1,5** (contre 0,769 à αn 1,0).
- Comme Pfus de PROCESS est tenue par la contrainte de puissance nette, le H « TORAX seul » de A-11i (0,801) était la bonne
  estimation ; la correction par le proxy PROCESS (≈ 0,785) ne l'était pas.
- Les cas bruts à αn < 1 (écart ≈ −50 %) relèvent du décrochage de bord de la passerelle (TEM à ρ 0,92, A-11k), pas de
  PROCESS : ils ne définissent pas un H de cohérence.

### Machine au point de cohérence (interpolation en H entre les chaînes c075, c077, c080)
| αn | H de cohérence | R0 (m) | coût |
|---|---|---|---|
| 0,5 lissé | 0,7516 | 10,481 | 794,1 |
| 0,75 lissé | 0,7608 | 10,398 | 781,5 |
| 1,0 | 0,7690 | 10,323 | 770,3 (A-11h : 770,6 par une autre interpolation) |
| 1,5 | 0,8016 | 10,067 (extrapolé de 0,0016 au-delà de 0,80) | 733,9 |

Le piquage supposé pèse donc sur le coût de la machine cohérente surtout **à travers TORAX** (−4,7 % de αn 1,0 à 1,5,
+3,1 % à αn 0,5), et non à travers PROCESS (±0,5 % à H fixé).

## 4. Limites
- TORAX n'a pas été relancé sur les géométries réoptimisées `an05_c077` / `an15_c077`. Ordre de grandeur de l'erreur, avec
  la sensibilité de l'écart à R0 le long de la branche (+0,314 par m, `tables_analyse.txt`) : ΔH ≈ +0,003 à αn 0,5 et
  −0,003 à αn 1,5 (soit ≈ 0,798 au lieu de 0,802). Ne change pas la réponse (> 0,02 à αn 1,5).
- Pente de A-11h (−2,33) supposée la même à tous les αn ; extrapolation linéaire.
- Le lissage de A-11k n'a été calculé que depuis ρ_a 0,75 ; αn 1,0 lissé non calculé (le profil αn 1,0 sert de référence
  brute). A-11l doit reprendre ces points sur les géométries réoptimisées.
- Mode évaluation PROCESS : contraintes d'aimant et PsepBt/qAR saturées partout, comme dans 043.

## 5. Conclusion (provisoire)
Le H de cohérence 0D/1,5D de la machine de 400 MWe dépend du piquage de densité supposé : 0,752 (αn 0,5, densité lissée)
à 0,802 (αn 1,5), soit R0 10,07-10,48 m et un coût de 734 à 794 mUSD/kWh (1990) contre 770 à αn 1,0. PROCESS seul y est
presque insensible (Pfus tenue par la puissance nette, coût ±0,5 %) ; la sensibilité vient du transport TORAX + QLKNN.
Le piquage de densité est donc une hypothèse de premier ordre pour le point de cohérence (≈ ±0,03 en H), du même ordre que
l'écart H 0,75-0,80 étudié par A-11h.

## 6. Correction par A-11l (2026-12-24, même jour, provisoire) — la conclusion du § 5 est révisée
Les § 3 à 5 utilisent TORAX sur la géométrie **et la densité** de `m_c077`. A-11l a refait TORAX sur les optima
réoptimisés (`../../torax/a11l_coherence_lissee/tableau.md`, 3 calculs) :

| cas | Pfus TORAX (MW) | écart à PROCESS(αn) | H de cohérence |
|---|---|---|---|
| αn 1,5, optimum `an15_c077` | 1757,5 (contre 1833,8 sur m_c077) | +3,06 % | **0,7834 (+0,014)** |
| αn 0,5 lissé ρ_a 0,75, optimum `an05_c077` | 1681,2 (contre 1634,6 sur m_c077) | −1,55 % | **0,7637 (−0,005)** |
| αn 0,5 lissé ρ_a 0,80, optimum `an05_c077` | 993,7 (état bas) | −41,81 % | non défini |

- L'estimation d'erreur du § 4 (ΔH ≈ ∓0,003) était **sous-estimée d'un facteur ≈ 5-6** : elle ne tenait compte que de R0,
  alors que PROCESS réoptimisé change aussi ⟨ne⟩ (6,7388 / 6,5597 contre 6,6321e19 m⁻³ à αn 0,5 / 1,5, soit +1,6 % / −1,1 %),
  que la passerelle transmet à TORAX et dont la fusion dépend au carré.
- **Conclusion révisée** : sur les machines cohérentes, le H de cohérence vaut 0,764-0,783 pour αn 0,5-1,5 (0,769 à
  αn 1,0) : il bouge de **moins de 0,02** (+0,014 au plus). La plage 0,752-0,802 du § 5 et la réponse « oui » à la
  question de A-11i sont remplacées par celles-ci. Le constat « PROCESS presque insensible au piquage (coût ±0,5 %) » tient.
- Machine cohérente révisée (`../../torax/a11l_coherence_lissee/tableau.md`) : R0 10,386 / 10,323 / 10,197 m et coût
  780,2 / 770,3 / 752,1 à αn 0,5 / 1,0 / 1,5 (au lieu de 794,1 / 770,3 / 733,9 au § 3), soit +1,3 % / −2,4 %.
