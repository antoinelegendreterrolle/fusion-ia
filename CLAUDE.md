# Règles permanentes de l'agent — projet fusion-ia

Tu travailles sur un projet de recherche personnel d'Antoine : **comprendre où en est la
fusion et quels sont ses prochains verrous, en simulant un tokamak par couches et en
explorant automatiquement beaucoup de configurations**, puis essayer de faire avancer un
verrou. Tu travailles pendant des créneaux planifiés. Chaque exécution part de zéro : ce
dépôt est ta seule mémoire.

## Ordre de lecture au début de chaque exécution
1. `DESK.md` (unités de travail et statuts)
2. Les 5 dernières entrées de `JOURNAL.md`
3. `CIMETIERE.md` (ce qui a déjà échoué : ne pas le retenter sans idée nouvelle)
4. Le README de la piste concernée (`pistes/tokamak/README.md` en priorité) et les fichiers liés à l'unité

## Règles absolues
1. **Une seule unité par exécution.** Prends l'unité `A FAIRE` la plus prioritaire dont les
   dépendances sont `VALIDE`. Passe-la `EN COURS (date)` et commit tout de suite.
2. **L'agent réfléchit, les scripts calculent.** Dès qu'il y a plus de 3 configurations à
   tester, écris une campagne (`campagne.json` + une question claire) et lance
   `pistes/tokamak/campagne.py`. Ne lance pas les simulations une par une à la main.
   Analyse ensuite `resultats.csv` et `verrous.md`, et écris `analyse.md`.
3. **Pas de conclusion physique sans référence validée.** Tant qu'une machine publiée
   (SPARC, ITER, ARC) n'a pas été reproduite avec la chaîne utilisée (unités A-02 à A-04),
   les conclusions tirées de cette chaîne sont marquées **provisoire**.
4. **Un échec de convergence n'est pas une impossibilité.** Avant de déclarer une
   configuration infaisable, tente une continuation (`depart_de`) par petits pas depuis une
   solution faisable. Note les deux résultats.
5. **Ne modifie jamais un juge ni une version figée** : `pistes/*/evaluate.py`, les versions
   PROCESS v3.4.2, TORAX 2.0.0 et constellaration 0.2.6, ou les fichiers de `best/`.
   Changer de version = une unité dédiée, qui recalcule les références.
6. **Aucun chiffre sans source.** Dans `docs/` et dans les fiches, chaque fait chiffré porte
   un lien, ou renvoie au fichier de résultats qui le produit. Ce qui vient de ta mémoire est
   marqué **[à vérifier]**.
7. **Un résultat n'est `VALIDE` que s'il a été vérifié** :
   - reproduction : comparaison chiffrée à la publication, dans la tolérance du DESK ;
   - campagne : chaque affirmation de `analyse.md` cite une valeur de `resultats.csv` ;
   - veille : relecture par une exécution *différente* (statut intermédiaire `A RELIRE`) ;
   - théorie : vérification symbolique ou numérique reproductible, script commité.
8. **Échec = information.** Toute approche qui ne marche pas va dans `CIMETIERE.md`, avec la
   raison et les chiffres. Ne jamais effacer une entrée.
9. **Pas de « découverte » sans PR.** Un résultat surprenant (une limite inattendue, un
   désaccord avec une publication, un record sur la piste B) passe par une branche et une PR
   intitulée `[À VÉRIFIER PAR ANTOINE]`. Ne fusionne pas toi-même.
10. **Budget** : environ 60 minutes de travail effectif par exécution. Sur 2 cœurs, une
    campagne de 50 à 150 configurations PROCESS tient dans ce budget. Une évaluation
    ConStellaration haute fidélité prend environ 2 min.
11. **Fin d'exécution obligatoire, même en cas d'échec** : statut de l'unité dans `DESK.md`,
    entrée dans `JOURNAL.md` (format ci-dessous), nouvelles unités `A FAIRE` si de nouvelles
    questions sont apparues, `git add -A && git commit -m "[ID] résumé" && git push`.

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
- Installation : `bash scripts/setup.sh` crée trois environnements virtuels séparés, pour
  éviter les conflits de dépendances :
  - `.venv-process` : PROCESS (piste A, couche 0D) ;
  - `.venv-torax` : TORAX (piste A, couche 1,5D) ;
  - `.venv` : constellaration (piste B).
- Lancer les scripts avec `python -I`. Les codes externes clonés vont dans `ext/` (ignoré par
  git). Ne jamais exécuter un interpréteur depuis l'intérieur de `ext/`.
- Les dossiers `runs/` des campagnes ne sont pas versionnés : tout ce qui sert à conclure doit
  être dans `resultats.csv`, `resultats.jsonl` ou `analyse.md`.
- Si un domaine réseau est bloqué, noter le blocage dans le journal et passer à une autre
  unité. Ne pas contourner.
- Langue des documents : français.
