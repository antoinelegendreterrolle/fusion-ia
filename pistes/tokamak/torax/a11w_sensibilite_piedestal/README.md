# A-11w — SPARC : sensibilité de Q au piédestal avec la géométrie publiée

**Question (DESK, A-11w)** : avec la géométrie publiée de SPARC (A-11d, PR #9), la courbe
Q(T_ped/T_ped,EPED) de TORAX + QLKNN s'écarte-t-elle de celle de TRANSP + TGLF (fig. 6(c) de
Rodriguez-Fernandez et al. 2020, doi:10.1017/S0022377820001075) progressivement ou au-delà d'un seuil ?
Quels réglages de la chaîne déplacent le plus le rapport Q(1/2)/Q(EPED) ?

Résultat **provisoire** (règle 3 : chaîne TORAX validée sur ITER L-mode, A-10, pas sur un SPARC H-mode).
Tous les chiffres ci-dessous viennent de `tableau.txt`.

## Fichiers
- `cas_w.py` : enveloppe de `../a11d_geometrie_sparc/cas_d.py` (sans modifier aucun script existant) qui
  multiplie les hauts de piédestal T_e_top et T_i_top par `--frac`, et ajoute trois diagnostics
  (`--sans_scie`, `--dens_bord`, `--dO`). **Tant que la PR #9 n'est pas fusionnée**, `cas_d.py` et
  l'équilibre `geo/` n'existent que sur la branche `claude/a11d-geometrie-sparc` : les extraire avec
  `git checkout origin/claude/a11d-geometrie-sparc -- pistes/tokamak/torax/a11d_geometrie_sparc`.
- `lancer.sh` : les 12 calculs (réglages de `d1`/`d2` de A-11d : t_final 14 s, bascule 4 s,
  s_critical 0,05, lsf 0,99, fenêtre 8-14 s). Durée : ~20 s par calcul sur 4 cœurs.
- `serie_w*.json` : sorties (format de `cas_n.py`, plus les blocs `geometrie` et `a11w`).
- `tableau.py` → `tableau.txt` et `q_ped.svg` (figure). Lit aussi les `serie_d*.json` de A-11d.

## Contrôle
`w0_controle_f050` (`--frac 0.5`) redonne Q 1.28994081441337, **identique au bit près** à
`d2_sparc_ttop12` (`tableau.txt`, 1re ligne) : l'enveloppe ne change rien d'autre que le piédestal.

## Résultats

![Q en fonction du piédestal](q_ped.svg)

**1. L'écart grandit progressivement, sans seuil** (`tableau.txt`, partie 1). La fig. 6(c) ne donne que
trois points (EPED, 2/3, 1/2) ; ailleurs, la courbe publiée est interpolée en log-log (marquée « interp. »).

| T_ped/EPED | Q TORAX | Q publié | écart |
|---|---|---|---|
| 1 | 8,885 | 9,047 | −1,8 % |
| 0,9 | 6,977 | 7,792 interp. | −10,5 % |
| 5/6 | 5,706 | 6,987 interp. | −18,3 % |
| 2/3 | 3,064 | 5,093 | **−39,8 %** |
| 0,6 | 2,255 | 4,228 interp. | −46,7 % |
| 1/2 | 1,290 | 3,063 | −57,9 % |

La pente locale dln Q/dln T_ped de TORAX croît régulièrement de 2,29 (entre 1 et 0,9) à 3,06 (entre 0,6
et 1/2), contre 1,42 puis 1,77 pour les points publiés : TORAX est 1,6 à 2,0 fois plus raide sur toute la
plage (2,29/1,42 à 2,79/1,42), sans décrochage brutal. Le seul point publié intermédiaire (2/3) est déjà à −39,8 %, au-delà du seuil
de 30 % du DESK. Coïncidence notable : Q TORAX à 2/3 (3,064) vaut le Q publié à 1/2 (3,063).

