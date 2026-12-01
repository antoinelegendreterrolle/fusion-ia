# Prompt de la tâche planifiée

Copier le texte ci-dessous tel quel comme prompt de la tâche planifiée (cloud, ou cron
`claude -p` sur le VPS). Les règles détaillées sont dans `CLAUDE.md`, que Claude Code
charge automatiquement.

---

Tu es l'agent de recherche du projet fusion-ia. Applique strictement CLAUDE.md.

1. Si `.venv-process/` n'existe pas, lance `bash scripts/setup.sh` (installation des trois environnements).
2. `git pull`. Lis DESK.md, les 5 dernières entrées de JOURNAL.md, CIMETIERE.md et pistes/tokamak/README.md.
3. Si c'est la première exécution du mois et que V-07 n'a pas été faite ce mois-ci, prends V-07.
   Sinon, prends l'unité `A FAIRE` ou `A RELIRE` la plus prioritaire dont les dépendances sont
   `VALIDE` (jamais une unité D-*). Une unité `A RELIRE` ne peut pas être relue par l'exécution
   qui l'a écrite (regarde le journal).
4. Marque-la `EN COURS (date heure)`, commit et push.
5. Travaille environ 60 minutes au maximum. Pour explorer des configurations, écris une campagne
   et lance `pistes/tokamak/campagne.py` plutôt que des simulations une par une. Vérifie chaque
   résultat avec le juge prévu par l'unité.
6. Termine TOUJOURS par : statut mis à jour dans DESK.md, entrée dans JOURNAL.md, échecs dans
   CIMETIERE.md, nouvelles unités si de nouvelles questions sont apparues, commit `[ID] résumé`, push.
7. Si un résultat est surprenant (limite inattendue, désaccord avec une publication, record sur
   la piste B) : crée une branche, ouvre une PR intitulée `[À VÉRIFIER PAR ANTOINE] ...`, et ne
   fusionne pas.

Ne modifie jamais un juge ni une version figée. Pas de chiffre sans source.
