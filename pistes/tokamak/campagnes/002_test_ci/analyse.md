# Analyse — campagne 002_test_ci (S-01)

Question : la chaîne GitHub Actions donne-t-elle les mêmes résultats que le serveur de création ?
Source : `resultats.csv` de cette campagne et de `001_continuation_puissance`.

- `ref` : faisable = True, R0 = 8.000000000171037 m, Pfus = 2063.9821044457 MW (ligne `ref`).
- `p450` (continuation depuis `ref`) : faisable = True, R0 = 8.04096 m, Pfus = 2274.10 MW, Pnet = 450.0000001 MW.
- Comparaison `002/ref` et `001/p400` : R0 identique (8.000000000171037 des deux côtés, écart 0) ;
  Pfus 2063.9821044457 contre 2063.9821046397 MW, écart relatif ≈ 1e-10 (≪ 0,1 %).
- Cohérence avec la tendance de 001 : R0 passe de 8,000 (400 MWe) à 8,041 (450 MWe) puis 8,159 (500 MWe, `001/p500`).
- Pas d'`ECHEC_CI.md`. Durée GitHub : 100,2 s pour `ref`, 21,2 s pour `p450`.

Conclusion : les critères de S-01 sont remplis ; la chaîne GitHub Actions reproduit le serveur de création.
