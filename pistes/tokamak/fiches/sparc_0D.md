# SPARC en 0D avec PROCESS v3.4.2 (mode évaluation) — unité A-02

> Statut : **comparaison validée dans la tolérance du DESK (≤ 15 %)** pour Pfus et Q, sous réserve des limites ci-dessous. Les conclusions tirées de la chaîne sur le grand tokamak (A-01, A-05) restent **provisoires** tant que le cas ITER (A-03) n'est pas reproduit : SPARC (R0 = 1,85 m, 12,2 T) est une machine très différente de la référence (R0 = 8 m).
> Sources : entrées de `references/sparc_IN.DAT` (Creely et al., J. Plasma Phys. 86, 865860502, 2020, tableaux 1 et 2, lus le 03/12/2026) ; résultats de `campagnes/004_sparc_eval/resultats.csv`.

## Valeurs publiées (Creely 2020, tableaux 1 et 2)
Pfus = 140 MW ; Q = 11 ; Ip = 8,7 MA ; H98y2 = 1 ; ⟨ne⟩ = 3,1·10²⁰ m⁻³ ; P_RF = 11,1 MW ; P_ohm = 1,7 MW ; τE = 0,77 s. Le Q publié se retrouve comme Pfus/(P_RF + P_ohm) = 140/12,8 = 10,9. C'est la définition de `big_q_plasma` de PROCESS : dans `resultats.csv`, Pfus/Q vaut 12,4 à 12,7 MW pour toutes les configurations, soit la puissance injectée + ohmique.

## Comparaison
| Config (campagne 004) | q95 | Ip (MA) | Pfus (MW) | écart vs 140 | Q | écart vs 11 |
|---|---|---|---|---|---|---|
| q95_3_44 (**point de calage**) | 3,44 | 8,705 (campagne 006) | 147,8 | **+5,6 %** | 11,88 | **+8,0 %** |
| q95_3_4 | 3,4 | 8,81 (essai local, non versionné) | 154,7 | +10,5 % | 12,43 | +13,0 % |
| q95_3_6 | 3,6 | — | 122,5 | −12,5 % | 9,86 | −10,4 % |
| q95_3_2 | 3,2 | — | 192,7 | +37,6 % | 15,37 | +39,7 % |
| q95_3_0 | 3,0 | — | 236,0 | +68,6 % | 18,54 | +68,5 % |

Critère du DESK : écart ≤ 15 % sur Pfus et sur Q → **satisfait** (+5,6 % et +8,0 % au point de calage ; les deux restent sous 15 % pour q95 de 3,4 à 3,6).

## Sensibilités (q95 = 3,4 ; référence Pfus = 154,7 MW, Q = 12,43)
| Variation | Pfus (MW) | Q |
|---|---|---|
| ref (αn = 0,53, αT = 1,5, H = 1) | 154,7 | 12,43 |
| αn = 0,33 (profil de densité plus plat) | 131,6 (−14,9 %) | 9,78 |
| αn = 0,8 | échec `code_1` (6,6 s), cause non capturée | — |
| αT = 1,2 | 130,9 (−15,4 %) | 10,32 |
| αT = 1,8 | 175,2 (+13,3 %) | 14,25 |
| H = 0,7 | 42,6 (−72 %) | 2,37 |
| q95 = 3,8 | échec `code_1` (6,4 s), cause non capturée | — |

