# Relecture de S-02 (vue 3D du tableau de bord) — 2026-12-25 02:20

Exécution différente de celle qui a écrit la page (2026-12-19 23:50, `JOURNAL.md`).

## Ce qui a été vérifié
1. **Génération par le workflow** : run 51700593047 de `.github/workflows/tableau-de-bord.yml` (commit cde1b7a,
   2026-12-25 01:18 UTC) terminé en `success` ; l'étape « Générer la page » écrit `site/index.html (64 Ko)` et
   `site/tokamak.html (55 Ko)` sans aucune ligne d'avertissement `!` (journal du job, lignes 150-162). Le
   contrôle « chaque unité citée dans le JSON existe dans le DESK » est donc passé.
2. **Comportement de la page** (`s02.js`, sortie `s02.txt`) : `tokamak.html` régénérée en local par
   `scripts/tableau_de_bord.py`, ouverte dans Chromium (Playwright) ; three.js r128 et `OrbitControls.js`
   servis depuis le paquet npm `three@0.128.0` (même version que les URL de la page), tout autre accès réseau
   coupé. Bureau 1366×900 et téléphone 390×844 :
   - maquette (canvas WebGL) affichée : 725×648 px au bureau, 358×490 px au téléphone ;
   - balayage de clics sur la maquette : 10 composants sur 12 ouverts au bureau (dont « Bobines de champ
     toroïdal », `#tf`, à 38 % / 29 % du canvas), 7 au téléphone ; les 2 autres (chauffage, centrale) restent
     accessibles par leurs pastilles et puces ;
   - 12 puces, 12 fiches ; un clic sur la 2e puce ouvre `#tf` ;
   - aucune erreur JavaScript ; seule erreur de chargement : la police Google Fonts, coupée volontairement
     (repli sur la police système).
3. **Correction** : la phrase d'introduction du gabarit (`scripts/gabarit_tokamak.html`, l. 86) disait
   « Toutes les conclusions de la chaîne sont provisoires tant qu'Antoine n'a pas statué (règle 3) », ce qui
   contredit la décision 2 de S-03 (mention générale levée pour la couche 0D, trois cas restent provisoires)
   et la règle 10 (Antoine ne statue pas sur la physique). Remplacée par un renvoi à S-03.

## Ce qui n'a pas pu être vérifié
- La **page publiée** (`antoinelegendreterrolle.github.io`) et le **CDN** de three.js (`cdnjs.cloudflare.com`,
  `cdn.jsdelivr.net`) sont refusés par le proxy de la session (HTTP 403). Le chargement réel de three.js
  depuis ces URL n'est donc pas vérifié ici. Domaines ajoutés à `docs/domaines_a_autoriser.md`.
- Question oui/non à Antoine (critère de S-02) : « Sur https://antoinelegendreterrolle.github.io/fusion-ia/tokamak.html,
  la maquette 3D s'affiche-t-elle, et un clic sur une bobine orange ouvre-t-il sa fiche à droite ? »