**2. Sensibilité locale à 2/3** (référence Q 3,0635, `tableau.txt`, partie 2) :

| réglage | Q | variation |
|---|---|---|
| s_critical 0,05 → 0,1 | 2,9943 | −2,3 % |
| lsf 0,99 → 0,998 | 3,5572 | +16,1 % |
| sans dents de scie | 5,2288 | **+70,7 %** |
| densité de bord ×0,9 (rampe de ρ 0,5 à 0,94) | 2,9000 | −5,3 % |
| Zeff +0,2 (n_O/n_e + 0,00357) | 2,9283 | −4,4 % |

Choix de construction (réversibles) : la densité est prescrite dans la passerelle (`evolve_density` False),
donc « densité du piédestal −10 % » est appliqué comme une rampe de ×1 (ρ ≤ 0,5) à ×0,9 (ρ ≥ 0,94), plus
n_e_top et la condition au bord ×0,9 ; Zeff +0,2 est obtenu en ajoutant de l'oxygène (ΔZeff = n_O/n_e ×
(8² − 8) = 56 × 0,00357 = 0,2, la quasi-neutralité diluant le D-T).

**3. Quel réglage déplace le rapport Q(1/2)/Q(EPED) ?** (`tableau.txt`, partie 3 ; publié 0,339)

| réglage | Q(EPED) | Q(1/2) | rapport |
|---|---|---|---|
| référence | 8,885 | 1,290 | 0,145 |
| lsf 0,995 | 9,496 | 1,370 | 0,144 |
| lsf 0,998 (Q(1/2) de la relecture A-11v) | 9,895 | 1,478 | 0,149 |
| s_critical 0,1 | 8,741 | 1,240 | 0,142 |
| **sans dents de scie** | 11,915 | 2,553 | **0,214** |

- lsf et s_critical déplacent Q mais pas le rapport (0,142-0,149) : ∂ln Q/∂ln lsf vaut 13,2 au point EPED et
  11,9 à 1/2 (18,6 à 2/3 pour lsf 0,998), ∂ln Q/∂ln s_critical −0,02 à −0,06 (`tableau.txt`, partie 3).
- **Le modèle de dents de scie est, parmi les paramètres testés, celui qui déplace le plus le rapport**
  (0,145 → 0,214, soit un tiers du chemin vers 0,339 : 0,069 sur 0,194). Son effet grandit quand le piédestal baisse :
  Q sans / Q avec = 1,341 (EPED), 1,707 (2/3), 1,979 (1/2) (`tableau.txt`, dernière ligne).
- Ce n'est **pas** une correction : l'article utilise aussi un modèle de dents de scie (A-11e,
  `../a11e_piedestal/README.md`), et sans lui q_min tombe sous 1 (A-11e : 0,56). C'est un diagnostic : dans
  TORAX, le modèle « simple » pénalise davantage les plasmas à piédestal dégradé, et cela explique au plus un
  tiers de l'excès de sensibilité du rapport. Même sans dents de scie, le rapport (0,214) reste à −37 % du publié.

## Conclusion (provisoire)
L'excès de sensibilité de TORAX + QLKNN au piédestal sur SPARC est progressif (pente 2,3 → 3,1 contre
1,4 → 1,8 publiée), pas un seuil. La géométrie (lsf), le déclenchement des dents de scie (s_critical), la
densité de bord et Zeff ne le changent pas (rapport 0,142-0,149, ou variations de Q de −5,3 % à +16,1 %
à 2/3). Le seul levier testé qui le réduit nettement est le retrait des dents de scie (rapport 0,214),
dont l'effet croît quand le piédestal baisse. Pour A-11u : chercher la cause à la fois dans la
redistribution des dents de scie (rayon de mélange quand le cœur est froid) et dans le transport du cœur
(seuil de QLKNN), le second restant nécessaire pour expliquer les deux autres tiers de l'écart.
