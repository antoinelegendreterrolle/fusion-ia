# A-12h — Hystérésis H → L sur paroi métallique : ce que disent les sources ouvertes

Unité A-12h (2026-12-31). Aucun calcul TORAX, aucune arithmétique nouvelle : lecture de sources.
Les PDF lus ne sont pas versionnés (droits d'auteur) ; les liens ci-dessous les redonnent.

## Question
A-12e à A-12g : au nominal de SPARC (11 MW d'ICRF), la puissance nette (rayonnement de cœur retiré) vaut
0,728 du seuil de l'éq. (6) de Delabie 2026 et 0,782 du seuil de Hughes 2025
(`../a12e_hysteresis/README.md` ; `../a12g_hysteresis_mesuree/README.md`, § Question). La H-mode n'y tient que si,
**à densité fixe et en convention P_net**, le seuil de retour H → L vaut au plus ≈ 0,73 fois le seuil d'accès.
Sur paroi métallique, P_HL/P_LH ≤ 0,73 est-il mesuré ?

## Domaines primaires visés par le DESK (état le 2026-12-31 02:25 UTC)
| Source visée | Domaine | Résultat |
|---|---|---|
| JET-ILW, EPS 2013 P2.168 / EPS 2014 P1.013 | lac913.epfl.ch | refusé par le proxy (HTTP 403, « network settings don't allow this host ») |
| Ryter et al. 2013, NF 53 113003 | pure.mpg.de | refusé (HTTP 403) ; iopscience renvoie une page HTML, pas le PDF (article non ouvert) |
| C-Mod, PSFC/JA-05-35 | dspace.mit.edu | refusé (HTTP 403) |
| JET-ILW, WPJET1CP16_14729 | scipub.euro-fusion.org | pas de réponse en 60 s (code 000) ; **version publiée lue sur OSTI** (ci-dessous) |
| JET DT, L-H en T et DT (Solano ?) | iris.cnr.it | refusé (HTTP 403) ; version OSTI 2438738 lue : ne traite pas l'hystérésis H → L |

## Sources lues (accès ouvert)
1. **JET-ILW (paroi Be/W)** — A. Huber et al., *Comparative H-mode density limit studies in JET and AUG*,
   Nuclear Materials and Energy 12 (2017) 100–110 (= WPJET1CP16_14729 du DESK), https://www.osti.gov/pages/servlets/purl/1817580,
   **p. 107, § 6, à propos de la fig. 11** (P_sep contre f_GW, JET-ILW, Ip/BT = 2,0 MA / 2,4 T, cible verticale) :
   > « The black dashed line in Fig. 11 corresponds to the ITPA scaling law Pthr,08 ∼ ne^0.717 BT^0.803 S^0.94 [26] […]
   > Additionally, the graph contains the (ne, Psep) pairs for the L-H transition for the pulses with the same magnetic
   > field configuration […] [27,28]. Several pairs have been included for the H-L transitions too. Note that on JET the
   > L-H hysteresis has not been observed, or at least it is very weak. »

   Convention, même page : « Psep = P + PNBI − dWdia/dt − Prad bulk », soit la convention **P_net** (rayonnement de
   cœur retiré) ; les paires sont placées dans le plan (densité, P_sep), donc comparées **à densité donnée**.
   Les références [27,28] sont les actes EPS de Delabie (domaine bloqué). Aucun rapport chiffré.
2. **ASDEX Upgrade (paroi W)** — U. Plank et al. 2023, PPCF 65 014001, https://doi.org/10.1088/1361-6587/aca35b,
   **p. 10, fig. 6** (déjà cité en A-12e, relu ici dans le PDF) :
   > « PHL aligns very well with PLH, but the lack of hysteresis, which is usually observed [12], can be ascribed to the
   > fact that the density dependence is not captured in figure 6(a). Due to the design of the discharges, the L–H
   > transitions occur systematically at lower plasma densities than the respective H–L back transitions. If the density
   > increase were taken into account, a hysteresis between PLH and PHL would be visible. »

   [12] = Ryter et al. 2013 (non lu, domaine refusé). Hystérésis **à densité fixe** affirmée, non chiffrée.
3. **Revue ITPA** — M. Yoshida et al. 2025, *Transport and confinement physics: Chapter 2 of the special issue: on the
   path to tokamak burning plasma operation*, Nucl. Fusion 65 033001, https://www.osti.gov/servlets/purl/2526596 :
   - **p. 87, § 7.6.3** : « Substantial power hysteresis has been observed in DIII-D between the L–H transition threshold
     power (separatrix loss power) and the required ‘holding’ power below which an H-L back-transition is initiated.
     These observations contrast recent results in AUG, where a significant L-H/H-L power hysteresis was only obtained if
     the density difference between the pre-L-H transition L-mode plasma and the pre-H-L transition H-mode plasma was
     taken into account [897]. »
   - **p. 90, § 7.8** : « While proximity to H-L back-transition is often expressed as a ratio of discharge power to a Pth
     scaling, this is not quantified well in most experiments. Indeed a significant hysteresis has been observed in a
     number of devices, with Pth,H−L < Pth,L−H for example. »
   - La liste des expériences conjointes ITPA (fin de l'article) porte un sujet « Power ratio—Hysteresis and access to
     H mode with H ∼ 1 » : la question est ouverte au niveau international.
4. **Delabie et al. 2026**, NF 66 036016, https://doi.org/10.1088/1741-4326/ae39f2 (loi de seuil des parois
   métalliques utilisée en A-12e/f) : le mot « hysteresis » n'apparaît pas dans le texte extrait ; l'article ne traite
   que l'aller L → H.

## Réponse
- **Aucune valeur chiffrée de P_HL/P_LH sur paroi métallique** dans les sources ouvertes accessibles ; la revue ITPA
  2025 (p. 90) dit que ce rapport est « not quantified well in most experiments ».
- **JET-ILW** (la machine à paroi métallique la plus proche de SPARC par la paroi Be/W) : hystérésis « not observed, or
  at least very weak », dans la convention P_net et à densité donnée, c'est-à-dire P_HL/P_LH proche de 1, **au-dessus
  des 0,73 requis**. C'est la seule source primaire métallique qui parle de la question dans la convention de SPARC.
- **ASDEX Upgrade** : une hystérésis à densité fixe existe (Plank 2023, p. 10), de taille non publiée dans l'accès ouvert.
- DIII-D (paroi carbone, A-12g) reste la seule mesure chiffrée : 0,35-0,70.

## Conclusion (provisoire)
Réponse à la question du DESK : **non démontré, et contredit sur JET-ILW**. Sur paroi métallique, aucune mesure ouverte
ne donne P_HL/P_LH ≤ 0,73 ; la seule source primaire dans la bonne convention (JET-ILW) décrit une hystérésis absente ou
très faible. Le maintien de la H-mode nominale de SPARC à 11 MW d'ICRF ne peut donc pas s'appuyer sur l'hystérésis :
la borne **17-19 MW** sans hystérésis (A-12f, TORAX : 19 MW tient, 17 MW perd la H-mode) devient la valeur de travail
du projet, et non plus seulement la borne prudente. Réserves : (a) Huber 2017 ne chiffre pas « very weak » ; (b) elle
porte sur une configuration JET (2,0 MA / 2,4 T, cible verticale) loin de SPARC en champ et en densité ; (c) le bilan
de puissance de TORAX (rayonnement de cœur 36 % de P_loss, A-12e) fixe les 0,73 ; (d) SPARC dispose de 25 MW d'ICRF
installés (A-12d), donc 17-19 MW reste dans l'enveloppe de la machine.

Pas de PR : cela confirme le sens déjà annoncé par A-12g (« 17-19 MW reste la borne prudente ») sans désaccord nouveau
avec une publication ; le point nominal publié de SPARC (Creely 2020, A-12) n'est pas contredit par une mesure, il
repose sur un bilan de puissance différent (A-12c : 0,91 du seuil dans le bilan de Creely contre 0,75 dans TORAX).

## Ce qui reste ouvert
Lire Ryter 2013 (AUG, chiffres de l'hystérésis à densité fixe), Delabie EPS 2013/2014 (JET-ILW) et C-Mod dès qu'un des
domaines refusés est autorisé (`docs/domaines_a_autoriser.md`, entrée du 26/12/2026, inchangée).
