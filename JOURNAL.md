# JOURNAL

Une entrée par exécution, la plus récente en bas. Format dans `CLAUDE.md`.

## 2026-11-29 14:40 — [INIT] Création du dépôt et recherches préliminaires
- Tenté : recherche documentaire sur l'état de la fusion (environ 25 requêtes web), mise en
  place de la structure du dépôt, installation et test du juge ConStellaration.
- Résultat :
  - `docs/ETAT_DE_L_ART.md`, `docs/VERROUS.md` et `docs/SOURCES.md` rédigés.
  - `constellaration==0.2.6` (VMEC++ 0.4.11) installé sous Ubuntu 24.04 / Python 3.13 après
    `apt install libnetcdf-dev`.
  - Test du juge sur la frontière d'exemple officielle : géométrique → score 0 (non faisable,
    feasibility 1,23, élongation max 5,38), en 122 s ; simple_to_build → score 0 (feasibility
    1,05), en 102 s. Le juge fonctionne ; l'exemple sert seulement à montrer le format.
  - huggingface.co n'est pas joignable depuis l'environnement de création (C-03 risque d'être bloqué).
- Conclusion : la piste n°1 est prête à être attaquée (C-01). La phase 1 de compréhension
  démarre avec V-01, V-08 et V-10.
- Statut : dépôt initialisé.
- Suite proposée : C-01 en premier (pour valider toute la chaîne), puis V-01.
