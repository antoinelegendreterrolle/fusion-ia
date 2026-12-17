# Domaines à autoriser

| Domaine | URL | Pourquoi il est utile |
|---|---|---|


Autorisés le 06/12/2026 : www.gov.uk, www.ukri.org, osti.gov, fire.pppl.gov,
people.physics.anu.edu.au, www.fusion.qst.go.jp, idus.us.es.
api.github.com : non applicable (proxy GitHub limité au dépôt) ; licence PROCESS vérifiée
par Antoine : MIT (LICENSE.txt du dépôt ukaea/PROCESS, v3.4.2).

Autorisés le 14/12/2026 :
www.aip.org
deepmind.google
www.axios.com
neutronbytes.com
www.niauk.org
www.power-eng.com
europa.eu
www.engineeringnews.co.za
www.worldnewsresearch.com
conferences.iaea.org

Autorisés le 16/12/2026 (V-03, fiche tritium) :
| iris.polito.it | https://iris.polito.it/retrieve/handle/11583/2995586/774335 | PDF ouvert de Meschini et al. 2023 (cycle du tritium ARC/STEP) ; contourné par iopscience.iop.org (lecture résumée seulement) |
| ui.adsabs.harvard.edu | https://ui.adsabs.harvard.edu/abs/2021NucFu..61a3001A | résumé d'Abdou et al. 2021 ; contourné par iopscience.iop.org |
| api.anaconda.org | https://api.anaconda.org/package/conda-forge/openmc | vérifier la disponibilité d'OpenMC sur conda-forge (OpenMC absent de PyPI) pour A-20 |
| openmc-fusion-benchmarks.readthedocs.io | https://openmc-fusion-benchmarks.readthedocs.io/en/latest/ | liste des benchmarks OpenMC de neutronique fusion (cas de TBR mesurés) |

Autorisés le 17/12/2026 (V-07, relecture de la veille de décembre) :
| www.sec.gov | https://www.sec.gov/Archives/edgar/data/0002074850/000110465926128458/tm2629417d1_ex99-3.htm | source primaire des résultats T3 2026 de General Fusion (dépôt 6-K) ; aucune alternative ouverte autorisée trouvée |
| menafn.com | https://menafn.com/1111971799/General-Fusion-Reports-Third-Quarter-2026-Results | copie du communiqué GlobeNewswire déjà citée dans ETAT_DE_L_ART.md |
| www.financialcontent.com | https://www.financialcontent.com/article/gnwcq-2026-11-16-general-fusion-reports-third-quarter-2026-results | autre copie du même communiqué |

Autorisés le 17/12/2026 (A-12c, lecture de Hughes 2025) :
| api.crossref.org | https://api.crossref.org/works/10.1088/1741-4326/adc3a9 | métadonnées DOI (licence, auteurs) ; contourné par la page HTML d'iopscience |
| iopscience.iop.org (PDF, `curl`) | https://iopscience.iop.org/article/10.1088/1741-4326/adc3a9/pdf | PDF en accès ouvert de Hughes et al. 2025 (équations et figures en image) ; seule la page HTML est lisible via l'outil de lecture web |
