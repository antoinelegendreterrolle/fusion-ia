# A-06d — Origine publiée de τα/τE min = 5 et de f_He max = 0,10

Lu le 2027-01-02 (exécution de 00:15). Citations recopiées depuis le texte extrait des PDF
(`pdftotext`) ; empreintes SHA-256 des fichiers lus en fin de note.

## 1. Règle de conception ITER : τHe*/τE = 5 et f_He ≈ 3 %

**ITER, Plant Description Document, chapitre 4 « Plasma Performance Assessment »**, G A0 FDR 1
00-07-13 R1.0 (rapport de conception finale, 2000),
<https://www.fusion.qst.go.jp/ITER/FDR/PDD/PDD_4_Physics.pdf>.

- Chapitre 4 p. 9, tableau 4.3.1-1 « Parameters of ITER Inductive Operation Scenarios », pour les
  deux scénarios inductifs Q = 10 : « τHe */τE 5 5 » et « fHe,axis / ave (%) 4.3/3.2 4.4/3.2 ».
- Chapitre 4 p. 20, légende de la figure 4.4.1-7 : « IP = 17 MA, <ne > = 1.1×10^20/m3
  (<n e >/nG = 0.81) and τHe*/τE = 5. a) Q = 45, b) Q = ∞ », puis : « Since the pumping rate can
  be increased up to 400 Pa m3s-1 for a short period, operation with τHe */τE < 5 could be even
  more likely. [...] The ignition operation continues in steady state when τHe */τE = 4. It is
  seen that the transient ignition experiment can be performed even for lower pumping efficiency
  (τHe */τE = 7). »

**Lecture** : la valeur 5 par défaut de la contrainte 62 de PROCESS v3.4.2 est la règle de
conception d'ITER. Elle donne f_He moyen 3,2 % à ITER, loin de la borne 0,10. Convention :
τHe* est le temps de vie effectif de l'hélium, recyclage compris. PROCESS calcule
`t_alpha_confinement = nd_plasma_alphas_thermal_vol_avg / fusden_alpha_total`, soit le stock
d'hélium thermique divisé par sa source (lu dans le code par la contre-expertise de la PR #10,
JOURNAL 2027-01-01 05:05). Les deux quantités ont la même définition globale (stock / source en
régime stationnaire), donc les chiffres sont comparables (**provisoire** : le recyclage n'est
pas représenté explicitement dans PROCESS).

## 2. Borne f_He < 10 % : un seuil de modélisation, pas une limite mesurée

**D. J. Campbell et al. (ITER Physics Expert Groups), « ITER Physics Basis and Physics Rules »**,
article ITER/1, 17e conférence AIEA sur l'énergie de fusion (Yokohama, 1998),
<https://www-pub.iaea.org/MTCD/Publications/PDF/csp_001c/pdf/iter_1.pdf>, p. 6 :

> « Experiments in DIII-D have demonstrated that in ELMy H-modes helium can be exhausted at a rate
> which satisfies the constraint τ*He / τE ≤ 15 (see [2]) [...]. Moreover, studies in ASDEX Upgrade
> and in the W-shaped divertor in JT-60U have shown that τ*He / τE ~ 5 − 10 can be attained in
> ELMy H-modes (eg [10]), supporting modelling predictions that the helium concentration can be
> maintained below 10% in an ignited plasma. »

**Lecture** : 10 % est le niveau sous lequel les modèles d'ITER maintiennent l'hélium avec
τHe*/τE de 5 à 10. La source ne donne pas 10 % comme une limite au-delà de laquelle le plasma
cesse de fonctionner (la dilution, elle, est déjà calculée par PROCESS). La borne 0,10 de la base
(`boundu(109)`, fichier d'exemple UKAEA) est donc une **hypothèse de conception**, comme le
laissait penser la contre-expertise de la PR #10. Une valeur de 0,15 n'est soutenue par aucune
source lue. Une valeur de 0,05 correspondrait à l'ordre de grandeur d'ITER (3,2 % moyen,
tableau 4.3.1-1 ci-dessus). La grille de la campagne 093 couvre ces deux cas.

## 3. Ordre de grandeur à fort champ (préprint, non relu par des pairs)

**I. Voitsekhovitch et al., « Particle and thermal transport in JET Helium and Hydrogen-Helium
H-mode plasmas »**, préprint UKAEA-CCFE-PR(25)339 (« submitted for publication »),
<https://scientific-publications.ukaea.uk/wp-content/uploads/UKAEA-CCFE-PR25339.PDF>, p. 14 :
simulation ASTRA de la phase de combustion d'ARC (B = 9,2 T) avec le transport d'hélium validé
sur JET : « A relatively low He ash concentration (NHe/Ne = 0.006 [...]) producing a small impact
on the fusion power (Pfus = 505 MW in this case and 515 MW in the absence of the He ash) », mais
« the He concentration strongly increases with the reduction of the He pedestal diffusion
coefficient below 0.05 m2/s ».

**Lecture** : avec un transport d'hélium tiré de JET, la fraction d'hélium d'une machine à fort
champ peut être 15 fois plus faible que 0,10. Ce n'est pas une source pour τα/τE (le préprint
ne le donne pas) et le résultat dépend d'un coefficient de bord mal connu : il montre seulement
que la règle « τα/τE = 5 » n'est pas une loi physique mais une hypothèse prudente. **Provisoire.**

## Conséquence pour A-06d

Les deux nombres qui font apparaître le verrou « cendres d'hélium » à 700 MWe (PR #10, campagne
090) sont des règles de conception d'ITER (5) et un seuil de modélisation (0,10), et non des
limites mesurées. La campagne 093 chiffre la sensibilité à ces deux choix ; l'analyse dira si le
verrou tient pour toute valeur défendable (f_He max 0,05 à 0,10, τα/τE 4 à 7 d'après les sources
ci-dessus).

## Empreintes des fichiers lus

```
9d0f6c5a1b26c1d94e776517c4d80591c3e5cb100374dae779723df1afc1b24a  iter_1.pdf
7f56e73f1428775d12c78d434015a8df84a79dbf4dcec2d192d4cd9fcd5369a9  PDD_4_Physics.pdf
```
Non lus : fire.pppl.gov (tunnel 502), conferences.iaea.org (403), scipub.euro-fusion.org (déjà
listé dans `docs/domaines_a_autoriser.md`).
