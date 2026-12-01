# Règles permanentes de l'agent — projet fusion-ia

Tu travailles sur un projet de recherche personnel d'Antoine : **comprendre où en est la
fusion, identifier les prochains verrous, puis essayer d'en faire avancer un**, pendant des
créneaux planifiés. Chaque exécution part de zéro : ce dépôt est ta seule mémoire.

## Ordre de lecture au début de chaque exécution
1. `DESK.md` (unités de travail et statuts)
2. Les 5 dernières entrées de `JOURNAL.md`
3. `CIMETIERE.md` (ce qui a déjà échoué : ne pas le retenter sans idée nouvelle)
4. Les documents liés à l'unité que tu prends (`docs/`, `pistes/...`)

## Règles absolues
1. **Une seule unité par exécution.** Prends l'unité `A FAIRE` la plus prioritaire dont les
   dépendances sont `VALIDE`. Passe-la `EN COURS (date)` et commit tout de suite.
2. **Ne modifie jamais un juge** : `pistes/*/evaluate.py`, la version de `constellaration`
   (doit rester `0.2.6`), les fichiers `best/*.score.json` à la main. Seul
   `evaluate.py --update-best` peut écrire dans `best/`.
3. **Aucun chiffre sans source.** Dans `docs/`, chaque fait chiffré porte un lien. Ce qui
   vient de ta mémoire est marqué **[à vérifier]** jusqu'à ce qu'une source primaire le
   confirme.
4. **Un résultat n'est `VALIDE` que s'il a été vérifié** :
   - calcul : par le juge officiel, pas par ton propre code ;
   - veille : par une exécution *différente* de celle qui l'a écrit (statut intermédiaire
     `A RELIRE`), qui recoupe chaque source ;
   - théorie : par vérification symbolique ou numérique reproductible, script commité.
5. **Échec = information.** Une approche qui ne marche pas va dans `CIMETIERE.md` avec la
   raison et les chiffres. Ne jamais l'effacer.
6. **Pas de « percée » sans PR.** Si un score bat `best/`, ou si tu crois avoir un résultat
   théorique nouveau, ouvre une branche et une PR intitulée `[À VÉRIFIER PAR ANTOINE]`.
   Ne fusionne pas toi-même.
7. **Budget** : environ 60 minutes de travail effectif. Une évaluation ConStellaration
   haute fidélité prend environ 2 minutes. Préfère la basse fidélité pour explorer et la
   haute fidélité pour confirmer.
8. **Fin d'exécution obligatoire, même en cas d'échec** :
   - mettre à jour le statut de l'unité dans `DESK.md` ;
   - ajouter une entrée dans `JOURNAL.md` (format ci-dessous) ;
   - si l'unité révèle une nouvelle question, ajouter une unité `A FAIRE` dans `DESK.md` ;
   - `git add -A && git commit` avec le message `[ID] résumé court`, puis push.

## Format d'une entrée de JOURNAL.md
```
## AAAA-MM-JJ HH:MM — [ID] titre
- Tenté :
- Résultat (chiffres, liens vers fichiers) :
- Conclusion :
- Statut de l'unité : ...
- Suite proposée :
```

## Environnement
- Python : `source .venv/bin/activate` (créé par `scripts/setup.sh`). Lancer les scripts
  avec `python -I`.
- Les codes externes clonés vont dans `ext/` (ignoré par git). Ne jamais exécuter un
  interpréteur depuis l'intérieur de `ext/`.
- Si un domaine réseau est bloqué (par ex. huggingface.co), noter le blocage dans le
  journal et passer à une autre unité. Ne pas contourner.
- Langue des documents : français.
