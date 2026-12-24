# A-11l — H de cohérence 0D/1,5D par piquage de densité, sur les optima réoptimisés de 062 (provisoire)

**Question** : le H ≈ 0,77 de cohérence (A-11h : 0,7690) tient-il à ±0,03 de αn 0,5 à 1,5 une fois l'artefact de bord
retiré (densité lissée depuis ρ_a 0,75, A-11k) et PROCESS réoptimisé au même αn (campagne 062) ? Où est le seuil en ρ_a ?

**Méthode** : `cas_l.py` = copie de `../a11k_lissage/cas_k.py` (seuls changements : import de `lissage` depuis
`../a11k_lissage`, sorties ici). 3 calculs TORAX 2.0.0 (dents de scie, rayonnement piloté, f_imp calculée par point comme
dans A-11h : 0,349 / 0,348), 100 s simulées :
```
python -I cas_l.py --campagne 062_piquage_coherence --nom an05_c077 --alphan 0.5 --rho_a 0.75
python -I cas_l.py --campagne 062_piquage_coherence --nom an15_c077 --alphan 1.5
python -I cas_l.py --campagne 062_piquage_coherence --nom an05_c077 --alphan 0.5 --rho_a 0.80
python -I tableau.py   # → tableau.md
```
H de cohérence = 0,7690 − Δ/(−2,330), Δ = ln(écart TORAX/PROCESS au même αn) − ln(écart à αn 1,0), pente de A-11h.

**Résultats** (`tableau.md`) :
- αn 1,5 (`an15_c077`) : Pfus TORAX 1757,5 MW, PROCESS 1705,3 MW, écart +3,06 % → **H 0,7834 (+0,014)**.
- αn 0,5 lissé ρ_a 0,75 (`an05_c077`) : 1681,2 contre 1707,7 MW, −1,55 % → **H 0,7637 (−0,005)**.
- αn 0,5 lissé ρ_a 0,80 : 993,7 MW, H98 0,599, état bas → **seuil en ρ_a entre 0,75 et 0,80** sur ce point (A-11k :
  0,85 déjà dans l'état bas).
- Machine cohérente : coût 780,2 / 770,3 / 752,1 mUSD/kWh (1990) à αn 0,5 / 1,0 / 1,5.

**Conclusion (provisoire)** : le H de cohérence tient à ±0,015 (0,764-0,783) de αn 0,5 à 1,5 : réponse « oui » au critère
±0,03 de l'unité, et « non » (< 0,02) à la question de A-11i, ce qui corrige la première estimation faite sur la
géométrie de `m_c077` (0,752-0,802, `../../campagnes/062_piquage_coherence/analyse.md` § 6). La différence vient surtout
de la densité moyenne réoptimisée par PROCESS (+1,6 % / −1,1 %), transmise à TORAX.

**Limites** : αn 0,75 non recalculé sur son optimum ; pente de A-11h supposée indépendante de αn ; le lissage depuis
ρ_a 0,75 est un choix de passerelle (le seuil 0,75-0,80 montre que le résultat en dépend : avec un raccord plus étroit,
TORAX retombe dans l'état bas).
