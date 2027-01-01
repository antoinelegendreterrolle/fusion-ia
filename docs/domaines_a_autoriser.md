# Domaines à autoriser

Mode d'emploi (agent) : quand un domaine est bloqué, ajoute une ligne dans **En attente**. Quand Antoine
l'a autorisé, déplace-la dans **Historique** (liste simple, avec la date et l'unité), sans l'effacer.

## En attente

| Domaine | URL | Pourquoi il est utile |
|---|---|---|
| www.sangiin.go.jp | https://www.sangiin.go.jp/japanese/joho1/kousei/gian/222/pdf/s0902220042220.pdf | Texte de la loi japonaise de promotion de la fusion (V-07, veille de janvier 2027) |
| news.web.nhk | https://news.web.nhk/newsweb/na/nd-20261211de90260 | Date d'adoption de cette loi (V-07) |
| w3.pppl.gov | https://w3.pppl.gov/~hammett/refs/2003/crossv-talk.pdf | Erreur quadratique (RMSE) de la loi IPB98(y,2) et validation croisée (A-06b, prix à effort égal) |
| pure.mpg.de | https://pure.mpg.de/rest/items/item_3325255_5/component/file_3357083/content | Version auteur de Verdoolaege et al. 2021 (Nucl. Fusion 61 076006), RMSE des lois de confinement (A-06b). Domaine noté autorisé le 26/12/2026 mais refusé (HTTP 403) le 01/01/2027 |
| scipub.euro-fusion.org | https://scipub.euro-fusion.org/wp-content/uploads/2014/11/EFDC020217.pdf | Étude JET des cendres d'hélium (τHe*/τE < 5, rapport 0,2 pour ITER selon l'ITER Physics Basis, d'après un résumé de recherche **[à vérifier]**) : source de la borne τα/τE de PROCESS (A-06c, A-06d). Connexion coupée le 01/01/2027 |
| lac913.epfl.ch | https://lac913.epfl.ch/epsppd3/2002/pdf/O5_02.pdf | Actes EPS 2002 sur l'évacuation de l'hélium (A-06d). HTTP 403 le 01/01/2027 |


## Historique (déjà autorisés)

Vérifié le 19/12/2026 : tous les domaines ci-dessous figurent dans les hôtes autorisés de l'environnement.

**06/12/2026**
- www.gov.uk, www.ukri.org, osti.gov, fire.pppl.gov, people.physics.anu.edu.au, www.fusion.qst.go.jp, idus.us.es
- Non applicable : api.github.com (le proxy GitHub est limité au dépôt). Licence PROCESS vérifiée par
  Antoine : MIT (LICENSE.txt du dépôt ukaea/PROCESS, v3.4.2).

**14/12/2026**
- www.aip.org, deepmind.google, www.axios.com, neutronbytes.com, www.niauk.org, www.power-eng.com,
  europa.eu, www.engineeringnews.co.za, www.worldnewsresearch.com, conferences.iaea.org

**16/12/2026 (V-03, fiche tritium)**
- iris.polito.it : PDF ouvert de Meschini et al. 2023 (cycle du tritium ARC/STEP),
  https://iris.polito.it/retrieve/handle/11583/2995586/774335
- ui.adsabs.harvard.edu : résumé d'Abdou et al. 2021, https://ui.adsabs.harvard.edu/abs/2021NucFu..61a3001A
- api.anaconda.org : disponibilité d'OpenMC sur conda-forge (A-20), https://api.anaconda.org/package/conda-forge/openmc
- openmc-fusion-benchmarks.readthedocs.io : benchmarks OpenMC de neutronique fusion (cas de TBR mesurés)

**17/12/2026 (V-07, relecture de la veille de décembre)**
- www.sec.gov : source primaire des résultats T3 2026 de General Fusion (dépôt 6-K),
  https://www.sec.gov/Archives/edgar/data/0002074850/000110465926128458/tm2629417d1_ex99-3.htm
- menafn.com, www.financialcontent.com : copies du communiqué GlobeNewswire correspondant

**17/12/2026 (A-12c, lecture de Hughes 2025)**
- api.crossref.org : métadonnées DOI, https://api.crossref.org/works/10.1088/1741-4326/adc3a9
- iopscience.iop.org (PDF via `curl`) : PDF en accès ouvert de Hughes et al. 2025,
  https://iopscience.iop.org/article/10.1088/1741-4326/adc3a9/pdf

**23/12/2026 (A-02d, convention du POPCON de SPARC)**
- cfspopcon.readthedocs.io : documentation de cfsPOPCON (glossaire des variables, mémo « Changes to SPARC PRD »),
  https://cfspopcon.readthedocs.io/en/latest/ ; le mémo a été lu sur arXiv (2311.05016), qui est autorisé.

**26/12/2026 (A-12e, hystérésis H → L)**
- pure.mpg.de : versions auteur de l'IPP, dont Ryter et al. 2013 (Nucl. Fusion 53 113003, survey du seuil L-H d'ASDEX Upgrade, valeurs de P_HL/P_LH), https://pure.mpg.de/pubman/item/item_2145275_3/component/file_2145274/Ryter_Survey.pdf
- lac913.epfl.ch : actes EPS (JET-ILW, transitions H-L, EPS 2013 P2.168), https://lac913.epfl.ch/epsppd3/2013/pdf/P2.168.pdf
- dspace.mit.edu : rapports PSFC (C-Mod, hystérésis H-L, PSFC/JA-05-35), https://dspace.mit.edu/bitstream/handle/1721.1/94140/05ja035_full.pdf
- boa.unimib.it : dépôt ouvert (Delabie 2026 ; lu à la place sur iopscience, accès ouvert)
- scipub.euro-fusion.org n'est pas bloqué mais répondait HTTP 503 (WPJET1CP16_14729, JET-ILW) : à réessayer.

**28/12/2026**
Ajoutés :
- antoinelegendreterrolle.github.io
- cdnjs.cloudflare.com
- cdn.jsdelivr.net
