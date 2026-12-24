# Analyse — campagne 061 : SPARC aux piquages publiés, balayage de hfact (A-02e)

**Provisoire** (règle 3 : chaîne PROCESS v3.4.2 ; SPARC reproduit avec réserve, voir A-02c).
Chiffres : `resultats.csv` ; interpolations : `verif_061.py` (sortie `verif_061.txt`, `python -I verif_061.py`).

## Question
A-02d prédit à la main (`../../calculs/a02d_convention_popcon/conventions_q.txt`) qu'en convention 0D cohérente
(W intégré sur les profils, densité ligne dans IPB98, comme PROCESS), le point publié de SPARC
(Creely 2020, [doi:10.1017/S0022377820001257](https://doi.org/10.1017/S0022377820001257) : Pfus 140 MW, Q 11)
demande H98 1,082 (αn 0,33) et 1,057 (αn 0,43). À quel hfact PROCESS redonne-t-il Pfus 140 MW et Q 11,
et l'écart à la prédiction est-il < 0,02 ?

## 1. Contrôles
- 13/18 configurations faisables. Les contrôles hfact 1,00 redonnent 057 au bit près : `an33_h1000` Pfus
  112,9924 MW = `057/an33_q3_44` ; `an43_h1000` 120,8179 MW = `057/an43_q3_44`.
- Les 5 échecs (`an33_h1125`, `an33_h1150`, `an43_h1100`, `an43_h1125`, `an43_h1150`) sont tous un
  `ZeroDivisionError: c_hcd_driven / p_hcd_injected` (`resultats.jsonl`) : le bootstrap atteint la fraction non
  inductive imposée (fBS 0,1960 à `an33_h1100`, 0,1983 à `an43_h1075`, derniers points faisables ; fni 0,2), la CD
  tombe à 0. Même mécanisme que `CIMETIERE.md` (2026-12-06, 2026-12-22). Ce n'est pas une infaisabilité physique
  (règle 4) : les variantes fni 0,25 convergent (`an43_h1100_fni25`, `an43_h1150_fni25`, `an33_h1150_fni25`), mais
  ajoutent de la CD (`an33_h1100_fni25` : Pinj 13,187 contre 11,049 MW, Pfus +7,08 % par rapport à `an33_h1100`),
  donc ne servent pas au calage. **Les croisements cherchés sont tous dans la plage faisable à fni 0,2** : les
  échecs ne changent pas la réponse.

## 2. Résultat : hfact qui redonne le point publié

| αn | hfact pour Pfus 140 MW | hfact pour Q 11 | prédit (A-02d) | écart (Pfus / Q) |
|---|---|---|---|---|
| 0,33 | 1,0657 (entre 1,050 : 133,30 MW et 1,075 : 143,94 MW) | 1,0678 (Q 10,158 → 11,339) | 1,082 | −0,0163 / −0,0142 |
| 0,43 | 1,0416 (entre 1,025 : 132,18 MW et 1,050 : 143,99 MW) | 1,0426 (Q 10,083 → 11,388) | 1,057 | −0,0154 / −0,0144 |

- **Critère de A-02e tenu** : écart à la prédiction < 0,02 dans les 4 cas (−0,0142 à −0,0163).
- Pfus 140 MW et Q 11 sont retrouvés **ensemble** au même hfact (à 0,002 près) : au croisement Pfus 140 MW,
  Q 10,901 (αn 0,33) et 10,947 (αn 0,43), contre 10,94 publié (Q PROCESS = Pfus / (Pinj + Pohm)).
- Chauffage au croisement : Pinj + Pohm 12,853 MW (αn 0,33) et 12,801 MW (αn 0,43), contre 11,1 + 1,7 = 12,8 MW
  fixés dans la prédiction (P_RF publié 11,1 MW) : la comparaison se fait bien à chauffage égal (±0,5 %).
- ⟨Te⟩ au croisement : 7,176 keV (αn 0,33) et 6,806 keV (αn 0,43), contre 7,300 et 6,920 prédits (−1,69 % et −1,64 %).
- Sensibilité : Pfus varie comme hfact^3,3 (αn 0,33, de 112,99 à 154,82 MW entre hfact 1,00 et 1,10) et hfact^3,5
  (αn 0,43, de 120,82 à 156,15 MW entre 1,00 et 1,075).

## 3. D'où vient l'écart de 0,015
Le modèle à la main de A-02d sous-estime Q PROCESS de 5,6 % (αn 0,33) et 6,4 % (αn 0,43) à hfact 1
(`../../calculs/a02d_convention_popcon/README.md`, contrôle contre 057). Avec les exposants ci-dessus, ce biais
seul décale le hfact prédit vers 1,0633 et 1,0375 (`verif_061.txt`, dernière partie), à 0,0024 et 0,0041 des
valeurs trouvées. L'écart résiduel est donc le biais connu du modèle à la main, pas un effet nouveau.

## 4. Conclusion (provisoire)
- PROCESS confirme la prédiction de A-02d : en convention cohérente, **le point publié de SPARC demande hfact
  1,042-1,068** dans PROCESS aux piquages publiés (un seul αn, 0,33-0,43), et non 1,00.
- La valeur 1,100 de A-02d (PR #5) suppose des piquages différents pour ne (1,43) et ni (1,33), que PROCESS ne
  sait pas représenter (un seul profil de densité, cf. 060) : elle n'est **pas** testée ici ; 061 l'encadre par
  1,042 (les deux à 1,43) et 1,068 (les deux à 1,33). Le modèle à la main, corrigé de son biais, donnerait
  ≈ 1,100 × (1 − 0,06)^(1/3,4) ≈ 1,08 [estimation, non calculée par PROCESS].
- Conséquence pour A-02 : l'« accord par compensation » (A-02c) se lit maintenant ainsi : aux piquages publiés, le
  déficit de Pfus de PROCESS à hfact 1 (−19,3 % et −13,7 % : 112,99 et 120,82 MW contre 140) correspond à
  ≈ 4-7 % de confinement, qui est l'écart de convention de W chiffré par A-02d. Rien de surprenant par rapport à
  la PR #5 (ouverte) : pas de nouvelle PR.

## 5. Limites
- Interpolation linéaire entre deux points espacés de 0,025 (Pfus quasi linéaire localement : pas de 9,97 à
  12,16 MW par point).
- rr 1,0 (rayonnement de cœur non soustrait) comme 057 ; q95 3,44 (calage d'Ip) ; fni 0,2.
