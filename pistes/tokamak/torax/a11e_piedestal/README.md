# A-11e — SPARC : sensibilité de Q au piédestal, TORAX + QLKNN contre TRANSP + TGLF

**Question (DESK, A-11e)** : A-11c trouve que TORAX + QLKNN divise Q par 5,9 entre le piédestal EPED
et T_ped/2, contre 3,0 pour TRANSP + TGLF (fig. 6c de Rodriguez-Fernandez et al. 2020,
doi:10.1017/S0022377820001075). Les profils dégradés de la fig. 6(d) concordent-ils avec ceux de
TORAX ? La définition de Q explique-t-elle l'écart ? Critère du DESK : si l'écart à 1/2 reste > 30 %
avec les mêmes définitions, PR `[À VÉRIFIER PAR ANTOINE]`.

Résultat **provisoire** (règle 3 : chaîne TORAX validée sur ITER L-mode, A-10, pas sur un SPARC H-mode).

## Fichiers
- `extraire_fig6d.py` → `fig6d_courbes.json` : fig. 6(d) (p. 13) lue en vecteurs (même méthode que
  `../a11c_sparc_rf2020/extraire_rf2020.py`), 6 courbes (Te, Ti × EPED, 2/3, 1/2), résidu d'étalonnage
  0,010 keV. PDF : https://www.osti.gov/pages/servlets/purl/1705066 (non versionné).
- `cas_e.py` → `profils_*.json` : refait `scie`, `scie_ttop23`, `scie_ttop12` de A-11c (même
  `construire()`) en gardant les profils ; `--sans_scie` retire le modèle de dents de scie (diagnostic).
  5 calculs TORAX 2.0.0 (18-29 s chacun).
- `comparer.py` → `comparer.txt` : profils, raideur, Q selon deux conventions, diagnostic sans dents de scie.

## Contrôles
- Les 3 calculs avec dents de scie redonnent A-11c : Pfus 131,72 / 54,95 / 25,71 MW (`profils_*.json`
  contre `../a11c_sparc_rf2020/tableau.md`), `scie_ttop23 --sans_scie` = `ttop23` de A-11c (95,06 MW).
- Le cas EPED de la fig. 6(d) recoupe la fig. 3(b) lue en A-11c : Te(0) 22,14 contre 22,29 keV,
  T(0,94) 4,26 / 4,29 keV. Hauts de piédestal publiés à ρ 0,94 : 2,85-2,89 keV (2/3) et 2,14 keV (1/2),
  égaux aux entrées de A-11c (2,86 et 2,14 keV) : **la dégradation du piédestal est bien la même**.

## Définition de Q
- Texte, p. 2 : « Q represents the ratio between the total fusion power and the external power absorbed
  in the plasma ».
- Chiffres : le point POPCON (Q = 11,2) est sur la limite Pfus = 140 MW (p. 3), avec P_ICRF = 11 MW
  (tableau 1, gardée constante, p. 9) : dénominateur 140/11,2 = 12,50 MW > 11 MW, donc l'ohmique est
  compté. Au point TRANSP, Pfus déduite 107,73 MW donne 8,76 avec l'ohmique de 1,3 MW (§ 3.3) et 9,79
  sans, pour 9,0 publié. Convention retenue (choix de l'agent, réversible) : **Q = Pfus / (P_ICRF + P_ohm)**,
  celle de A-11c. Avec Pfus/P_ICRF pour TORAX, l'écart à 1/2 serait −23,6 % (`comparer.txt` § 4).

## Résultats (`comparer.txt`)
| T_ped / EPED | Q publié | Q TORAX (dents de scie simples) | Q TORAX sans dents de scie |
|---|---|---|---|
| 1 | 9,05 | 11,10 (+22,7 %) | 15,16 (+67,5 %) |
| 2/3 | 5,09 | 4,31 (−15,4 %) | 7,75 (+52,2 %) |
| 1/2 | 3,06 | **1,87 (−38,8 %)** | 4,11 (+34,4 %) |

Rapport Q(1/2)/Q(EPED) : publié 0,338 ; TORAX 0,169 avec dents de scie, 0,271 sans.

1. **Écart > 30 % à 1/2 avec la même définition** : le critère de PR du DESK est atteint.
2. **L'écart est au cœur, pas au bord** : entre ρ 0,5 et 0,94, TORAX suit TRANSP à 1,4-1,6 % (2/3) et
   6,0-6,9 % (1/2) de NRMSD ; à ρ 0-0,4 il est très en dessous : Te(0) 7,89 contre 17,55 keV à 1/2.
   Le modèle de dents de scie « simple » de TORAX 2.0.0 aplatit le cœur en permanence (profil au pic
   de Te(0) = profil moyen à 0,05 keV près), alors que l'article utilise Porcelli (§ 3.1.2) et montre
   des profils au sommet de cycle.
3. **Sans dents de scie**, TORAX surestime Q à tous les piédestaux (+34 à +68 %) : la valeur publiée est
   **encadrée** par les deux modèles de dents de scie de TORAX. L'incertitude dominante à piédestal
   dégradé est la modélisation des dents de scie, pas la raideur QLKNN/TGLF au bord.
4. **La sensibilité au piédestal reste plus forte dans TORAX** même sans dents de scie : Q(1/2)/Q(EPED)
   0,271 contre 0,338 (−20 %). Dans TRANSP, le cœur se pique quand le piédestal baisse
   (T(0,5)/T(0,94) Te 2,42 → 3,00) ; dans TORAX, avec dents de scie, il reste constant (2,72 → 2,71).
   L'article écrit pourtant (p. 13) : « core ion temperature gradient scale lengths are virtually
   unchanged » : les profils lus montrent un pic central qui chute moins (×0,76-0,79) que T(0,5)
   (×0,62-0,66).

## Conséquences pour le projet (provisoire)
- Le facteur « Q ÷ 5,9 » de A-11c n'est pas une propriété robuste de QLKNN : il dépend surtout du modèle
  de dents de scie (÷ 3,7 sans dents de scie, contre ÷ 3,0 publié).
- Pour les machines du projet, les conclusions de la passerelle à piédestal dégradé sont à lire avec une
  barre d'incertitude de l'ordre du facteur 2 sur Q, tant que le modèle de dents de scie n'est pas calé
  (unité A-11n).
