# fusion-ia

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

## Mise en route
1. **Créer un dépôt GitHub privé** et pousser ce dossier :
   ```
   git remote add origin git@github.com:<moi>/fusion-ia.git
   git push -u origin main
   ```
2. **Tester localement** (ou sur le VPS) : `bash scripts/setup.sh`, puis une campagne à la main :
   ```
   source .venv-process/bin/activate
   python -I pistes/tokamak/campagne.py pistes/tokamak/campagnes/001_continuation_puissance
   ```
   puis
   `claude -p "$(sed -n '/^---$/,$p' PROMPT_PLANIFIE.md)"` pour une exécution à la main.
3. **Planifier**, au choix :
   - *Tâche planifiée cloud* : claude.ai/code/routines (ou `/schedule` dans le CLI), dépôt
     `fusion-ia`, prompt de `PROMPT_PLANIFIE.md`. Intervalle minimum : 1 h. Il faut que
     l'environnement cloud autorise PyPI et GitHub (et `apt` et huggingface.co pour la piste B).
     Le cloud convient pour la veille ; pour les campagnes, le VPS donne plus de cœurs.
   - *Cron sur le VPS* (plus de puissance de calcul et de contrôle), par exemple :
     ```
     15 1,3,5 * * * cd ~/fusion-ia && git pull -q && claude -p "$(sed -n '/^---$/,$p' PROMPT_PLANIFIE.md)" --permission-mode acceptEdits >> ~/fusion-ia.log 2>&1
     ```
     Autoriser au préalable les commandes nécessaires (git, python, bash scripts/setup.sh,
     WebSearch/WebFetch) dans `.claude/settings.json`, plutôt que de tout désactiver. Je
     conseille aussi d'interdire l'édition de `pistes/*/evaluate.py` et de `pistes/*/best/`.
     Ce fichier n'est volontairement pas fourni : c'est à moi de choisir ce que l'agent a le
     droit de faire sans demander.
4. **Quotas** : la fenêtre de 5 h se renouvelle, mais le plafond hebdomadaire est partagé
   avec mon usage normal de Claude. Commencer avec 2 ou 3 exécutions par nuit, et surveiller `/usage`.

## Ma routine de relecture (10 min, 2 fois par semaine)
- Lire les nouvelles entrées du JOURNAL.
- Relire et fusionner (ou refuser) les PR `[À VÉRIFIER PAR ANTOINE]`.
- Trancher les unités `D-*`, réordonner les priorités du DESK si besoin.