- **Pfus ∝ q95^−3,6** entre q95 = 3,0 et 3,6 (236,0 → 122,5 MW, calcul sur `resultats.csv`) : à champ, densité, H et chauffage fixés, Pfus croît comme Ip^≈3,6. Le critère de 15 % sur Pfus équivaut donc à connaître Ip à ≈ ±4 %. Le test est aussi bon que le calage d'Ip.
- Les profils comptent autant : changer αT de 1,5 à 1,2 ou 1,8 déplace Pfus de −15 % / +13 % (profils non publiés au point près : la publication donne νT = 2,5 et νn ; la correspondance avec αT/αn de PROCESS n'est pas démontrée ici).
- H = 0,7 donne Q = 2,37. La publication annonce Q > 2 à H = 0,7 (énoncé repris de la description de la campagne 004, écrite après lecture de l'article ; la phrase exacte n'a pas été recopiée : à confirmer en relisant l'article).

## Limites (à lire avant d'utiliser ce résultat)
1. **Ip, τE, Pohm, Pinj versionnés (campagne 006, A-02b)** : à q95 = 3,44, `resultats.csv` de `campagnes/006_sparc_calage/` donne Ip = 8,705 MA (publié 8,7), τE = 0,764 s (0,77), Pinj = 11,12 MW (11,1), Pohm = 1,32 MW (1,7 : −22 %, seul écart notable, 3 % du bilan de puissance), Te moyen = 6,66 keV (valeur publiée non vérifiée). Détail : `campagnes/006_sparc_calage/analyse.md`. À q95 = 3,4 : Ip = 8,808 MA, Pfus = 154,68 MW (identique à 004 et à l'essai local).
2. **Le calage de q95 (3,44) est un réglage**, pas une prédiction : Ip est imposé par la publication. Le test porte sur la chaîne « loi de confinement IPB98(y,2) (H = 1) + profils + bilan de puissance + réactivité », avec B0, R0, a, κ, δ, ⟨ne⟩, H et puissance de chauffage imposés.
3. **Contournement artificiel du courant piloté** : SPARC n'a pas de courant piloté, mais PROCESS fait passer l'ajout de chauffage par son bloc de courant piloté, qui divise par zéro si la fraction auxiliaire est nulle. `sparc_IN.DAT` fixe donc `f_c_plasma_non_inductive = 0,2`, `eta_cd_norm_ecrh = 1,0` (borne haute) et `i_bootstrap_current = 3` (Wilson ; Sauter donne `inf`) ; la puissance de CD résultante (≈ 0,25 MW, essai local) est retranchée du chauffage (`p_hcd_primary_extra_heat_mw = 10,85` MW). La puissance injectée totale (≈ 11,14 MW en local) est proche des 11,1 MW publiés ; Pfus/Q du csv donne 12,44 MW (injection + ohmique) contre 12,8 MW publiés (−2,8 %).
4. **Construction radiale et aimants non publiés** : choix de `sparc_IN.DAT` (TF 0,35 m en Nb3Sn, couverture sortante 0,1 m), sans effet attendu sur Pfus et Q en mode évaluation, mais ces modèles d'ingénierie ne sont pas validés ; contraintes d'ingénierie non lues.
5. Le divertor (`i_div_heat_load = 0`) et la contrainte 81 sont désactivés (sans piédestal, densité à la séparatrice nulle) : `q_div` vaut 0 dans le csv, sans signification.
6. Deux configurations en échec (αn = 0,8 ; q95 = 3,8), cause inconnue (la console n'était pas conservée à cette campagne ; `campagne.py` l'enregistre maintenant) : à ne pas interpréter comme une limite physique.

## Conclusion (provisoire)
Avec les paramètres publiés de SPARC, PROCESS v3.4.2 retrouve Pfus et Q à moins de 10 % au point de calage Ip ≈ 8,7 MA. La chaîne 0D reproduit donc correctement ce cas d'évaluation ; la sensibilité forte à Ip (Pfus ∝ Ip^≈3,6) et aux profils rappelle que l'accord dépend du calage. ITER (A-03) reste nécessaire pour valider le régime de la référence.

## Bilan de puissance publié et fraction de rayonnement retirée (A-05g, 2026-12-11)
Creely 2020 (§ 4, définition de τE) : « P_loss is the power lost through the separatrix via plasma transport (this term does not include radiated power) » : tout le rayonnement est retiré, ce qui correspond à `f_p_plasma_core_rad_reduction` = 1,0 ; `sparc_IN.DAT` a 0,6 (hérité de l'exemple PROCESS). Reconstitution (`campagnes/031_sparc_rr10/verif_bilan_sparc.py`, tableau 2 de [Creely 2020](https://doi.org/10.1017/S0022377820001257)) : Palpha 28,02 + P_RF 11,1 + P_ohm 1,7 = 40,82 MW ; W_th 21,13 MJ (volume elliptique 20,76 m³, non publié) ; W/τE 27,44 MW ; 13,4 MW retirés (12,0-14,8 MW pour V ±5 %) ; P_sep publié 191 × R0/B0 = 28,96 MW. La reproduction de A-02 est refaite avec rr 1,0 dans la campagne 031 (en calcul).

**Résultat de 031 (2026-12-11, `campagnes/031_sparc_rr10/analyse.md`)** : avec rr 1,0 au point de calage (Ip 8,705 MA), Pfus 129,16 MW (−7,7 % vs 140) et Q 9,815 (−10,8 % vs 11) : la reproduction reste dans la tolérance de 15 %, avec un écart de signe inversé. Ploss PROCESS 26,86 MW (W/τE reconstitué 27,44), rayonnement retiré 11,07 MW. Écarts restants : τE 0,879 s (+14,2 %) et ⟨Te⟩ 6,25 keV (publié 7,3) → A-05g2. À q95 3,5 (Ip 8,556 MA), Q sort de la tolérance (−18,0 %).
