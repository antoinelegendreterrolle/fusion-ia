# Mise en place — dépôt public, GitHub Actions et tâche planifiée Claude

Durée totale : environ 30 minutes. Rien n'est à installer sur ton ordinateur à part `git`.

## Vue d'ensemble

```
            ┌──────────────── Claude (cloud, tâche planifiée, 2×/jour) ────────────────┐
            │ lit DESK/JOURNAL → analyse les campagnes revenues → conçoit la suivante  │
            │ → pousse campagne.json sur main → passe l'unité en ATTENTE CALCUL        │
            └──────────────────────────────┬───────────────────────────────────────────┘
                                           │ push sur main
                                           ▼
            ┌──────────────── GitHub Actions (gratuit, 4 vCPU, sans IA) ───────────────┐
            │ détecte les campagnes sans resultats.csv → lance PROCESS en parallèle    │
            │ → pousse resultats.csv / verrous.md (ou ECHEC_CI.md)                     │
            └──────────────────────────────┬───────────────────────────────────────────┘
                                           │ résultats sur main
                                           ▼
                         exécution Claude suivante : analyse.md, etc.
```

Ton quota Claude ne sert qu'à réfléchir et analyser, jamais à attendre des simulations.

---

## Étape 1 — Créer le dépôt public sur GitHub

1. Va sur https://github.com/new
2. Nom : `fusion-ia`. Visibilité : **Public**.
3. **Ne coche rien** (pas de README, pas de .gitignore, pas de licence) : le dépôt doit être vide.
4. Clique sur *Create repository*.

> Un dépôt public veut dire que le journal, les analyses et les commits sont visibles par
> tous, sous ton nom GitHub. Les règles de l'agent lui interdisent d'y écrire des secrets ou
> des informations sur ton employeur. Si tu as un doute vis-à-vis de ton employeur pour un
> projet perso sur l'énergie, mieux vaut vérifier avant de publier.

## Étape 2 — Pousser le contenu du zip

Dans un terminal (Git Bash sous Windows) :

```bash
unzip fusion-ia.zip && cd fusion-ia

# Les commits du zip ont un auteur provisoire : remets-les à ton nom
git config user.name  "Ton Nom"
git config user.email "ton-email-github@exemple.com"
git rebase -r --root --exec "git commit --amend --no-edit --reset-author"

git remote add origin https://github.com/<ton-pseudo>/fusion-ia.git
git push -u origin main
```

Pour l'authentification, le plus simple est la GitHub CLI (`gh auth login`), ou un *personal
access token* utilisé comme mot de passe.

## Étape 3 — Régler GitHub Actions

Dans le dépôt : **Settings → Actions → General**
1. *Actions permissions* : laisser **Allow all actions and reusable workflows**.
2. *Workflow permissions* : choisir **Read and write permissions**. Le robot de calcul doit
   pouvoir pousser les résultats.
3. *Fork pull request workflows from outside collaborators* : laisser **Require approval for
   all external contributors**. Le workflow ne se déclenche de toute façon pas sur les PR.

Recommandé, dans **Settings → Rules → Rulesets → New branch ruleset** :
- cible : `main` ;
- coche **Restrict deletions** et **Block force pushes** ;
- ne coche **pas** *Require a pull request* : l'agent et le robot poussent directement sur `main`.

## Étape 4 — Vérifier que le calcul tourne

Ton push de l'étape 2 contient la campagne de test `002_test_ci`, qui n'a pas encore de résultats.
1. Onglet **Actions** du dépôt : le workflow **Campagnes PROCESS** doit être en cours.
2. Il dure 2 à 4 minutes (installation de PROCESS, puis 2 configurations).
3. À la fin, un commit `[CI] résultats de campagne ...` de `github-actions[bot]` apparaît sur `main`.
4. En local, `git pull` : le dossier `pistes/tokamak/campagnes/002_test_ci/` contient
   maintenant `resultats.csv`, `verrous.md` et `ci.log`.

Si le workflow ne s'est pas lancé, tu peux le déclencher à la main : onglet Actions →
*Campagnes PROCESS* → **Run workflow**.

## Étape 5 — Connecter GitHub à Claude

1. Va sur https://claude.ai/code et connecte ton compte GitHub si ce n'est pas déjà fait.
2. Installe l'application GitHub **Claude** (https://github.com/apps/claude) et, à la
   question des dépôts, choisis **Only select repositories → fusion-ia**. C'est aussi elle
   qui permettra plus tard de déclencher l'agent sur des événements GitHub.

