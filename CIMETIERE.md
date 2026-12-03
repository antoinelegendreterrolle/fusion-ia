# CIMETIÈRE — approches écartées

Ne jamais effacer une entrée. Une approche peut être retentée seulement avec une idée
nouvelle, explicitement décrite.

| Date | Unité | Approche | Pourquoi elle a échoué (chiffres) | Ce qu'on en retient |
|---|---|---|---|---|
| 2026-12-02 | A-01 | Récupérer Kovari 2014 (partie 1) par `curl` et WebFetch | `scientific-publications.ukaea.uk` : HTTP 403 du proxy ; `scipub.euro-fusion.org/.../WPPMIPR15_13947_submitted.pdf` = partie 2 (ingénierie), pas la partie 1 ; `EFDP03002.pdf` : PDF de 0 page (illisible) | Il faut une autre source ou un accès au domaine (D-02). Ne pas contourner le blocage. |
| 2026-12-03 | A-01 | (Rappel du 02/12, levé) Récupérer Kovari 2014 | Le domaine `scientific-publications.ukaea.uk` est désormais autorisé : PDF lisible à `/wp-content/uploads/PROCESS-PHYSICS-PAPER-15.PDF`. L'URL devinée `.../Published/Kovari2014.pdf` donne HTTP 404 : passer par la recherche web pour trouver le bon lien. | Ne pas deviner les URL de ce site. |
| 2026-12-03 | A-05a | Conducteur REBCO (`i_tf_sc_mat = 8`, `tftmp = 20 K`, plafond 20 T) sur la formulation Nb3Sn de la référence | code_1 en 5,6 s, aucune solution (test local, continuation depuis ref) | Le HTS exige d'autres variables d'itération (ixc, non modifiables par `params`) : nouvelle référence PROCESS à documenter (A-05a2). |
| 2026-12-03 | A-02 | Premier essai de `sparc_IN.DAT` | 5 configurations en code_1 : `p_plant_electric_net_required_mw = 0` hors de la plage (1, 10000) de PROCESS | Valider l'entrée avec `parse_input_file` (sans simulation) avant de pousser. |
