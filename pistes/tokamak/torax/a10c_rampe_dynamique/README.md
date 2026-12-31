# A-10c · Cas dynamique ITER L-mode de l'article TORAX (fig. 7)

**Référence** : J. Citrin et al., *TORAX: A Fast and Differentiable Tokamak Transport Simulator
in JAX*, [arXiv 2406.06718v4](https://arxiv.org/abs/2406.06718), § V, p. 12 (texte) et
**figure 7**, p. 13. Texte de l'article : « 300 seconds of plasma evolution with 3 phases: a 100
second current rampup from 3 MA to 15 MA, a 100 second flattop phase, and a 100 second current
rampdown back to 3 MA. 20 MW of pure electron heating was applied, ramping up and down during the
current ramps. During the flattop phase, the power was modulated for 60 seconds […]. Plasma
density was prescribed as flat, with a varying magnitude fixed to a Greenwald fraction of 0.5.
[…] RAPTOR and TORAX track the dynamics closely, with a NRMSD< 5% for both Te and Ti. »
Titres des panneaux : ⟨Te⟩ NRMSD = 4.01 %, ⟨Ti⟩ NRMSD = 3.56 %.

**Critère du DESK** : NRMSD < 5 % sur ⟨Te⟩ et ⟨Ti⟩ (valeur de l'article).

## Fichiers
| Fichier | Rôle |
|---|---|
| `extraire_fig7.py` | lit les 4 panneaux de la fig. 7 en vecteurs (pymupdf, venv jetable ; PDF non versionné) → `fig7_courbes.json` |
| `config_rampe.py` | configuration reconstruite (TORAX 2.0.0) et 4 variantes de sensibilité |
| `comparer_c.py` | lance une variante (13-17 s ici), calcule les NRMSD → `resultats/<variante>.json` |
| `tableau.py` | résume → `tableau.txt` |

Reproduire (racine) : `bash scripts/setup.sh torax`, puis
`.venv-torax/bin/python -I pistes/tokamak/torax/a10c_rampe_dynamique/comparer_c.py base sans_fusion T0_plat dt05 psi_parametres`
et `python3 -I pistes/tokamak/torax/a10c_rampe_dynamique/tableau.py`.

## Entrées relues dans la figure (panneaux du bas, identiques pour les deux codes)
- Ip : linéaire par morceaux (0 s, 3 MA), (100 s, 15 MA), (200 s, 15 MA), (300 s, 3 MA)
  (`tableau.txt` ; la courbe RAPTOR a un sommet intermédiaire à 46,5 s sur la même droite).
- Pext : rampe 0 → 20 MW sur 0-100 s, créneaux 20 / 10 MW de 10 s (fronts de 1 s) de 110 à
  161 s, 20 MW jusqu'à 200 s, rampe 20 → 0 MW sur 200-300 s.
- Contrôle : entrées appliquées par TORAX 2.0.0 à 0,005 MA et 0,04 MW près (`tableau.txt`).

## Choix de reconstruction (agent, réversibles, provisoire)
Non publiés : tout le reste. Repris du cas de la fig. 6 / tableau II (`../a10_iter_lmode/`) :
géométrie CHEASE ITER hybrid, D-T 50/50, Z_eff 2 (néon), χi 2 et χe 1 m²/s constants, bord
Te = Ti = 0,2 keV, dépôt gaussien (centre 0,11, largeur 0,2) avec 100 % aux électrons, bootstrap
de Sauter, ohmique, échange e-i, fusion. Densité non évoluée, plate, ⟨n⟩ = 0,5 n_GW(Ip(t)).
T initiales linéaires 0,8 → 0,2 keV : moyenne arithmétique sur les mailles 0,500 keV, valeur de
départ des deux courbes (RAPTOR 0,495 / 0,478, TORAX 2024 0,499 / 0,499). ψ initial pris dans
l'équilibre, remis à 3 MA. dt fixe 0,2 s. « Average temperature » = moyenne arithmétique sur les
50 mailles, comme pour la fig. 6 (vérifié dans A-10).

## Résultat (`tableau.txt`, `resultats/*.json`)
NRMSD (éq. 41) de TORAX 2.0.0, aux sommets des courbes de la figure :

| Variante | ⟨Te⟩ / RAPTOR | ⟨Te⟩ / TORAX 2024 | ⟨Ti⟩ / RAPTOR | ⟨Ti⟩ / TORAX 2024 |
|---|---|---|---|---|
| **base** | **2,002 %** | **0,600 %** | **2,272 %** | **0,414 %** |
| sans fusion | 1,658 % | 1,120 % | 2,652 % | 0,439 % |
| T initiales plates 0,5 keV | 1,990 % | 0,600 % | 2,263 % | 0,411 % |
| dt 0,5 s | 1,915 % | 0,559 % | 2,262 % | 0,255 % |
| ψ initial depuis j paramétré | 1,972 % | 0,613 % | 2,262 % | 0,414 % |

- **Critère rempli** : < 5 % sur ⟨Te⟩ et ⟨Ti⟩ contre RAPTOR dans les 5 variantes (1,66-2,65 %).
- **TORAX 2.0.0 retrouve TORAX 2024 à 0,4-0,6 %** (base) : la configuration reconstruite est
  très probablement celle de l'article à peu de chose près ; les variantes montrent que les
  choix non publiés (fusion, profil initial, pas de temps, ψ initial) changent l'écart à RAPTOR
  de 0,4 point au plus.
- Écart instantané maximal à RAPTOR : 32,6 % (⟨Te⟩) et 24,3 % (⟨Ti⟩) à t = 1 s (transitoire de
  départ : TORAX 2024 lui-même s'écarte de RAPTOR de 13 % à 5 s) ; après 20 s, ≤ 4,5 % (⟨Te⟩,
  à 299 s, fin de descente ; TORAX 2024 : 1,827 contre 1,745 keV, +4,7 %) et ≤ 2,9 % (⟨Ti⟩).

## Point non résolu : les NRMSD imprimées dans la figure
Recalculées sur les courbes extraites, les NRMSD TORAX 2024 / RAPTOR valent 2,50 % (⟨Te⟩) et
2,47 % (⟨Ti⟩) aux sommets, 2,53 / 2,58 % sur une grille de 1 s, contre **4,01 et 3,56 %
imprimés**. Pour la fig. 6, la même méthode retrouvait les valeurs imprimées à 0,01 % près (A-10).
La numérisation n'est pas en cause (axes étalonnés à 1e-3 s et 1e-6 keV près, entrées relues
exactement). Hypothèse [non vérifiée] : l'article calcule ces deux NRMSD autrement (profils
complets Te(ρ, t), ou grilles temporelles non alignées). Sans conséquence pour le critère : avec
la même métrique, TORAX 2.0.0 est **plus proche** de RAPTOR (2,0-2,3 %) que TORAX 2024 (2,5 %),
et sous 5 % dans tous les cas.

**Conclusion** : la chaîne TORAX 2.0.0 reproduit aussi le cas **dynamique** publié (rampes de
courant, modulation de chauffage, diffusion du courant sur 300 s) sous le critère de l'article.
Limite inchangée : coefficients de transport constants, pas de validation de QLKNN.
