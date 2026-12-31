# A-10 · Reproduction du cas de vérification TORAX / RAPTOR (ITER L-mode)

**Référence** : J. Citrin et al., *TORAX: A Fast and Differentiable Tokamak Transport Simulator
in JAX*, [arXiv 2406.06718v4](https://arxiv.org/abs/2406.06718), section V, **figure 6**
(comparaison TORAX / RAPTOR) et **tableau II** (configuration TORAX publiée).

Ce n'est pas l'exemple `iterhybrid_rampup.py` (montée en courant, Q ≈ 0,14) : le cas comparé à
RAPTOR dans l'article est un **ITER L-mode** à Ip 11,5 MA constant, 50 MW de chauffage partagé
ions/électrons, transport à coefficients constants (χi 2, χe 1, D 1 m²/s, V −0,15 m/s),
équilibre CHEASE « ITER hybrid », 10 s, dt 0,05 s.

## Fichiers
| Fichier | Rôle |
|---|---|
| `config_iter_lmode.py` | tableau II traduit vers l'API de TORAX 2.0.0 (correspondances en tête du fichier) |
| `extraire_fig6.py` | lit les courbes **vectorielles** de la figure 6 dans le PDF (pymupdf) → `fig6_courbes.json` |
| `comparer.py` | lance TORAX 2.0.0 (≈ 12 s ici) et calcule les écarts → `comparaison.json`, `torax200_courbes.json` |
| `tracer.py` | trace `comparaison.png` |

Reproduire (depuis la racine) : `bash scripts/setup.sh torax`, puis
`.venv-torax/bin/python -I pistes/tokamak/torax/a10_iter_lmode/comparer.py`.
`extraire_fig6.py` et `tracer.py` demandent pymupdf et matplotlib (venv jetable, hors des
versions figées ; le PDF n'est pas versionné).

## Contrôle de la numérisation
Les courbes rouges (RAPTOR) et bleues (TORAX 2024) sont relues dans le PDF à partir des sommets
des tracés ; chaque axe est étalonné sur ses étiquettes de graduation (résidu ≤ 3e-5 en unités
du graphe). En recalculant sur ces courbes l'écart TORAX 2024 / RAPTOR (NRMSD, éq. 41), on
retrouve les valeurs imprimées dans les titres de la figure : Ti 1,103 % (publié 1,1 %),
Te 0,713 % (0,71 %), ne 0,026 % (0,03 %), ψ 0,414 % (0,41 %), q 0,702 % (0,70 %)
(`comparaison.json`, clé `nrmsd_TORAX2024_vs_RAPTOR_pct`).

## Résultat (t = 10 s ; NRMSD, éq. 41 de l'article ; source : `comparaison.json`)
| Grandeur | TORAX 2.0.0 vs RAPTOR | TORAX 2.0.0 vs TORAX 2024 | TORAX 2024 vs RAPTOR (figure) |
|---|---|---|---|
| Ti | 1,304 % | 0,169 % | 1,103 % |
| Te | 0,143 % | 0,602 % | 0,713 % |
| ne | 0,043 % | 0,030 % | 0,026 % |
| ni | 0,258 % | 0,349 % | 0,026 % |
| ψ | 0,086 % | 0,346 % | 0,414 % |
| q | 0,554 % | 0,350 % | 0,702 % |
| Te moyenne (trace 0-10 s) | 1,459 % | 0,394 % | 1,915 % |
| Ti moyenne (trace 0-10 s) | 1,181 % | 0,104 % | 1,289 % |
| ne moyenne de ligne (trace) | 0,820 % | 0,096 % | 0,729 % |
| P_fus vers les ions | 21,5 % | 0,91 % | 22,2 % |
| P_fus vers les électrons | 13,8 % | 0,28 % | 13,3 % |
| P_ohm | 10,7 % | 9,1 % | 2,4 % |

Lecture :
- **Profils (T, n, ψ, q) et traces temporelles : accord ≤ 1,5 % avec RAPTOR**, du niveau de
  celui de l'article (« ~1 % » à l'état stationnaire, ≤ 2,5 % en transitoire). TORAX 2.0.0 est
  encore plus proche de TORAX 2024 (≤ 0,6 %).
- **Puissance de fusion par espèce** : 14 à 22 % d'écart à RAPTOR, mais 0,3-0,9 % à TORAX 2024.
  L'article attribue cet écart au partage ions / électrons de la puissance α, différent entre
  les deux codes ; il n'a pas changé dans TORAX 2.0.0.
- **Deux petits écarts nouveaux par rapport à TORAX 2024**, sur des grandeurs faibles :
  P_ohm (9,1 % ; au bord 0,0004 contre 0,0007 MW/m³) et ni au bord (0,4294 contre 0,4459 ;
  RAPTOR 0,4443). Hypothèse non vérifiée : TORAX 2.0.0 calcule une charge moyenne du néon
  qui dépend de Te (< 10 au bord froid), alors que le tableau II fixait Zimp = 10 ; la dilution
  et la résistivité au bord changent. Suivi : unité A-10b.
  **Vérifié (A-10b, 2026-12-31, `../a10b_charge_neon/`)** : n_i expliqué par la charge du néon
  (8,08 au bord ; charge fixée à 10 : écart 0,032 %) ; P_ohm par un changement de définition
  (TORAX v0.x : j_total·E ; 2.0.0 : σE², courant ohmique seul) : 2,5 % de RAPTOR avec l'ancienne formule.
- Grandeurs globales TORAX 2.0.0 à t = 10 s (`comparaison.json`, `scalaires_t10`) :
  P_fus 28,4 MW, Q 0,54, P_ohm 2,53 MW, I_bootstrap 1,01 MA, q95 4,30, τE 1,50 s,
  W_th 87,3 MJ, ⟨ne⟩_ligne 0,652e20 m⁻³. L'article n'en publie pas : non comparées.

**Conclusion** : la chaîne TORAX 2.0.0 de ce dépôt reproduit le cas de vérification publié
(fig. 6) ; elle peut servir de couche 1,5D pour A-11.
Le cas dynamique de la fig. 7 (300 s, rampes de courant et chauffage modulé) est reproduit
par A-10c (`../a10c_rampe_dynamique/`) : ⟨Te⟩ 2,0 %, ⟨Ti⟩ 2,3 % de RAPTOR (critère < 5 %). Limite : cas à coefficients de transport
**constants** ; la physique du transport (QLKNN) n'est pas validée par ce cas.
