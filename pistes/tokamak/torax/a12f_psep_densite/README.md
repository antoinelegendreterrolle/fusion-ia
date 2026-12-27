# A-12f — Tenue de la H-mode nominale de SPARC en convention P_net, sans hystérésis (provisoire)

Question (DESK) : quelle puissance d'ICRF tient la H-mode au plateau nominal de SPARC si le seuil est l'éq. (6) de
Delabie et al. 2026 (NF 66 036016, p. 8 : P_sep/S = 0,030 Bt^0,73 n̄e^1,07 (2/Meff)^0,97, rayonnement retiré), sans
hystérésis ? Estimation statique de A-12e : ≈ 19 MW (`../a12e_hysteresis/README.md`, § Conclusion).

## 1. Montage (vérification préalable demandée par le DESK)
- Dans TORAX 2.0.0, `P_LH_prefactor` est un `pydantic.PositiveFloat` (`torax/_src/pedestal_model/config.py` l. 126) :
  **un préfacteur interpolé en temps n'est pas accepté**. Le montage prévu par le DESK est impossible tel quel.
- `P_LH_hysteresis_factor` est un `UnitIntervalTimeVaryingScalar` (même fichier, l. 127) et ne sert qu'en H-mode : seuil de
  retour = P_LH × préfacteur × facteur (`formation/power_scaling_formation_model.py` l. 336, 371-373).
- Choix de cette unité (`cas_f.py`) : préfacteur constant **1,0169** (éq. 6 / Martin au plateau nominal n̄e 3,443e20,
  A-12e) et facteur de retour **h(t) = (n̄e(t)/n̄e,nom)^0,353** (0,353 = 1,07 − 0,717, exposants de l'éq. 6 et de la loi
  de Martin de TORAX) : h = 0,848 à 2e20, 1 au plateau. Ce n'est pas une hystérésis : en H-mode, le seuil de retour suit
  exactement l'éq. (6) pendant toute la montée de densité, et vaut l'éq. (6) sans hystérésis au plateau.
- Limite : le critère d'**accès** L → H reste 1,0169 × Martin, soit un seuil surestimé à 2e20 (l'éq. 6 y vaut
  0,848 × 1,0169 = 0,862 × Martin). L'accès réel est donc plus facile que dans le calcul : un accès franchi ici l'est
  aussi avec l'éq. (6).
- Scénario de A-12d/A-12e inchangé (`../a12e_hysteresis/cas_e.py` : départ L-mode stationnaire, ⟨n⟩_vol 2,0e20 jusqu'à
  3 s, rampe jusqu'au nominal en 5 s, ICRF 25 MW jusqu'à 9 s puis rampe de 1 s vers la valeur finale, fin à 14 s).

## 2. Calculs TORAX (3)
| Cas | ICRF final | Accès à 2e20 (P_heat / (1,0169 × Martin) à t = 0) | Mode à 1,0 s | Rapport à l'éq. (6) à 14 s | Mode à 14 s | Pfus à 14 s (MW) | H98 | Q |
|---|---|---|---|---|---|---|---|---|
| `f15` | 15 MW | 1,248 | H | 0,264 | **L** (retour vers 10,0 s) | 1,06 | 0,232 | 0,041 |
| `f17` | 17 MW | 1,248 | H | 0,312 | **L** (retour vers 10,0 s) | 1,32 | 0,241 | 0,049 |
| `f19` | 19 MW | 1,248 | H | **1,028** | **H** | 149,6 | 1,038 | 7,55 |

(Sorties : `f15.txt`, `f17.txt`, `f19.txt` et `.json` ; « mode » : 0 L, 1 H, 3 transition vers L.) Les trois calculs sont
identiques jusqu'à 9 s (même scénario) ; pendant la montée de densité à 25 MW le rapport à l'éq. (6) passe de 1,534
(3,0 s) à 1,202 (8,0 s) : la H-mode tient pendant la montée. Contrôle : au plateau à 25 MW, le rapport 1,202 de `f19`
= celui de l'éq. (6) estimé en A-12e (1,202 à 25 MW, tableau § 3).

## 3. Conclusion (provisoire)
- **Sans hystérésis, avec le seuil sur P_net de l'éq. (6), la H-mode nominale de SPARC tient avec 19 MW d'ICRF et se
  perd avec 17 MW** : puissance minimale entre 17 et 19 MW, en accord avec l'estimation statique de A-12e (≈ 19 MW).
- À 19 MW, la marge est faible (2,8 %) ; à 17 MW, la perte est franche (le seuil passe sous 0,6 dès 10 s puis L-mode).
  La puissance nominale publiée (11 MW) ne suffirait donc dans cette convention qu'avec une hystérésis d'environ 0,73
  (rapport de A-12e à 11 MW), non chiffrée en accès ouvert.
- Dans la convention P_loss (loi TC-26(Bt) recommandée par Delabie 2026), la question ne se pose pas (1,120 à 11 MW,
  A-12e). Le résultat dépend donc de la convention de puissance, déjà identifiée : pas de désaccord avec une publication,
  pas de PR.
- Non fait : la recherche d'une version ouverte de Ryter et al. 2013 (NF 53 113003) pour chiffrer P_HL/P_LH (→ A-12g).
