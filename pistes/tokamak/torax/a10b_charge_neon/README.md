# A-10b · Deux écarts résiduels de TORAX 2.0.0 sur le cas ITER L-mode (A-10)

**Question** (DESK, A-10b) : sur le cas de vérification A-10 (Citrin et al.,
[arXiv 2406.06718v4](https://arxiv.org/abs/2406.06718), fig. 6, tableau II), TORAX 2.0.0 s'écarte de
TORAX 2024 sur deux grandeurs faibles : P_ohm (NRMSD 9,1 %) et n_i au bord (0,4294 contre
0,4459e20 m⁻³ ; RAPTOR 0,4443). Hypothèse : la charge moyenne du néon, calculée en fonction de Te
par TORAX 2.0.0, alors que le tableau II fixe Zimp = 10.

## Fichiers
| Fichier | Rôle |
|---|---|
| `comparer_b.py` | relance A-10 en deux variantes (`base` : inchangée ; `z10` : `Z_override` = 10 sur l'impureté) et ajoute P_ohm recalculé avec la formule de TORAX v0.x → `resultats.json`, `tableau.txt` |
| `profils_pohm.py` | profils de P_ohm et fraction de bootstrap → `profils_pohm.txt` |

Reproduire : `bash scripts/setup.sh torax`, puis
`.venv-torax/bin/python -I pistes/tokamak/torax/a10b_charge_neon/comparer_b.py` (≈ 22 s, 2 calculs)
et `.venv-torax/bin/python -I pistes/tokamak/torax/a10b_charge_neon/profils_pohm.py`.

**Contrôle** : la variante `base` redonne les 12 NRMSD de `../a10_iter_lmode/comparaison.json` à
l'identique (`tableau.txt`, dernière ligne ; P_fus 28,3826 MW, P_ohm 2,5339 MW comme A-10).

## Sources du code comparé
- TORAX 2.0.0 (version figée du dépôt) : `sources/ohmic_heat_source.py`,
  P_ohm = σ ⟨E·B⟩² / ⟨B²⟩ (dissipation du seul courant ohmique) ;
  `physics/charge_states.py` : charge moyenne fonction de Te, sauf `Z_override`.
- TORAX v0.x : la plus ancienne version sur PyPI, **torax 0.3.2** (roue
  `torax-0.3.2-py3-none-any.whl`, déposée le 2025-04-17, sha256 `7d883972…44883f06`,
  non versionnée), `torax/sources/ohmic_heat_source.py` l. 67 :
  `pohm = jtot * psidot / (2 * jnp.pi * geo.Rmaj)` (courant **total**, bootstrap compris,
  grand rayon scalaire). La version qui a produit la figure (2024) n'est pas sur PyPI : on suppose
  la même formule **[provisoire]**. La conductivité (Spitzer + correction de Sauter, ln Λ
  31,3 − ½ ln nₑ + ln Tₑ, fraction piégée de Sauter 2016) est écrite de la même façon dans les deux
  versions (`sources/bootstrap_current_source.py` l. 186-245 en 0.3.2 ;
  `neoclassical/conductivity/sauter.py` et `neoclassical/formulas/formulas.py` en 2.0.0), à un
  détail près : ν*ₑ utilise le grand rayon local en 2.0.0, scalaire en 0.3.2.

## Résultats (NRMSD à t = 10 s, éq. 41 de l'article ; `tableau.txt`)
| Grandeur | base / RAPTOR | base / T2024 | z10 / RAPTOR | z10 / T2024 |
|---|---|---|---|---|
| n_i | 0,258 % | 0,349 % | **0,045 %** | **0,032 %** |
| n_i au bord (1e20 m⁻³) | 0,4294 | | **0,4444** (RAPTOR 0,4443, T2024 0,4459) | |
| P_ohm (définition 2.0.0) | 10,723 % | 9,112 % | 10,489 % | 8,906 % |
| **P_ohm, formule v0.x** | **2,497 %** | **4,070 %** | 2,572 % | 4,227 % |
| Ti | 1,304 % | 0,169 % | 1,397 % | 0,262 % |
| Te | 0,143 % | 0,602 % | 0,167 % | 0,701 % |
| ψ | 0,086 % | 0,346 % | 0,061 % | 0,374 % |
| q | 0,554 % | 0,350 % | 0,548 % | 0,367 % |

Charge moyenne du néon dans `base` (`profils_pohm.txt`) : 10,00 jusqu'à ρ 0,79, 9,94 à 0,89,
9,65 à 0,95, **8,08 au bord**.

Profils de P_ohm (MW/m³, `profils_pohm.txt`) : la définition 2.0.0 est plus basse que TORAX 2024
partout, de 6 à 8 % au cœur (ρ 0,05 : 0,00182 contre 0,00194) et jusqu'à 33 % au bord (ρ 0,97 :
0,00061 contre 0,00091), là où la fraction de bootstrap monte (f_bs 0,06-0,09 au cœur, 0,22 à
ρ 0,97). La formule v0.x recalculée suit RAPTOR à 9 % près (0,4 à 8 %) (ρ 0,05 : 0,00203 contre 0,00198 ;
ρ 0,97 : 0,00078 contre 0,00085).

## Lecture
1. **n_i au bord : hypothèse confirmée.** Avec la charge du néon fixée à 10, l'écart à TORAX 2024
   sur n_i passe de 0,349 % à 0,032 % (au niveau de nₑ, 0,030 %), et n_i au bord de 0,4294 à
   0,4444. La charge du néon < 10 au bord froid (0,2 keV) augmente la dilution à Zeff fixé.
2. **P_ohm : ce n'est pas la charge du néon** (9,112 → 8,906 %). C'est surtout un **changement de
   définition** : TORAX v0.x compte j_total·E (courant de bootstrap compris), TORAX 2.0.0 la seule
   dissipation du courant ohmique σE². Recalculée avec l'ancienne formule sur la sortie de
   TORAX 2.0.0, P_ohm est à 2,497 % de RAPTOR, comme TORAX 2024 (2,4 %, `../a10_iter_lmode/
   comparaison.json`) ; il reste 4,070 % d'écart à TORAX 2024 (plus haut au cœur de 3-4 %, plus bas
   au bord de 10-14 %), non expliqué ici et sans conséquence (P_ohm 2,5 MW pour 50 MW de chauffage).
3. Fixer la charge à 10 éloigne un peu les températures de TORAX 2024 (Ti 0,169 → 0,262 %,
   Te 0,602 → 0,701 %), toujours sous 1 %. La configuration de A-10 n'est pas changée : le
   calcul de la charge de TORAX 2.0.0 est plus physique que la charge fixe du tableau II.

**Conclusion** : les deux écarts nouveaux de A-10 viennent de choix de modélisation de TORAX 2.0.0
(charge du néon dépendant de Te ; P_ohm sans le courant de bootstrap), pas d'une erreur de la chaîne.
Pour les projets qui utilisent la sortie `P_ohmic_e` de TORAX 2.0.0 (SPARC, 400 MWe) : c'est
la dissipation du courant ohmique seul, plus petite que j_total·E d'environ la fraction de bootstrap.
