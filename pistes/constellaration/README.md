# Piste B (secondaire) — Optimisation de stellarators (ConStellaration)

## Le problème
Trouver des formes de plasma (frontières décrites par des coefficients de Fourier
`r_cos`, `z_sin`) qui respectent des contraintes physiques et maximisent un objectif.
Benchmark de Proxima Fusion et Hugging Face (NeurIPS 2025), avec 3 problèmes :

| Problème | Contraintes | Objectif | Score |
|---|---|---|---|
| `geometrical` | rapport d'aspect ≤ 4, triangularité moyenne ≤ −0,5, \|iota bord\|/nfp ≥ 0,3 | minimiser l'élongation max | 1 − (élong. − 1)/9 si faisable, sinon 0 |
| `simple_to_build` | aspect ≤ 10, \|iota\|/nfp ≥ 0,25, log10(QI) ≤ −4, miroir ≤ 0,2, élong. ≤ 5 | maximiser L∇B (gradient de champ normalisé, bobines plus simples) | L∇B/20 si faisable |
| `mhd_stable` (multi-objectif, liste de frontières) | \|iota\|/nfp ≥ 0,25, log10(QI) ≤ −3,5, miroir ≤ 0,25, compression de flux ≤ 0,9, puits de vide ≥ 0 | front de Pareto (L∇B max, aspect min) | hypervolume (point de référence (1, 20)) |

« Faisable » : chaque violation de contrainte normalisée est ≤ 1 %.
Définitions exactes : `src/constellaration/problems.py` au tag `v0.2.6`.

## Le juge
```
source .venv/bin/activate
python -I pistes/constellaration/evaluate.py geometrical exemples/boundary_exemple.json
```
- Vérifie que `constellaration==0.2.6` est installé (version du leaderboard).
- Ajoute une ligne à `results/evaluations.jsonl`.
- Avec `--update-best`, copie la solution dans `best/` uniquement si elle bat le record.
- Durée mesurée : environ 2 min par frontière en haute fidélité (122 s et 102 s le 29/11/2026).

## Organisation
- `approches/<nom>/` : une approche = un dossier avec `run.py`, un `NOTES.md` (idée, réglages,
  résultats) et ses sorties.
- `best/` : records (écrits seulement par evaluate.py).
- `exemples/` : fichiers d'exemple officiels (format seulement, non faisables).
- `ETAT_DU_CLASSEMENT.md` : scores de référence publics (unité B-02).

## Idées d'approches (à détailler dans le DESK après B-01)
1. Reproduire les baselines officielles (scipy/COBYQA, Lagrangien augmenté).
2. Démarrage à chaud depuis les frontières faisables du jeu de données de 160 000 frontières.
3. Basse fidélité pour explorer, haute fidélité pour confirmer.
4. Continuation en nombre de modes de Fourier (2 → 4 → 6).
5. Pour mhd_stable : construire le front de Pareto par balayage de contraintes sur l'aspect.
