# A-11n — Dents de scie de SPARC dans TORAX 2.0.0 (provisoire)

Question (DESK, A-11n) : un réglage du modèle de dents de scie « simple » de TORAX 2.0.0 qui
redonne la période publiée (≈ 1 s) ramène-t-il Q(1/2)/Q(EPED) vers la valeur publiée (0,339) ?
Le profil « pic » de A-11e était-il égal au profil moyen parce que le déclencheur part à chaque pas ?

Configuration : celle de A-11c / A-11e (`../a11c_sparc_rf2020/cas_rf2020.py`, variantes `scie` et
`scie_ttop12`), 5 calculs TORAX 2.0.0 (`cas_n.py`, sorties `serie_*.json`, tableau `tableau.py` →
`tableau.txt`). Valeurs publiées reprises de A-11e (Rodriguez-Fernandez et al. 2020,
doi:10.1017/S0022377820001075 ; Q 9,047 / 3,063 relus sur la fig. 6c dans
`../a11e_piedestal/relecture/relecture.txt`) ; période ≈ 1 s et rayon d'inversion r/a ≈ 0,5 cités
par le DESK (§ 3.5 p. 14), non relus dans cette exécution **[à vérifier]**.

## Ce qui a été trouvé

1. **Le drapeau `sawtooth_crash` des sorties de TORAX 2.0.0 reste à 0.** Un crash se voit à un pas de
   temps égal à `crash_step_duration` (1e-5 s) : `cas_n.py` les compte ainsi.
2. **Dans la passerelle, le déclencheur part à chaque pas de transport** (`n1_controle`, contrôle =
   A-11c au MW près : Pfus 131,72 MW, Q 11,105) : 103 crashs sur 207 pas de la fenêtre 4-8 s, période
   0,039 s = un pas. Cause : la passerelle divise le terme transitoire de l'équation du courant par
   200 (`current_diffusion_time_reduction_factor` = 200, `../a11_passerelle/README.md`) pour atteindre
   l'équilibre du courant en quelques secondes ; entre deux crashs, 38 ms de calcul valent ≈ 7,7 s de
   diffusion du courant, assez pour que q(0) redescende de 1,03 à 0,82. Le cœur « aplati en
   permanence » de A-11e est donc un **effet de ce facteur de la passerelle**, pas du modèle de TORAX.
3. **Avec la diffusion du courant physique** (facteur 200 jusqu'à 4 s, puis 1 ; fenêtre 8-14 s) :

| calcul | T_ped | s_critical | période [s] | Q moyen (min-max) | écart au publié | Te(0) [keV] |
|---|---|---|---|---|---|---|
| `n1_controle` (facteur 200) | EPED | 0,1 | 0,039 | 11,105 (11,10-11,12) | +22,7 % | 16,41-16,45 |
| `n2_eped_f1` | EPED | 0,1 | 1,805 | 12,331 (11,68-12,79) | +36,3 % | 18,02-19,62 |
| `n4_eped_f1_s005` | EPED | 0,05 | **0,993** | 12,140 (11,89-12,38) | +34,2 % | 17,75-18,53 |
| `n3_ttop12_f1` | 1/2 | 0,1 | 0,544 | 2,168 (2,14-2,23) | **−29,2 %** | 8,69-8,90 |
| `n5_ttop12_f1_s005` | 1/2 | 0,05 | 0,258 | 2,222 (2,21-2,26) | **−27,5 %** | 8,87-8,97 |

   (`tableau.txt`.) Avec s_critical 0,05, la période au point EPED (0,993 s) est celle de l'article ;
   la variation de Q sur un cycle (±2 %) reste inférieure aux ≈ 10 % publiés.
4. **Le rapport Q(1/2)/Q(EPED) ne bouge presque pas** : 0,169 (facteur 200, A-11e) → 0,176
   (s_critical 0,1) → 0,183 (0,05), contre 0,339 publié et 0,271 sans dents de scie (A-11e). Régler
   la fréquence des crashs ne referme donc pas l'écart de sensibilité au piédestal.
5. **À T_ped/2 le cœur reste froid quelle que soit la fréquence** : Te(0) ne dépasse pas 8,97 keV
   même au sommet du cycle (publié 17,55 keV, A-11e ; 12,80 keV sans dents de scie dans A-11e). Le
   rayon d'inversion (ρ 0,19-0,22) et le rayon de q = 1 (ρ ≤ 0,29) restent loin du r/a ≈ 0,5 cité ;
   ils sont fixés par le profil de courant, donc par la géométrie (q95 4,0-4,1 contre 3,4 publié,
   A-11c) : lien avec A-11d.
6. **Conséquence pour la PR #7 (A-11e)** : à T_ped/2, l'écart à définition égale passe de −38,9 % à
   **−27,5 à −29,2 %** avec la diffusion du courant physique (au sommet du cycle : −27,2 % et
   −26,2 %, soit 2,231/3,063 − 1 et 2,259/3,063 − 1), sous le seuil de 30 % qui avait motivé la PR ;
   mais le point EPED s'écarte davantage (+34 à +36 %). La phrase « le modèle de dents de scie aplatit
   le cœur en permanence » de la note de la PR décrit en fait le facteur 200 de la passerelle.

> **Note A-11d (2026-12-29, PR `[À VÉRIFIER PAR ANTOINE]`, provisoire)** : avec l'équilibre publié de SPARC
> (FreeGS, dépôt CFS SPARCPublic) au lieu de la forme d'ITER remise à l'échelle, et la diffusion du courant
> physique de A-11n : Q **8,88** au point EPED (−1,8 % ; 8,74-9,89 selon la surface de bord et s_critical),
> q95 3,25-3,41, f_bootstrap 0,155-0,170 ; mais Q **1,29** à T_ped/2 (**−57,9 %** ; −55 à −60 %) : rapport
> Q(1/2)/Q(EPED) 0,145 contre 0,339 publié. Détails : `../a11d_geometrie_sparc/README.md`, `tableau.txt`.

## Limites
- Après la bascule à 4 s, le courant hors de q = 1 continue d'évoluer lentement (temps résistif de
  SPARC ≫ 10 s) : la fenêtre 8-14 s n'est pas un état stationnaire du courant. q(0) moyen 0,95-0,98.
