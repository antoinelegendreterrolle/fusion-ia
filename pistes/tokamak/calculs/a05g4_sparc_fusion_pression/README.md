# A-05g4 — SPARC : fusion par unité de pression

Calcul à la main, aucune simulation : `fusion_pression.py` (sortie `fusion_pression.txt`). **Provisoire** (règle 3).
Sources et hypothèses en tête du script. Indicateur : Φ = Pfus / (⟨p⟩² V), MW m⁻³ MPa⁻², avec ⟨p⟩ = ⟨ne Te + ni Ti⟩
(pression thermique vraie, intégrée sur les profils, celle que limite β).

## Contrôles
- Base PROCESS à ⟨T⟩ **pondéré** 7,3 keV : 108,32 MW, contre 108,31 MW dans A-05g2 (`fusion_pression.txt`, section 2).
- Campagne 057 : W reconstruit = W de PROCESS au millième de MJ près (22,755 / 23,176 / 23,610 MJ, section 3), donc ⟨p⟩ est celle de PROCESS.
- Profils TRANSP numérisés (fig. 3(b) de Rodriguez-Fernandez 2020, A-11c), élément de volume ∝ ρ dρ : Pfus recalculée
  107,39 MW contre ≈ 108,5 MW déduite du § 3.3 (−1,0 %, section 4) ; l'hypothèse sur la coordonnée ρ tient à cette précision.

## Résultats
1. **Point publié** (POPCON, paraboliques, ν_ne 1,43, ν_ni 1,33, ν_T 2,5, ⟨T⟩ 7,3 keV volumique, n_DT/ne 0,85) :
   Pfus recalculée 149,89 MW (+7,1 % sur 140) ; 157,38 MW si n_DT = ni (borne de `../a02c_sparc_portee/profils_piedestal.py`).
   ⟨p⟩ = 0,8134 MPa, soit ×1,199 la « pression des moyennes » (⟨ne⟩+⟨ni⟩)⟨T⟩ = 0,6784 MPa (rapport W profils / W moyennes de A-02d).
2. **Quel piquage redonne 140 MW à ⟨ne⟩ 3,1e20 et ⟨T⟩ 7,3 keV volumique** (section 5) : ν_T **2,314** (au lieu de 2,5)
   à ν_n publiés, ou ν_ni **1,271** (au lieu de 1,33) à ν_T 2,5 ; avec la composition de la base PROCESS (n_DT/ne 0,8353,
   ν_ne = ν_ni) : ν_T 2,405 (ν_n 1,33), 2,155 (ν_n 1,43), ou ν_n 1,301 à ν_T 2,5 (section 6). L'écart de +7 % est donc
   absorbable par un piquage de température 7 % plus faible : les données publiées sont cohérentes entre elles à cette précision.
3. **Lecture « pondérée »** (question d'origine, avant la relecture de la PR #2) : à ⟨T⟩ pondéré 7,3 keV et ν_n publiés,
   **aucun** ν_T de 1,01 à 4,0 ne redonne 140 MW (maximum 133,59 MW à ν_T 4,0 ; 98,14 MW à ν_T 2,5, ⟨T⟩ volumique 5,98 keV).
   Confirme, par un autre chemin, que 7,3 keV est une moyenne volumique (légende de la fig. 4 de Creely 2020).
4. **Fusion par unité de pression** (section 7, rapportée au point publié à 140 MW, Φ 10,017) : POPCON recalculé +7,1 % ;
   PROCESS 057 +3,5 % (αn 0,33), +6,7 % (0,43), +9,9 % (0,53) ; base PROCESS à 7,3 keV +11,0 % ;
   **TRANSP −17,6 %** (Pfus publiée 108,5 MW) / −18,5 % (recalculée). À la pression du point publié (0,8134 MPa), PROCESS
   produirait 144,9 / 149,4 / 153,9 MW.
5. **D'où vient le déficit de TRANSP** (section 4, décomposition) : Ti < Te (⟨Ti⟩ 7,56 contre ⟨Te⟩ 7,95 keV) compte pour
   −10 % (Φ 9,08 → 8,17) ; la forme à piédestal contre des paraboliques de mêmes moyennes et mêmes ν (1,37 / 2,81) pour
   −23 % (Φ 11,82 → 9,08 ; Pfus 199,28 → 125,61 MW à Ti = Te). Les paraboliques mettent plus de pression au centre chaud,
   où ⟨σv⟩/T² est plus grand ; le piédestal met de la pression au bord froid.

## Conclusion (provisoire)
- Les entrées publiées de SPARC (POPCON) sont cohérentes avec Pfus 140 MW à +7 % près (ν_T 2,31 au lieu de 2,5 suffit) :
  la « fusion par unité de pression » du point publié n'est pas en cause ; l'écart de SPARC dans PROCESS vient de la
  température atteinte (convention de W et H98, A-02d, A-02e), pas du rendement fusion/pression.
- PROCESS et le POPCON ont le même rendement Φ à ±10 % ; tous deux sont **20-35 % au-dessus** des profils TRANSP
  (Φ PROCESS/TRANSP 1,257-1,335 sur 057). Un 0D à profils paraboliques surestime donc la fusion à β donné, par rapport
  à une prédiction à profils de transport, de l'ordre de 25-35 % pour SPARC. Ce n'est pas un désaccord avec une
  publication (Rodriguez-Fernandez 2020 donne déjà Pfus ≈ 108,5 MW contre 140 pour le POPCON) : pas de PR.
- Portée : la machine de 400 MWe (base à piédestal, αn 1,0) n'est pas couverte par ce calcul → A-05g5.

## Limites
- Bosch-Hale et E_fus de mémoire **[à vérifier]** (contrôlés contre PROCESS sur des rapports à 1e-5, A-02c).
- Profils TRANSP pris au sommet d'un cycle de dents de scie ; coordonnée ρ de la figure assimilée au rayon normalisé
  (contrôle Pfus à −1 %) ; ni/ne 0,871 supposé égal au point POPCON.
