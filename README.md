# fusion-ia

**📊 Tableau de bord : https://antoinelegendreterrolle.github.io/fusion-ia/** (mis à jour automatiquement)

Projet personnel : utiliser des créneaux inutilisés de mes abonnements IA pour
**comprendre où en est la fusion et quels sont ses prochains verrous, en simulant un tokamak
par couches** (code système 0D, puis transport 1,5D, puis zooms) et en laissant des agents
explorer automatiquement des centaines de configurations. Les verrous se lisent dans les
limites qui saturent. Même discipline que pequalnp.com : des unités de travail, des juges et
des échecs conservés.

## Le principe
Un agent (Claude Code) est lancé à heures fixes. À chaque exécution, il :
1. lit la mémoire du projet (`DESK.md`, `JOURNAL.md`, `CIMETIERE.md`) ;
2. prend **une** unité de travail ;
3. la traite, en confiant les calculs en lot au moteur de campagnes (aucun token consommé
   par simulation), puis la fait vérifier par un juge (reproduction d'une machine publiée,
   benchmark officiel, ou relecture des sources par une autre exécution) ;
4. consigne le résultat, commit et push.

Toute « percée » passe par une PR que je relis moi-même.

## Arborescence
| Fichier | Rôle |
|---|---|
| `CLAUDE.md` | Règles permanentes de l'agent (chargées automatiquement par Claude Code) |
| `PROMPT_PLANIFIE.md` | Prompt à coller dans la tâche planifiée |
| `DESK.md` | Unités de travail, priorités, statuts, critères de validation |
| `JOURNAL.md` | Une entrée par exécution |
| `CIMETIERE.md` | Approches écartées et pourquoi |
| `docs/ETAT_DE_L_ART.md` | Où en est la fusion (novembre 2026) |
| `docs/VERROUS.md` | Les 10 verrous, notés par criticité et par attaquabilité |
| `docs/SOURCES.md` | Bibliographie |
| `pistes/tokamak/` | **Piste A (principale)** : tokamak numérique, moteur de campagnes PROCESS, première campagne |
| `pistes/constellaration/` | Piste B (secondaire) : optimisation de stellarators, juge déjà branché |
| `scripts/setup.sh` | Installation (PROCESS v3.4.2, TORAX 2.0.0, constellaration 0.2.6) |
| `.github/workflows/campagnes.yml` | Calcul automatique des campagnes poussées sur `main` |
| `SETUP.md` | Guide de mise en place |

## Mise en route
Tout est décrit pas à pas dans **[SETUP.md](SETUP.md)** : dépôt public GitHub, GitHub Actions
pour les calculs (gratuit, 4 cœurs, sans IA), tâche planifiée Claude dans le cloud pour la
réflexion et l'analyse.

Pour tester en local (facultatif) :
```
bash scripts/setup.sh process
source .venv-process/bin/activate
python -I pistes/tokamak/campagne.py pistes/tokamak/campagnes/002_test_ci --workers 2
```

## Ma routine de relecture (10 min, 2 fois par semaine)
- Lire les nouvelles entrées du JOURNAL.
- Relire et fusionner (ou refuser) les PR `[À VÉRIFIER PAR ANTOINE]`.
- Trancher les unités `D-*`, réordonner les priorités du DESK si besoin.
