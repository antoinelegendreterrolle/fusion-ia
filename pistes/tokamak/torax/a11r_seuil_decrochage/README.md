# A-11r — Seuil du décrochage dans l'« état bas » à αn 0,5 (provisoire)

**Question (DESK, A-11r).** Avec la passerelle par défaut (lissage de la densité depuis ρ_a 0,75, diffusion du courant
physique, A-11q), TORAX suit PROCESS à αn 0,5 et H 0,82 (−7,05 %) mais décroche à H 0,85 (−37,49 %, campagne 087). Où est
le seuil en H et en ρ_a, existe-t-il à αn 0,6-0,8, et ce décrochage est-il physique ou un artefact de passerelle ?

**Scripts.**
- `cas_r.py` : copie de `../a11q_diffusion_defaut/cas_q.py` + option `--rho_a` + capture des entrées/sorties de QLKNN au
  dernier appel (technique de `../a11m_lissage_defaut/cas_m.py`, code de TORAX non modifié). Sorties `r_<nom>_an<αn>_ra<ρ_a>.json`.
- `tableau.py` → `tableau.txt` : **tous les chiffres ci-dessous en viennent.**
- Campagne PROCESS `../../campagnes/088_decrochage_an05_h083_084/` (41 configurations : chaîne de 087 jusqu'à `an05_c082`,
  puis H 0,825 / 0,83 / 0,835 / 0,84 / 0,845 à αn 0,5) : revenue le 2026-12-29, analysée (`analyse.md`) ; ses 5 optima
  passés dans `cas_r.py` à ρ_a 0,75 (5 calculs de plus, 19 au total).

14 calculs TORAX 2.0.0 locaux de 100 s simulées (22-46 s chacun) sur des optima PROCESS existants (062, 087) : diagnostic
de points déjà calculés, pas une exploration.

> **Erratum (A-11s, 2026-12-29)** : les positions x des « 3 derniers points » QLKNN étaient décalées d'un point. Le
> gradient qui commande le décrochage (Ane 9,16-9,80) est en **x ≈ 0,912** (dernier point avant le piédestal) et les deux
> points de piédestal en x ≈ 0,937 et 0,962 ; lire « 0,912 » partout où ce document écrit « x ≈ 0,886 ». Les valeurs et les
> conclusions ne changent pas (`../a11s_choix_rho_a/README.md` § 1 ; `tableau.py` corrigé, `tableau.txt` régénéré).

## Contrôles
- `an05_c085` à ρ_a 0,75 : 1051,7868841100847 MW, **identique au bit près** à `../a11q_diffusion_defaut/q_an05_c085_an0.50.json` ;
  `an05_c082` à ρ_a 0,75 : identique au bit près à `q_an05_c082_an0.50.json` (la capture QLKNN ne change rien).

## Résultats (provisoire)
1. **Seuil en ρ_a, bien net** (état bas = écart < −20 % ; aucun cas intermédiaire entre −13 % et −32 %) :
   - H 0,82 : ρ_a 0,70 −1,33 % ; 0,75 −7,05 % (haut) ; 0,7625 −32,19 % ; 0,775 −33,81 % ; 0,80 −38,41 % (bas) → **seuil
     entre ρ_a 0,75 et 0,7625**.
   - H 0,85 : ρ_a 0,70 −11,01 % ; 0,7125 −12,98 % (haut) ; 0,725 −35,44 % ; 0,75 −37,49 % (bas) → **seuil entre 0,7125 et 0,725**.
   Le défaut de la passerelle (0,75) est donc à moins de 0,0125 en ρ_a du seuil au point cohérent (H 0,82).
2. **Variable qui commande : le gradient de densité prescrit au dernier point « cœur » de QLKNN** (Ane = R/L_ne en x ≈ 0,886 ;
   les deux points suivants, 0,912 et 0,937, sont dans le piédestal et identiques d'un cas à l'autre). Tous les cas se
   rangent sur un seuil unique par valeur de H :
   - H 0,82 : haut jusqu'à Ane 9,36 (`an05_c082` ρ_a 0,75), bas dès 9,44 (ρ_a 0,7625) ;
   - H 0,85 : haut jusqu'à 9,19 (`an05_c085` ρ_a 0,7125), bas dès 9,24 (`an05_c085` ρ_a 0,725 et `an06_c085` ρ_a 0,75).
   Le même Ane 9,24 est haut à H 0,82 (`an06_c082` −3,26 %) et bas à H 0,85 (`an06_c085` −36,07 %) : le seuil baisse
   quand on dimensionne la machine à H plus élevé (machine plus petite). C'est pourquoi le décrochage apparaît, à αn fixé, en
   montant en H.
