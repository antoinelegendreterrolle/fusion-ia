# A-04, point 1 de la PR #1 — d'où vient le τE publié d'ARC (0,64 s) ? (2026-12-19)

> Provisoire. Calcul à la main, sans simulation : `tau_e_publie.py` (sortie `tau_e_publie.txt`,
> `python3 -I tau_e_publie.py > tau_e_publie.txt`). Source : Sorbom et al. 2015,
> [arXiv:1409.3540](https://arxiv.org/abs/1409.3540), source TeX (`02DesignOverview.tex`, tableau 1 ;
> `03PlasmaPhysicsBasis.tex` ; `05FusionPowerCore.tex`).

## Résultat
- Avec βN 2,59 du tableau 1 : βT 1,943 %, ⟨p⟩ 654 kPa, ⟨p⟩V 92,3 MJ, W = 3/2 ⟨p⟩V 138,4 MJ.
  À P_heat = Pα + P_LH + P_IC = 105 + 25 + 13,6 = 143,6 MW :
  **W/P = 0,964 s, ⟨p⟩V/P = 0,643 s** (publié 0,64 s). Avec βT 1,9 % du tableau : 0,942 et 0,628 s.
- Les facteurs H publiés vont avec ≈ 0,96 s, pas avec 0,64 s : ITER89-P donne τ89 0,342 s, donc
  H89 2,8 → 0,959 s (coefficients de la loi de mémoire **[à vérifier]**) ; IPB98(y,2), contrôlée contre
  PROCESS à 0,11 % (`../a04_relecture/`), donne H98 1,83 pour W 137,8 MJ à 143 MW.
- **Hypothèse la plus probable : le τE du tableau 1 est ⟨p⟩V/P_heat, le facteur 3/2 de W est omis**
  (0,64 = 2/3 × 0,96). Non prouvé : l'article ne donne aucune formule de τE. Il écrit seulement
  « n T τE ∼ p_th τE » (éq. 28, `03PlasmaPhysicsBasis.tex`) ; la seule formule avec 3/2 est
  W_th = 3/2 V⟨p⟩ (éq. 42, analyse des disruptions, `05FusionPowerCore.tex`).
- Autre incohérence mineure du texte : G = βN H/q95² vaut 0,140 avec H89 2,8 (publié G89 0,14),
  mais 0,090 avec H98 1,8 (publié G98 0,08, ce qui correspondrait à H98 ≈ 1,60).

## Conséquence pour A-04
Le τE publié ne doit pas servir de cible de comparaison. Comparer W (≈ 135-138 MJ), βN et les facteurs H.
Recherche d'un erratum ou d'une reprise des paramètres (Kuang et al. 2018,
[OSTI 1614476](https://www.osti.gov/pages/biblio/1614476)) : rien trouvé sur τE (PDF non lu).
