# A-11s — Choix du début du raccord de lissage de la densité (ρ_a) par marge au seuil TEM (provisoire)

**Question (DESK, A-11s).** Le défaut de la passerelle `LISSAGE_RHO_A` 0,75 n'est qu'à 0,0125 en ρ_a du décrochage
« état bas » à αn 0,5 (A-11r). Quel ρ_a choisir, par un critère écrit avant les calculs TORAX ? Y a-t-il hystérésis ?
Que devient le H de cohérence à αn 0,5-0,9 ?

## 1. Indicateur sans TORAX (`proxy_ane.py` → `proxy_ane.txt`)
- **Erratum A-11r** : le gradient de densité qui commande le décrochage (Ane = R/L_ne, `qlknn_final.entrees.Ane[-3]`)
  est au point QLKNN **x ≈ 0,912** (dernier point avant le piédestal ; la grille a 26 points, le dernier en x 0,962), et
  non en x ≈ 0,886 comme l'écrivaient `../a11r_seuil_decrochage/tableau.txt` et son README. Les valeurs (9,16 / 9,36 /
  9,44…) sont justes ; seule l'étiquette de position était décalée d'un point. Conclusions de A-11r inchangées.
- Le profil de densité est prescrit : Ane ne dépend que de la forme (αn, ρ_a) et du point PROCESS. Indicateur :
  −(R0/a) d ln n/dρ en ρ 0,9175 (ρ ajusté), relié à Ane par Ane = 1,0064 × indicateur + 7,0114 ; **résidu max 0,004**
  sur les 19 calculs de A-11r.
- Résultats (`proxy_ane.txt`) : Ane ne dépend pas de H (0,80 / 0,82 / 0,85 identiques à 0,001 près) ; il a un plancher :
  à αn 0,5, 8,971 (ρ_a 0,50) → 9,157 (0,70) → 9,364 (0,75) → 10,504 (sans lissage) ; αn 1,0 (non lissé) : 8,874.
  La déformation du profil par le lissage reste faible (écart max à la forme PROCESS 4,04 % à ρ_a 0,75, 4,54 % à 0,575 ;
  n(0)/⟨n⟩ 1,1281 → 1,1452 contre 1,1148 sans lissage).

## 2. Critère (écrit avant les calculs TORAX, commit séparé)
Critère du DESK : Ane au dernier point cœur ≤ seuil − 0,2 sur H 0,77-0,85. Seuil le plus bas mesuré (A-11r, H 0,85) :
entre 9,195 (haut) et 9,241 (bas) → on prend la borne basse **9,195**, d'où **Ane ≤ 8,995 pour αn 0,5 à 0,9**.
On retient le **plus grand ρ_a** de la grille (pas 0,025) qui le satisfait, pour déformer le moins possible la forme
PROCESS. αn 0,5 est contraignant : ρ_a 0,60 → 9,001 (non), **ρ_a 0,575 → 8,986 (oui**, marge 0,009 > résidu 0,004).
**Choix : ρ_a = 0,575** (réversible : constante `LISSAGE_RHO_A` de `../a11_passerelle/passerelle.py`).
Contrôles prévus : Ane relevé par QLKNN dans les calculs ≤ 8,995 ; tous les points αn 0,5-0,9 à H 0,80-0,85 à l'état haut.

## 3. Calculs TORAX (`cas_s.py` → `s_*.json`, `tableau.py` → `tableau.txt` : tous les chiffres ci-dessous en viennent)
`cas_s.py` = `../a11r_seuil_decrochage/cas_r.py` + option `--depart` (T_e, T_i initiaux pris dans le profil final d'un
autre calcul). 18 calculs TORAX 2.0.0 de 100 s simulées (28-43 s chacun) sur des optima PROCESS existants (062 : H 0,80 ;
087 : H 0,82 et 0,85), liste dans `liste_calculs.txt` : diagnostic de points déjà calculés, pas une exploration.
- **Contrôle** : `an05_c085` à ρ_a 0,75 : 1051,7868841100847 MW, identique au bit près à A-11r.
- **ρ_a 0,575, αn 0,5-0,9, H 0,80 / 0,82 / 0,85 : 15/15 à l'état haut.** Écarts TORAX/PROCESS +3,86 à +4,98 % (H 0,80),
  −0,36 à +0,71 % (0,82), −6,16 à −5,93 % (0,85) ; H98 0,705-0,732 ; amplitude de W 3,74-3,96 %. À αn 0,5, H 0,85 :
  **−6,09 %** contre −37,49 % à ρ_a 0,75 (et −6,34 % pour αn 1,0 non lissé, A-11q).
