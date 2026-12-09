# Statut du projet

Mis à jour : 2026-12-09 10:30

## Où on en est
- La chaîne fonctionne de bout en bout : 25 campagnes PROCESS analysées sur GitHub Actions ; **026 (ITER v2) en calcul**.
- **SPARC est reproduit en 0D** (A-02). **ITER pas encore** (A-03) : la source ouverte du scénario inductif (IAEA 2002, via arXiv 2408.14404) fixe la cible à **400 MW et Q = 10 avec 40 MW** ; avec ces entrées publiées, un test local donne Ip 14,98 MA et Zeff 1,667 (justes) mais Pfus ≈ 603 MW (+51 %) et Te trop haute de 10 %. Les conclusions sur le grand tokamak restent **provisoires**.
- **Puissance** (015-021) : faisable jusqu'à 1375 MWe sans rien relâcher (R0 14,29 m) ; coût minimal vers 900 MWe (330 m$/kWh). **Divertor** (022) : −2,3 % de R0 à 400 MWe, −17,8 % à 1350 MWe pour une limite relevée de 40 %.
- **Densité, série close** (016-025) : plancher = 0,97 × f_ped + 0,015 (fraction de Greenwald), confirmé à trois valeurs ; une limite de densité à 0,65 n_GW coûte R0 +30 % et coût de l'électricité +52 %.

## Suite prévue
- Analyser 026 : quel terme explique l'écart ITER (profils, rayonnement, confinement) ; si l'écart persiste avec des entrées sourcées, PR à vérifier par Antoine.
- Lire les sources sur la densité de piédestal mesurée (JET, ASDEX Upgrade).
- Clore A-05 (A-05a5, A-05e), puis A-06 : le « prix » de chaque verrou à 400 et ~1350 MWe.
- Relectures de la veille (V-02, V-07).
