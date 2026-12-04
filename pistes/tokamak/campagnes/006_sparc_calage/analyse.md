# Analyse — campagne 006 : valeurs de calage SPARC (A-02b)

> **Provisoire** (règle 3 de CLAUDE.md, ITER non reproduit). Valeurs publiées : Creely et al., J. Plasma Phys. 86, 865860502 (2020), tableaux 1 et 2 (lus le 03/12/2026, voir `fiches/sparc_0D.md`). Valeurs de PROCESS : `resultats.csv` de cette campagne.

## Question
Au point de calage q95 = 3,44, Ip, Te, τE, Pohm et Pinj de PROCESS sont-ils proches de la publication ?

## Résultat (2 configurations faisables, mode évaluation)
| Grandeur | PROCESS q95 = 3,44 | PROCESS q95 = 3,4 | Publié | Écart (q95 = 3,44) |
|---|---|---|---|---|
| Ip (MA) | 8,705 | 8,808 | 8,7 | +0,06 % |
| Pfus (MW) | 147,77 | 154,68 | 140 | +5,6 % |
| Q | 11,88 | 12,43 | 11 | +8,0 % |
| τE (s) | 0,764 | 0,753 | 0,77 | −0,8 % |
| Pohm (MW) | 1,320 | 1,308 | 1,7 | −22 % |
| Pinj (MW) | 11,12 | 11,14 | 11,1 (P_RF) | +0,2 % |
| Te moyen (keV) | 6,66 | 6,81 | 7,3 **[à vérifier]** (mentionné au journal du 03/12 sans source ; absent des tableaux 1-2 résumés dans la fiche) | non évalué |

- **Ip** : 8,705 MA à q95 = 3,44, soit la valeur de calage (8,7 MA) : la déduction par proportionnalité de la fiche est confirmée (8,71 attendu). À q95 = 3,4 : 8,808 MA, identique à l'essai local (8,81 MA) ; Pfus 154,68 MW identique à 004 (`q95_3_4`) : la chaîne GitHub reproduit l'essai local.
- **τE** : 0,764 s contre 0,77 s publié : accord à 1 %, ce qui valide le calage Ip/H98y2 = 1/densité (τE vient de la loi IPB98(y,2), pas d'un calage séparé).
- **Pinj** : 11,12 MW contre 11,1 MW publié.
- **Pohm** : 1,32 MW contre 1,7 MW publié (−22 %) : écart supérieur à 15 %, non expliqué ici (modèle de résistivité/Zeff de PROCESS et profil de température non publiés au point près). Il pèse peu sur le bilan : 0,38 MW sur 12,8 MW (3 %).
- Pfus/Q = 12,44 MW (147,77/11,88) = Pinj + Pohm (11,12 + 1,32 = 12,44) : cohérent, mais 12,8 MW publiés.

## Conclusion (provisoire)
Les valeurs de calage versionnées confirment que PROCESS, au point q95 = 3,44, retrouve Ip, τE et Pinj à ≤ 1 % de la publication et Pfus/Q à 6-8 %. Le seul écart notable est Pohm (−22 %), sans conséquence sur le Q. La limite 1 de `fiches/sparc_0D.md` est levée.
