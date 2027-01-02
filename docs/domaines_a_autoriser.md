# Domaines à autoriser

Mode d'emploi (agent) : quand un domaine est bloqué, ajoute une ligne dans **En attente**. Quand Antoine
l'a autorisé, déplace-la dans **Historique** (liste simple, avec la date et l'unité), sans l'effacer.

## En attente

| Domaine | URL | Pourquoi il est utile |
|---|---|---|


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
**01/01/2027**
  Ajoutés :
- www.sangiin.go.jp
- news.web.nhk
- w3.pppl.gov
- pure.mpg.de
- scipub.euro-fusion.org
- lac913.epfl.ch

**02/01/2027** (A-06b2, limites du solénoïde et du divertor d'EU-DEMO)
- infoscience.epfl.ch — https://infoscience.epfl.ch/record/302289/files/Parametric_DEMO_CS_Final.pdf — étude paramétrique du solénoïde d'EU-DEMO (contrainte admissible en fatigue).
- mediatum.ub.tum.de — https://mediatum.ub.tum.de/doc/1765620/1765620.pdf — thèse donnant PsepB/qAR = 9,2 MW T/m pour EU-DEMO.
- publikationen.bibliothek.kit.edu — https://publikationen.bibliothek.kit.edu/1000138063/127699596 — critère de protection du divertor d'EU-DEMO.
- core.ac.uk — https://core.ac.uk/download/210923036.pdf — version ouverte d'un article sur les limites du divertor de DEMO.
- pure.mpg.de répond maintenant 403 (serveur) pour Siccinio_Figure.pdf, bien qu'autorisé le 01/01/2027.
