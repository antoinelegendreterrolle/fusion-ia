# A-11t — Audit du défaut `LISSAGE_RHO_A` de la passerelle (0,75 → 0,575)

Date : 2026-12-30. Statut : VALIDE (audit reproductible, sans calcul TORAX nouveau ; provisoire comme toute la couche 1,5D).

## Question (DESK)
Le défaut global `LISSAGE_RHO_A` (0,75) de `../a11_passerelle/passerelle.py` peut-il passer à 0,575 (valeur choisie
par A-11s pour la machine de 400 MWe) sans changer les résultats publiés (A-11c, A-12*) ? Le DESK supposait que les
bases SPARC (αn 0,53), ITER (0,03-0,1) et ARC (0,38) passent par le lissage si un script les appelle avec la densité
PROCESS.

## Méthode
`audit.py` (sans TORAX : `construire()` ne dépend que de numpy) construit la configuration TORAX **finale** de
chaque famille de scripts avec le défaut remplacé par 0,75, 0,575 et `None` (forme brute), et compare les
configurations sérialisées (JSON trié) au bit près. À configuration identique, TORAX donne le même résultat au bit
près (contrôles répétés de A-11m à A-11u). Sorties : `audit_avant.txt` (code avant le changement),
`audit.txt` (après). Usage : `python -I audit.py > audit.txt`.

## Résultat
1. **Le lissage n'est atteint qu'avec un piédestal PROCESS** (`i_plasma_pedestal = 1`, branche `if pedestal:` de
   `construire()`) **et** αn < 1. Les bases `sparc*`, `iter*`, `arc*` ont toutes `i_plasma_pedestal = 0`
   (`references/*.DAT`, ligne `i_plasma_pedestal = 0`) : la prémisse du DESK ne tient pas, le lissage ne les touche
   jamais. ITER et ARC ne passent d'ailleurs pas la passerelle en ligne de commande (impuretés PROCESS 3 et 9 non
   traduites : `ValueError`, `audit.txt`).
2. Familles et effet du défaut (`audit.txt`, section « Synthèse ») :

| famille | scripts | config. 0,75 = 0,575 |
|---|---|---|
| SPARC, `cas_rf2020.construire` (base, scie, scie_ttop12) | a11c, a11e, a11n, a11p/sparc_p, a12, a12b, a12d, a12e, a12f ; a11d, a11w, a11u (branche de la PR #9) | identique (densité publiée prescrite après coup, et pas de piédestal PROCESS) |
| machine de 400 MWe, αn 1,0 | a11b, a11f, a11g, a11h, a11p/cas_p | identique (αn = 1 : pas de lissage) |
| machine de 400 MWe, αn prescrit < 1 | a11m/cas_m, a11q/cas_q (défaut), a11r/cas_r, a11s/cas_s (défaut de `--rho_a`) | **change** : `n_e` (et `n_e_top` à αn 0,5) ; n(0)/⟨n⟩ 1,1305 → 1,1477 à αn 0,5, 1,1549 → 1,1654 à 0,7, 1,1802 → 1,1837 à 0,9 ; écart local max 2,67 / 1,54 / 0,49 % |
| ligne de commande SPARC, ITER, ARC | `passerelle.py --base …` | identique (pas de piédestal) |
| forme brute explicite | a11i, a11j, a11k, a11l (`lissage_rho_a=None`) | non concernés |

3. **Chiffres avant/après pour la seule famille touchée** (déjà calculés par A-11s, `../a11s_choix_rho_a/tableau.txt`) :
   `an05_c082` (αn 0,5, H 0,82) Pfus TORAX 1571,86 MW (−7,05 %) à 0,75 contre 1703,23 MW (+0,71 %) à 0,575 ;
   `an05_c085` 1051,79 MW à 0,75 (contrôle au bit près de A-11r) contre 1580,19 MW (−6,09 %) à 0,575 ;
   H de cohérence à αn 0,5 : 0,8020 (0,75) → 0,8231 (0,575). Pas de nouveau calcul TORAX nécessaire.

## Décision (critère du DESK : résultats publiés A-11c, A-12* bougent de moins de 2 %)
Ils ne bougent pas du tout (configurations identiques au bit près). **Défaut passé à 0,575** dans `passerelle.py`
(`LISSAGE_RHO_A = 0.575` ; `LISSAGE_RHO_A_A11S` gardé comme alias). Pour que les unités historiques restent
reproductibles au bit près, la valeur 0,75 est une constante nommée `LISSAGE_RHO_A_A11M`, passée explicitement par
`a11m_lissage_defaut/cas_m.py`, `a11q_diffusion_defaut/cas_q.py` et comme défaut de `--rho_a` dans
`a11r_seuil_decrochage/cas_r.py` et `a11s_choix_rho_a/cas_s.py`. Contrôle : les empreintes sha256 des 9
configurations construites à 0,75 sont identiques avant et après le changement (`diff audit_avant.txt audit.txt` :
seules diffèrent les lignes du défaut et de l'écriture explicite). Réversible : remettre `LISSAGE_RHO_A = 0.75`.

## Réserve
Le choix 0,575 vient de la seule machine de 400 MWe (A-11s). Si une future base avec piédestal PROCESS et αn < 1
(par exemple une base SPARC ou ARC à piédestal) passe par la passerelle, refaire le critère de marge au seuil TEM
(`../a11s_choix_rho_a/proxy_ane.py`) pour cette base avant de conclure.