- **Critère vérifié** : Ane relevé par QLKNN 8,898-8,992 ≤ 8,995 (l'indicateur donnait 8,986 à αn 0,5 : écart 0,006,
  un peu au-dessus du résidu d'étalonnage 0,004 ; marge réelle 0,003).

## 4. Hystérésis
- **ρ_a 0,75, `an05_c082` (H 0,82) : bistable.** Départ PROCESS → état haut (−7,05 %, H98 0,702) ; départ depuis le
  profil final de l'état bas de ρ_a 0,7625 → **état bas** (−30,65 %, H98 0,649, Ati 1,20), stationnaire (amplitude de W
  0,55 %). Le seuil de A-11r, mesuré depuis le départ PROCESS, est donc le bord haut d'une zone bistable : le défaut 0,75
  y est déjà.
- **ρ_a 0,575, `an05_c085` (H 0,85, le cas le plus contraint)** : départ depuis l'état bas de ρ_a 0,75 → revient à l'état
  haut (−6,08 % contre −6,09 % depuis PROCESS ; Ati 6,52 contre 6,54). Pas de bistabilité au point testé.

## 5. H de cohérence par αn (ρ_a 0,575 pour αn < 1 ; αn 1,0 et 1,5 non lissés, A-11q)
| αn | 0,5 | 0,6 | 0,7 | 0,8 | 0,9 | 1,0 | 1,5 |
|---|---|---|---|---|---|---|---|
| H de cohérence | 0,8231 | 0,8220 | 0,8208 | 0,8195 | 0,8183 | 0,8171 | 0,8384 |
| R0 (m) | 9,964 | 9,968 | 9,972 | 9,976 | 9,981 | 9,985 | 9,834 |
| coût (mUSD/kWh 1990) | 720,8 | 721,2 | 721,6 | 722,1 | 722,6 | 723,2 | 703,0 |
Tous interpolés entre H 0,82 et 0,85 (αn < 1), aucun extrapolé. À ρ_a 0,75, αn 0,5 donnait 0,8020 (A-11q/A-11r).
Étendue autour de αn 1,0 : **+0,000 / +0,021** (contre −0,015 / +0,021 avec ρ_a 0,75) : dans ±0,03.

**Limite importante.** Avec ρ_a 0,575, le raccord d'Hermite (qui finit avec la pente de la forme αn 1) couvre ρ 0,575-0,94 :
le piquage effectif n(0)/⟨n⟩ des profils « αn < 1 » se rapproche de αn 1,0 (`proxy_ane.txt` : αn 0,5 1,1148 forme PROCESS
→ 1,1452 lissé, contre 1,1735 à αn 1,0 ; l'écart αn 0,5-1,0 passe de 0,059 à 0,028). La faible variation du H de cohérence
sous αn 1 (0,006) est donc en partie due à la passerelle : elle dit que **le chiffre de tête ne dépend pas du lissage**,
pas que la machine est insensible au piquage. Le côté αn > 1 (non lissé) reste la vraie sensibilité mesurée (+0,021).

## Conclusion (provisoire)
ρ_a 0,575 retenu par le critère écrit avant les calculs ; il supprime l'état bas et l'hystérésis sur les points testés, et
ramène αn 0,5-0,9 sur le H de cohérence de αn 1,0 à 0,006 près. Le défaut 0,75 était dans une zone bistable. Choix de
construction réversible (`LISSAGE_RHO_A_A11S` dans `../a11_passerelle/passerelle.py`) ; le défaut global `LISSAGE_RHO_A`
reste 0,75 tant que ses autres usages (SPARC αn 0,53, ITER, ARC) ne sont pas audités (A-11t). Chiffre de tête inchangé
(H de cohérence 0,817 à αn 1,0). **Provisoire** (règle 3 ; mêmes approximations que A-11h-r).