## Étape 6 — Créer l'environnement cloud

Lors de la création de la tâche (étape 7), dans le sélecteur **Cloud environment** :
- crée un environnement `fusion-ia` ;
- *Network access* : **Limited**, avec **Allow package managers** coché. C'est suffisant
  pour PyPI et GitHub, donc pour installer PROCESS et TORAX ;
- *Setup script* : **laisse vide**. L'agent lance lui-même `bash scripts/setup.sh process`
  au début de chaque exécution (environ 20 s) ;
- *Environment variables* : aucune.

## Étape 7 — Créer la tâche planifiée

Sur https://claude.ai/code/routines → **New** :

| Champ | Valeur |
|---|---|
| Nom | `fusion-ia — agent de recherche` |
| Prompt | le texte de `PROMPT_PLANIFIE.md` situé **après** la ligne `---` |
| Repository | `<ton-pseudo>/fusion-ia` |
| Cloud environment | `fusion-ia` |
| Modèle | Sonnet pour économiser le quota, Opus pour les unités d'analyse difficiles |
| Connectors | **retire-les tous** (Advanced settings → Connectors) : l'agent n'en a pas besoin |
| Trigger | Schedule → Custom (voir ci-dessous) |

**Horaire conseillé** : deux exécutions par nuit. Dans le champ cron (mode Custom) :

```
CRON_TZ=Europe/Paris 7 23,4 * * *
```

- **23 h 07** : l'agent analyse ce qui est revenu, puis conçoit et pousse une campagne.
  GitHub Actions la calcule pendant la nuit.
- **4 h 07** : l'agent analyse cette campagne et en lance une autre, calculée dans la matinée.

Les minutes « 07 » évitent l'heure pile, où les démarrages peuvent être retardés de
plusieurs minutes. L'intervalle minimum entre deux exécutions est d'une heure. Commence
avec ce rythme, regarde ta consommation sur https://claude.ai/settings/usage, puis ajoute
des créneaux le week-end si tu as de la marge.

## Étape 8 — Premier essai

Sur la page de la tâche, clique sur **Run now**. L'agent doit :
1. installer PROCESS ;
2. voir que `002_test_ci` est revenue sans analyse (`scripts/campagnes_a_analyser.sh`) ;
3. faire l'unité **S-01** : comparer `002/ref` et `001/p400`. Les valeurs doivent être
   identiques, ce qui est le cas sur le serveur de création ;
4. écrire `analyse.md`, passer S-01 en `VALIDE`, ajouter une entrée au JOURNAL et pousser sur `main` ;
5. s'il reste du budget, enchaîner sur A-01 ou A-02.

Vérifie sur GitHub : un nouveau commit sur `main`, à ton nom (l'agent agit avec ton
identité GitHub), et le statut de S-01 dans `DESK.md`.

## Ta routine de suivi (10 minutes, 2 fois par semaine)

- **Commits de `main`** : lire les nouvelles entrées du JOURNAL et les `analyse.md`.
- **Pull requests** : celles intitulées `[À VÉRIFIER PAR ANTOINE]` sont les « découvertes ».
  Relis-les, puis fusionne ou ferme-les avec un commentaire.
- **DESK** : trancher les unités `D-*`, réordonner les priorités si besoin (tu peux éditer
  `DESK.md` directement sur GitHub).
- **Pause** : désactiver la tâche sur sa page claude.ai suffit. GitHub Actions ne calcule
  que ce que l'agent pousse.

## Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| Les commits de l'agent sont sur une branche `claude/...` | Comportement par défaut des tâches cloud quand le prompt ne précise rien | Vérifier que le prompt contient bien la phrase sur `main`. Fusionner la branche à la main une fois |
| Le workflow ne se lance pas après un push de l'agent | Le push est arrivé sur une autre branche que `main` | Voir la ligne précédente |
| Le robot échoue à pousser (`403`) | Permissions du workflow en lecture seule | Étape 3, point 2 |
| Un fichier `ECHEC_CI.md` apparaît | La campagne a planté | L'agent le traite en priorité à l'exécution suivante. Les fichiers bruts sont dans l'artefact de l'exécution Actions (30 jours) |
| « The last run stopped because a usage limit was reached » | Quota de l'abonnement atteint | Réduire la fréquence ou passer la tâche sur Sonnet |
| L'agent signale un domaine bloqué | Allowlist de l'environnement | Ajouter le domaine dans *Allowed domains* de l'environnement `fusion-ia` |
