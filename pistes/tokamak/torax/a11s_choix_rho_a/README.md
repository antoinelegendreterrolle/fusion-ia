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