3. **En piquage** (ρ_a 0,75, H 0,85) : αn 0,5 −37,49 %, 0,6 −36,07 % (bas) ; 0,7 −10,99 %, 0,8 −8,10 % (haut ; αn 1,0 :
   −6,34 %, A-11q). Le décrochage existe à αn 0,6, pas à 0,7-0,8 (Ane 9,13 et 9,04 sous le seuil).
4. **Mécanisme, même signature que A-11k** : à l'état bas, en x ≈ 0,886, Ati tombe à 0,68-1,07 (contre 4,78-7,55 à l'état
   haut) et le flux ITG ionique en x ≈ 0,80 s'annule (0,00 contre 6,52-7,32) ; ⟨Te⟩ 8,8-9,1 keV contre 10,4-11,1, H98
   0,638-0,661 contre 0,702-0,728 ; dents de scie plus rapides (période 5,1-5,3 s contre 5,8-6,4) ; tous stationnaires
   (amplitude de W sur 75-100 s ≤ 3,7 %). Le TEM piloté par le gradient de densité au bord de la fenêtre QLKNN aplatit Ti
   (lecture de A-11k, retrouvée ici sur 14 cas).
5. **Effet sur le H de cohérence à αn 0,5** : avec ρ_a 0,70 (plus loin du seuil), écarts +3,40 / −1,33 / −11,01 % à H
   0,80 / 0,82 / 0,85 → **H de cohérence 0,8143**, contre 0,8020 avec ρ_a 0,75. Même « haut », l'état à ρ_a 0,75 est déjà
   dégradé (−7,05 % contre −1,33 % à H 0,82). L'étendue en αn autour de 0,817 passe de −0,015/+0,021 à −0,003/+0,021.

6. **Seuil en H à ρ_a 0,75 (campagne 088, `tableau.txt`, section « Balayage en H »)** : H 0,825 −9,58 % (haut),
   0,830 −33,14 % (bas), puis −34,27 / −35,37 / −36,43 % à 0,835 / 0,84 / 0,845 → **seuil entre H 0,825 et 0,830**, à
   0,023-0,028 au-dessus du H de cohérence (0,8020). Ane = 9,36 dans les 5 cas (forme prescrite) : le seuil en Ane passe
   par 9,36 entre H 0,825 et 0,83, entre les encadrements de H 0,82 (9,36-9,44) et 0,85 (9,19-9,24). Stationnaires
   (amplitude de W 0,86-2,36 %).

## Conclusion (provisoire)
Le décrochage est un **seuil net** dans le gradient de densité que la passerelle prescrit au dernier point de QLKNN
(Ane ≈ 9,2-9,4, un peu plus bas quand H monte), avec la signature TEM de A-11k. Ce gradient est fixé par un choix de
construction (largeur du raccord de lissage, ρ_a), pas calculé par TORAX (densité prescrite) : **artefact de passerelle**,
comme A-11j/A-11k, et non une propriété physique démontrée des plasmas peu piqués. Le défaut ρ_a 0,75 est trop proche du
seuil (marge 0,0125 en ρ_a, 0,08 en Ane au point cohérent) et fait varier le H de cohérence de αn 0,5 de 0,012 selon ce
choix. Pas de PR : rien ne change pour le chiffre de tête (0,817 à αn 1,0, sans lissage) et l'étendue reste dans ±0,03 ;
suite proposée : A-11s (choisir ρ_a par marge au seuil, refaire αn 0,5-0,9).

**Seuil chiffré** : en ρ_a (0,75-0,7625 à H 0,82 ; 0,7125-0,725 à H 0,85) et en H (0,825-0,830 à ρ_a 0,75) ; le point
cohérent de αn 0,5 calculé à ρ_a 0,75 reste dans l'état haut. Le choix de ρ_a et le test d'hystérésis relèvent de A-11s.

**Limites.** Un seul αn de calage (0,5) pour le seuil en ρ_a ; pas de test d'hystérésis (le même point peut-il être haut ou
bas selon l'état initial ?) ; mêmes approximations que A-11h-q (géométrie ITER hybride remise à l'échelle, 25 mailles,
densité prescrite, QLKNN jusqu'à ρ_top 0,94). **Provisoire** (règle 3).