- Un seul paramètre de déclencheur varié (`s_critical`) ; `flattening_factor` (1,01),
  `mixing_radius_multiplier` (1,1) et `minimum_radius` (0,05) laissés aux défauts de TORAX 2.0.0.
- Toujours pas Porcelli (seul modèle « simple » dans TORAX 2.0.0, `mhd/sawtooth/config.py`).
- Conclusions **provisoires** (règle 3) ; la géométrie n'est pas celle de SPARC (A-11d).

> **Relecture A-11o (2026-12-28 01:20, exécution différente de A-11n, provisoire)** — scripts
> `pistes/tokamak/torax/a11n_scie/relecture/recompte.py` → `recompte.txt` et `rejeu.py` → `rejeu.txt`.
> - **Source primaire relue** (Rodriguez-Fernandez et al. 2020, PDF OSTI 1705066, p. 14) : « the sawtooth
>   crashes, which occur with an inversion radius covering a significant portion of the plasma core
>   (r/a ∼0.5) with a period of τsaw ≈1 s. […] indicating a variation of about ∼10 % during a sawtooth
>   period. » Période et rayon cités par A-11n : exacts (la mention [à vérifier] est levée). P. 6-7 :
>   « In TRANSP, poloidal magnetic field diffusion is self-consistently solved along with the
>   Grad–Shafranov equations » : la comparaison juste est bien celle à diffusion physique (facteur 1).
> - **Chiffres refaits indépendamment** depuis les séries brutes (crashs = pas < 1e-4 s, Q refait depuis
>   Pfus et Pohm, moyenne par trapèzes) : 103 crashs / 207 pas pour `n1_controle`, périodes 0,039 /
>   1,805 / 0,544 / 0,993 / 0,258 s, Q 11,104 / 12,328 / 2,167 / 12,137 / 2,221 : tout concorde avec
>   `tableau.txt` à 0,003 près. 0,0386 s × 200 = 7,7 s de diffusion du courant entre deux crashs.
> - **Rejeu TORAX** de `n5_ttop12_f1_s005` : Q 2,2216, identique au bit près.
> - **Hypothèse qui pourrait renverser** : la fenêtre 8-14 s n'est pas stationnaire pour le courant
>   (limite du README). Une pente linéaire de Q sur 8-14 s extrapolée de 10 s donnait −29,3 % (s_critical
>   0,05) et −31,1 % (0,1), de part et d'autre du seuil de 30 %. Test direct, même réglage, fenêtre
>   **24-30 s** : Q(1/2) **2,212 (−27,8 %)**, Q(EPED) 12,137 (+34,2 %), période 0,259 / 0,994 s, rapport
>   **0,182** : l'extrapolation linéaire était pessimiste, le résultat est stable à 0,5 % près.
> - **Marge** : à s_critical 0,1 l'écart est −29,2 %, à 0,8 point du seuil ; la géométrie (q95 4,0-4,1
>   contre 3,4, A-11d) n'est pas chiffrée et pèse sans doute davantage. Le franchissement du seuil de
>   30 % à T_ped/2 n'est donc pas un résultat robuste dans un sens ou dans l'autre ; ce qui l'est, c'est
>   le rapport Q(1/2)/Q(EPED) 0,18 contre 0,34 (−46 %) et l'excès de +34 % au point EPED.
> - **Note de la PR #7** : l'amendement de `a11c_sparc_rf2020/README.md` est exact. La phrase « aplatit
>   le cœur en permanence » restait non corrigée au point 2 de `a11e_piedestal/README.md` sur la
>   branche : note de relecture ajoutée. Dépassement : aucune unité plus récente que A-11n.
>   **Verdict : amendement confirmé (provisoire) ; recommandation : fusionner la note amendée.**
