# Domaines à autoriser

Mode d'emploi (agent) : quand un domaine est bloqué, ajoute une ligne dans **En attente**. Quand Antoine
l'a autorisé, déplace-la dans **Historique** (liste simple, avec la date et l'unité), sans l'effacer.

## En attente

| Domaine | URL | Pourquoi il est utile |
|---|---|---|
| antoinelegendreterrolle.github.io | https://antoinelegendreterrolle.github.io/fusion-ia/tokamak.html | Relire la page publiée du tableau de bord (S-02) sans solliciter Antoine (2026-12-25) |
| cdnjs.cloudflare.com | https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js | Bibliothèque three.js chargée par la vue 3D (S-02) |
| cdn.jsdelivr.net | https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js | Contrôles de caméra de la vue 3D (S-02) |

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

**27/12/2026 (A-12g, hystérésis H → L mesurée)**
- core.ac.uk : copies ouvertes d'articles C-Mod et JET (seuil H → L), p. ex. https://core.ac.uk/download/78060624.pdf
- www.mdpi.com : version publiée de l'étude MAST des seuils L-H et H-L (Andrew et al., *Plasma* 2019), https://www.mdpi.com/2571-6182/2/3/24 (lue à la place en rapport UKAEA)
- repositum.tuwien.at : notice de Ryter et al. 2013 (NF 53 113003), https://repositum.tuwien.at/handle/20.500.12708/155235
- www.qst.go.jp, mediatum.ub.tum.de, scilit.com : copies ou notices citant P_HL/P_LH (non indispensables)
- inis.iaea.org (HTTP 403) : notice de Thomas et al. 1998 (lue à la place sur OSTI, accès ouvert)
- Déjà notés et toujours refusés : pure.mpg.de, lac913.epfl.ch, dspace.mit.edu ; scipub.euro-fusion.org ne répondait pas.
