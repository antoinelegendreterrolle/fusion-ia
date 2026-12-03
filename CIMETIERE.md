# CIMETIÈRE — approches écartées

Ne jamais effacer une entrée. Une approche peut être retentée seulement avec une idée
nouvelle, explicitement décrite.

| Date | Unité | Approche | Pourquoi elle a échoué (chiffres) | Ce qu'on en retient |
|---|---|---|---|---|
| 2026-12-02 | A-01 | Récupérer Kovari 2014 (partie 1) par `curl` et WebFetch | `scientific-publications.ukaea.uk` : HTTP 403 du proxy ; `scipub.euro-fusion.org/.../WPPMIPR15_13947_submitted.pdf` = partie 2 (ingénierie), pas la partie 1 ; `EFDP03002.pdf` : PDF de 0 page (illisible) | Il faut une autre source ou un accès au domaine (D-02). Ne pas contourner le blocage. |
| 2026-12-03 | A-01 | (Rappel du 02/12, levé) Récupérer Kovari 2014 | Le domaine `scientific-publications.ukaea.uk` est désormais autorisé : PDF lisible à `/wp-content/uploads/PROCESS-PHYSICS-PAPER-15.PDF`. L'URL devinée `.../Published/Kovari2014.pdf` donne HTTP 404 : passer par la recherche web pour trouver le bon lien. | Ne pas deviner les URL de ce site. |
