# A-11c — SPARC dans la passerelle, avec les entrées de Rodriguez-Fernandez et al. 2020

**Statut : provisoire** (couche 1,5D validée seulement sur le cas à transport constant de A-10 ;
ici QLKNN est comparé à TGLF-SAT1, autre modèle de transport).

Source : P. Rodriguez-Fernandez et al., J. Plasma Phys. 86 (2020) 865860503,
doi:10.1017/S0022377820001075, accès libre ; PDF lu sur
[OSTI 1705066](https://www.osti.gov/pages/servlets/purl/1705066) (non versionné).

## Question
La passerelle A-11 (TORAX 2.0.0 + QLKNN) retrouve-t-elle Q ≈ 9 (TRANSP + TGLF + EPED) quand on
lui donne les entrées de l'article au lieu de celles de PROCESS ? Critère du DESK : écart ≤ 30 %.

## Entrées alignées (`cas_rf2020.py`, détail en tête du fichier)
Lues en vecteurs dans le PDF par `extraire_rf2020.py` → `rf2020_courbes.json` (résidus
d'étalonnage ≤ 6e-4 keV, 3e-4 sur n_ped) :
- **profil de densité** de la fig. 3(b), prescrit (NRMSD TORAX/fig. 0,33 %, ν_ne 1,33 contre 1,3) ;
- **haut de piédestal** à ρ 0,94 : Te = Ti = 4,29 keV, ne 2,87e20 m⁻³ (fig. 3b). Cohérence avec
  EPED : la croix nominale de la fig. 6(a) est à n_ped 2,60e20, P_ped 0,387 MPa ;
  2,87e20 × 4,29 keV × (1 + 0,9) ≈ 0,375 MPa (−3 %). NB : le DESK citait « ~3e20 » (légende de
  la fig. 6b) ; la fig. 6(a) place le point nominal à 2,6e20 ;
- P_ICRF 11 MW (tableau 1), 78 % aux ions (§ 3.3), dépôt central ;
- composition du § 3.1.3 : nDT/ne 0,85, ³He 5 %, W 1,5e-5, impureté légère « Z = 9 » représentée
  par O à 0,00616 ;
- géométrie et Ip du point PROCESS `q3_44` (036) : R0 1,85 m, B0 12,2 T, Ip 8,705 MA (tableau 1 :
  1,85 m, 12,2 T, 8,7 MA), forme d'ITER hybride remise à l'échelle (A-11).

## Résultats (`tableau.md`)
| | Publié | TORAX sans dents de scie (`base`) | TORAX avec dents de scie (`scie`) |
|---|---|---|---|
| Q | 9,0 (tableau 3) ; 9,05 (fig. 6c) | 15,19 (+68 %) | **11,10 (+22,7 %)** |
| Pfus (MW) | ≈ 108,5 (déduite du § 3.3) | 176,8 | 131,7 (+21 %) |
| H98 | 1,0 (tableau 3) ; 1,047 (fig. 6c) | 1,155 | 1,087 |
| ⟨Te⟩ / ⟨Ti⟩ (keV) | 8,2 / 7,8 | 10,01 / 9,16 | 8,81 / 8,29 (+7,4 % / +6,3 %) |
| Prad (MW) | 13,2 | 15,9 | 14,2 |
| f_bootstrap | ≈ 0,12 | 0,201 | 0,182 |
| q95 | ≈ 3,4 | 4,00 | 4,08 |

**Avec les entrées alignées (dont un modèle de dents de scie, que l'article utilise aussi :
Porcelli, § 3.1.2), l'écart sur Q est de +22,7 %, sous le seuil de 30 % : pas de désaccord
établi, pas de PR.** Les dents de scie pèsent ~35 % de Q : sans elles, q_min tombe à 0,56 et le
cœur se pique (Q +68 %). Le patch central χ 0,1 (`centre01`) ne change Q que de +1,6 %.

Sensibilité au piédestal (fig. 6c, T_ped dégradée, densité gardée), avec dents de scie :
| T_ped / EPED | Q publié | Q TORAX | H98 publié | H98 TORAX |
|---|---|---|---|---|
| 1 | 9,05 | 11,10 (+22,7 %) | 1,047 | 1,087 |
| 2/3 | 5,09 | 4,31 (−15,4 %) | 0,875 | 0,854 |
| 1/2 | 3,06 | 1,87 (−38,8 %) | 0,754 | 0,698 |

TORAX + QLKNN est **plus sensible au piédestal** que TRANSP + TGLF : Q divisé par 5,9 entre 1 et
1/2, contre 3,0 publié. Sur H98 l'écart reste ≤ 7,4 %. L'article ne précise pas sa définition
de Q : avec Q = Pfus / P_ICRF, le point 1/2 donne 2,34 (−24 %). À creuser (A-11e).

> **Note A-11e (2026-12-27, PR `[À VÉRIFIER PAR ANTOINE]`, provisoire)** : l'article compte
> l'ohmique dans Q (p. 2 ; POPCON 140 MW / 11,2 = 12,50 MW > P_ICRF 11 MW) : à définition égale
> l'écart à 1/2 est bien **−38,8 %**, au-delà du seuil de 30 % du DESK. Les profils dégradés de la
> fig. 6(d) (lus en vecteurs) concordent avec TORAX entre ρ 0,5 et 0,94 (NRMSD ≤ 6,9 %) ; l'écart est
> au cœur, que le modèle de dents de scie « simple » aplatit (Te(0) 7,9 contre 17,6 keV). Sans dents de
> scie, Q 4,11 (+34 %) : la valeur publiée est encadrée par les deux réglages. Le « ÷ 5,9 » ci-dessus
> est donc d'abord un effet du modèle de dents de scie (÷ 3,7 sans, ÷ 3,0 publié). Détails :
> `../a11e_piedestal/README.md`, `comparer.txt` ; suite : A-11n.
>
> **Amendement A-11n (2026-12-28, provisoire, à relire : A-11o)** : le cœur « aplati en permanence »
> ne vient pas du modèle de dents de scie de TORAX lui-même mais de la passerelle, qui accélère 200 fois
> la diffusion du courant (`current_diffusion_time_reduction_factor`) : le déclencheur partait à chaque
> pas de transport (période 0,039 s). Avec la diffusion physique, la période vaut 1,0-1,8 s (≈ 1 s publié
> avec `s_critical` 0,05) et Q vaut 12,1-12,3 (+34 à +36 %) au point EPED, **2,17-2,22 (−27 à −29 %)** à
> T_ped/2 : l'écart à 1/2 repasse sous le seuil de 30 %. Le rapport Q(1/2)/Q(EPED) reste 0,18 (0,34
> publié) : TORAX + QLKNN reste nettement plus sensible au piédestal, mais l'écart ne vient pas de la
> fréquence des crashs. Détails : `../a11n_scie/README.md`, `tableau.txt` (sur `main`).
>
> **Relecture A-11o (2026-12-28, exécution différente, provisoire)** : amendement confirmé. Période et
> rayon publiés relus p. 14 (« r/a ∼0.5 », « τsaw ≈1 s ») ; chiffres de `tableau.txt` refaits depuis les
> séries brutes (à 0,003 près) ; rejeu TORAX de `n5_ttop12_f1_s005` identique ; fenêtre longue 24-30 s :
> Q(1/2) 2,212 (−27,8 %), Q(EPED) 12,137 (+34,2 %), rapport 0,182. Le passage sous 30 % à T_ped/2 reste
> à moins d'un point du seuil (−29,2 % à s_critical 0,1) : ce qui est robuste, c'est le rapport 0,18
> contre 0,34 et l'excès de +34 % au point EPED. Détails : `../a11n_scie/relecture/`.

> **Note A-11d (2026-12-29, PR `[À VÉRIFIER PAR ANTOINE]`, provisoire)** : avec l'équilibre publié de SPARC
> (FreeGS, dépôt CFS SPARCPublic) au lieu de la forme d'ITER remise à l'échelle, et la diffusion du courant
> physique de A-11n : Q **8,88** au point EPED (−1,8 % ; 8,74-9,89 selon la surface de bord et s_critical),
> q95 3,25-3,41, f_bootstrap 0,155-0,170 ; mais Q **1,29** à T_ped/2 (**−57,9 %** ; −55 à −60 %) : rapport
> Q(1/2)/Q(EPED) 0,145 contre 0,339 publié. Détails : `../a11d_geometrie_sparc/README.md`, `tableau.txt`.

## Limites
- Modèle de dents de scie « simple » de TORAX 2.0.0 (déclenchement et redistribution simples),
  pas Porcelli ; le nombre de crashs n'a pas été relevé ; Pfus quasi constante sur 4 – 8 s
  (131,6 – 131,8 MW). La fig. 3(b) montre le sommet d'un cycle (centre plus piqué) : Te0 16,4
  contre 22,3 keV, NRMSD Te 18,6 %, Ti 17,4 %.
- NRMSD des variantes à piédestal dégradé : calculées contre la fig. 3(b) nominale, non
  significatives (les profils dégradés sont sur la fig. 6d, non extraits).
- Forme d'ITER hybride : q95 4,0 – 4,1 contre ≈ 3,4 publié (κ_sep 1,97, δ 0,54 pour SPARC) ;
  f_bootstrap 0,18 – 0,20 contre 0,12 (Sauter contre Hager). A-11d.
- Pas de ⁴He (cendres) : l'article les suit avec NUBEAM.

## Reproduire
```
python -I extraire_rf2020.py 1705066.pdf rf2020_courbes.json          # venv jetable avec pymupdf
.venv-torax/bin/python -I pistes/tokamak/torax/a11c_sparc_rf2020/cas_rf2020.py --variante scie
#   variantes : base, centre01, scie, ttop23, scie_ttop23, scie_ttop12 (14 à 19 s chacune)
python -I pistes/tokamak/torax/a11c_sparc_rf2020/tableau.py > pistes/tokamak/torax/a11c_sparc_rf2020/tableau.md
```
