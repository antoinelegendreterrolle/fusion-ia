# Verrous — 004_sparc_eval

_A-02. Question : la chaîne PROCESS v3.4.2 en mode évaluation, alimentée par les paramètres publiés de SPARC (Creely 2020 : R0 1,85 m, a 0,57 m, B0 12,2 T, κ 1,97, δ 0,54, H98y2 = 1, ne 3,1e20 m-3, chauffage 11,1 MW), retrouve-t-elle Pfus ≈ 140 MW et Q ≈ 11 (écart ≤ 15 %) ? Balayage de q95 pour caler Ip sur 8,7 MA, puis sensibilités : profil de densité (alphan), pic de température (alphat), hfact. (q95 = 3,4 fixé pour les sensibilités ; H = 0,7 : la publication affirme Q > 2.) [Relance du 2026-12-04 après correction de sparc_IN.DAT : la 1re exécution a échoué 10/10 en erreur d'entrée (voir historique_echec_1/ et le CIMETIÈRE) ; ajout de q95 = 3,44 qui doit donner Ip ≈ 8,7 MA.]_

Configurations : 11 · faisables : 9 · saturée : marge normalisée < 0.001 · proche : < 0.02

| Contrainte | Saturée (nb configs) | Proche (nb configs) | Part saturée |
|---|---|---|---|

## Configurations sans solution faisable

- alphan_0_8
- q95_3_8
