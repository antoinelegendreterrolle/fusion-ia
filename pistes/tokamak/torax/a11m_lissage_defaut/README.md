# A-11m — Lissage de la densité par défaut dans la passerelle PROCESS → TORAX

**Statut** : VALIDE (2026-12-26).

**Changement** : `../a11_passerelle/passerelle.py`, `construire(..., lissage_rho_a=0.75)` ; détail dans
`../a11_passerelle/README.md` (section « lissage par défaut »). Scripts historiques `a11i`-`a11l` : ancienne forme
explicite (`lissage_rho_a=None`).

**Contrôles** (`cas_m.py`, copie de `../a11l_coherence_lissee/cas_l.py` sans `--rho_a` ; `compare.py` → `compare.txt`) :
- `m_c077` (043) à αn 0,5 : identique au bit près à A-11k lissé ρ_a 0,75 (Pfus 1634,615051309657 MW, H98
  0,682113340288809, profils finaux T_e, T_i, q identiques) ; densité prescrite identique.
- `m_c077` à αn 1,0 : densité prescrite et configuration TORAX identiques à A-11h, lissage non appliqué
  (`densite_lissee_rho_a` None) ; Pfus 1700,9109716921537 MW contre 1700,910971692107 dans le fichier commité de
  A-11h (2,7e-14 ; Te0 2,4e-13). Le script de A-11h relancé sans changement dans la même session redonne
  exactement 1700,9109716921537 : l'écart est un bruit flottant entre sessions, pas le changement de code.

Calculs locaux : 3 (2 contrôles + A-11h relancé), 100 s simulées chacun, ≈ 15-25 s de calcul.
