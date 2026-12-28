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
   *Note de relecture A-11o (2026-12-28)* : ce cœur « aplati en permanence » venait du facteur 200 de
   diffusion du courant de la passerelle (déclenchement à chaque pas, 0,039 s), pas du modèle de TORAX ;
   avec la diffusion physique, Te(0) monte à 8,7-9,0 keV à 1/2 et Q à 2,17-2,22 (−27 à −29 %). Voir
   `../a11n_scie/README.md` et `../a11n_scie/relecture/` (texte ci-dessus conservé).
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

> ## Relecture (contre-expertise de la PR #7, 2026-12-27 04:20, exécution différente)
> Script indépendant : `relecture/relecture.py` → `relecture/relecture.txt` (nouvelle lecture de la
> fig. 6(c), étalonnage refait, et Q TORAX recalculé depuis les `profils_*.json`).
>
> **Source primaire, mot pour mot** (Rodriguez-Fernandez et al. 2020, doi:10.1017/S0022377820001075,
> PDF OSTI 1705066) :
> - p. 2 : « Q represents the ratio between the total fusion power and the external power absorbed in
>   the plasma » ; tableau 1 : « PICRF is the coupled ICRF power » (11 MW) ;
> - p. 3 : « The maximum fusion gain, Q = 11.2, occurs at the intersection of the curves that limit the
>   total fusion power [140 MW] and the L–H power threshold » → dénominateur 12,50 MW > 11 MW ;
> - p. 11 : « 77 % of the alpha power (16.6 MW), 23 % of the ICRF power (2.6 MW) and 1.3 MW of ohmic
>   power are deposited in the electron channel » ;
> - p. 9 : « Only profiles at the top of the last simulated sawtooth crash are plotted » ;
>   p. 14 : variation de Pfus et Q « of about ∼10 % during a sawtooth period ».
>
> **Chiffres refaits** : fig. 6(c) relue (graduations Q 189,15 → 83,76 pt pour 0 → 10) : Q publié
> 9,047 / 5,093 / **3,063** (A-11c : 9,05 / 5,09 / 3,06). Q TORAX = 25,71 / (11,00 + 2,73) = **1,873**,
> écart **−38,9 %** (PR : −38,8 %). Pfus TRANSP EPED déduite de la p. 11 : 16,6 / 0,77 × 5 = 107,79 MW
> (PR : 107,73), Q 8,76 avec 1,3 MW d'ohmique, 9,80 sans, 9,0 publié : l'ohmique est bien compté.
>
> **Hypothèses qui pourraient renverser la conclusion, chiffrées** :
> 1. *Ohmique de TRANSP au point dégradé* : l'écart passe sous 30 % seulement si P_ohm(TRANSP, 1/2) < 0,99 MW.
>    Or il vaut 0,91-1,3 MW au point EPED (implicite fig. 6c / texte p. 11) et un plasma plus froid en
>    demande plus (×3,17 dans TORAX entre EPED et 1/2, soit 2,9-4,1 MW). **Ne renverse pas.**
> 2. *Q publié au sommet du cycle de dents de scie, TORAX en moyenne 4-8 s* : convention réelle (p. 9,
>    p. 14), non relevée par la PR. Moyenne publiée 5 % plus basse : −35,6 % ; 10 % plus basse : **−32,1 %**.
>    **Ne renverse pas, mais réduit la marge** au-dessus du seuil de 30 % (à chiffrer dans A-11n, qui
>    produira une série temporelle de Q).
> 3. *Q sans ohmique* : −23,7 % ; convention écartée par la p. 3 (12,50 MW > 11 MW). Seule hypothèse qui
>    renverserait, et elle est contredite par la source.
> 4. *Critère en rapport Q(1/2)/Q(EPED)* : 0,169 contre 0,339 (−50,2 %) : l'écart grandit.
>
> **Sur l'explication** : l'encadrement 1,87 < 3,06 < 4,11 est confirmé. Mais « écart venu des dents de
> scie » est un peu fort : sans dents de scie, TORAX reste plus sensible au piédestal (rapport 0,271 contre
> 0,338, −20 %) et surestime Q de 68 % au point EPED. Lecture retenue : le modèle de dents de scie est le
> **levier dominant** (Q × 2,2 entre avec et sans à 1/2), pas la seule cause. Indice supplémentaire à
> vérifier dans A-11n : le profil « pic » égale le profil moyen à 0,05 keV près, ce qui laisse penser que
> le déclencheur de TORAX se déclenche presque à chaque pas de temps (cœur aplati en permanence), loin de
> la période publiée de ≈ 1 s.
>
> **Dépassement** : aucune unité plus récente ne touche A-11e (DESK et JOURNAL du 2026-12-27, A-11n
> encore A FAIRE). **Verdict** : résultat confirmé (provisoire, règle 3) ; la note du README de A-11c est
> exacte ; recommandation : fusionner.
