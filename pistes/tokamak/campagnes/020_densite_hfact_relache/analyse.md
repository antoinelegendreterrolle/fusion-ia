# Analyse — campagne 020 : limite de densité sous ×0,84 avec `hfact` max et `c_tf_turn` max relâchés (A-05c4)

> **Provisoire** (règle 3 de CLAUDE.md) : chaîne reproduite sur SPARC (±10 %, A-02), pas sur ITER (A-03 non validée). Toutes les valeurs viennent de `resultats.csv` / `resultats.jsonl` de cette campagne.

## Résultat brut : 6 faisables sur 15, **aucun des 9 essais nouveaux n'a déplacé le solveur**
- Faisables (6) : la chaîne de contrôle `ref`, `dnb0_95`, `dnb0_90`, `dnb088`, `dnb086`, `dnb084`. Non faisables (9, tous `ifail` 5) : `ct082`, `hc082`, `hf080`, `hf082`, `hf083` (immobiles) et `hc080`, `hc078`, `hc076`, `hc074` (non informatifs).
- **Contrôle** : `ref` (R0 7,926059 m), `dnb0_95` (8,111064), `dnb0_90` (8,341270), `dnb088` (8,440503), `dnb086` (8,543998), `dnb084` (8,564285 ; Pfus 1637,07 MW ; Pinj 75,06 MW ; coût 571,12) redonnent 018 à 6 chiffres.

## Relâcher `hfact` max (1,2 → 1,5) et `c_tf_turn` max (90 → 150 kA) ne change rien
| config | densité | `hfact` max | `c_tf_turn` max | R0 (m) | `hfact` | `c_tf_turn` (A) | violation de la densité | `ifail` |
|---|---|---|---|---|---|---|---|---|
| dnb084 | ×0,84 | 1,2 | 90 kA | 8,5643 | 1,2000 | 89999,99997 | — | 1 |
| ct082 | ×0,82 | 1,2 | **150 kA** | 8,5643 | 1,2000 | 89999,99997 | −2,44 % | 5 |
| hf083 | ×0,83 | **1,5** | 90 kA | 8,5643 | 1,2000 | 89999,99997 | −1,20 % | 5 |
| hf082 | ×0,82 | **1,5** | 90 kA | 8,5643 | 1,2000 | 89999,99997 | −2,44 % | 5 |
| hf080 | ×0,80 | **1,5** | 90 kA | 8,5643 | 1,2000 | 89999,99997 | −5,0 % | 5 |
| hc082 | ×0,82 | **1,5** | **150 kA** | 8,5643 | 1,2000 | 89999,99997 | −2,44 % | 5 |

- Dans les cinq essais relâchés (`ct082`, `hf083`, `hf082`, `hf080`, `hc082`), **le vecteur solution est celui de `dnb084` à tous les chiffres** : `hfact` reste à 1,2000 alors que sa borne est à 1,5, et `c_tf_turn` reste à 90 kA alors que sa borne est à 150 kA (jsonl, `solution`). Le solveur n'a utilisé aucune des deux marges libérées (même pour `hfact` seul ou `c_tf_turn` seul).
- Les violations résiduelles sont celles de 018 au même facteur de densité : limite de densité (1 − facteur/0,84 : −1,20 % à ×0,83, −2,44 % à ×0,82, −5,0 % à ×0,80), boîtier TF −0,843 %, densité de courant critique TF −0,161 %, durée de combustion −9e-5, marge de température du CS −1e-5.
- **L'hypothèse de A-05c4 est réfutée** : `hfact` max et `c_tf_turn` max ne sont pas ce qui empêche le solveur de bouger depuis `dnb084`. Un `hfact` plus élevé aurait aussi pu aider par la physique (conf. 007 : R0 −6,5 % à 1,4), mais le solveur ne l'a pas pris.

## Les chaînes `hc080` à `hc074` ne disent rien
Départ `hc082` non faisable → démarrage à froid sur les valeurs de l'entrée (R0 8,0 m, Pfus 1051,2 MW, 8,8 à 9,3 s), identiques pour les quatre : non informatifs (même piège que 011, 013, 015, 016).

## Une anomalie à vérifier : le point de départ semble déjà violer deux contraintes
`dnb084` est faisable (`ifail` 1 ; marge du boîtier TF +2,6e-11, du courant critique TF +2,9e-10, pire marge −6,7e-9). Or tous les essais qui en partent, avec ou sans bornes relâchées et même pour un pas de seulement −0,6 % (018), affichent le boîtier TF à −0,843 % et la densité de courant critique TF à −0,161 %, avec exactement la même solution. Ces violations sont indépendantes du facteur de densité et des bornes. **Hypothèse (non testée)** : le mécanisme de départ à chaud (`depart_de` : valeurs de la solution réinjectées dans l'entrée) ne reconstruit pas exactement le point faisable, ou `dnb084` est à la limite numérique. Test discriminant : une configuration de même paramètres que `dnb084` qui en part (`rep084`), qui doit rendre `dnb084` exactement ; si elle échoue avec ces violations, tous les « échecs sans déplacement » de 014, 016, 018, 020 sont suspects d'être un artefact du redémarrage (campagne 021).

## Réponses aux questions de A-05c4
1. **`hfact` est-il le verrou de la branche à faible chauffage ?** Non, pas au sens de la borne : relâchée à 1,5, elle n'est pas utilisée (`hfact` = 1,2000 inchangé).
2. **Où commence réellement l'infaisabilité ?** Toujours non établi : le dernier point faisable reste ×0,84 (R0 8,5643 m, coût 571,12), les points plus bas échouent sans déplacement.
3. **Contrainte qui casse :** aucune identifiable (solveur immobile).

## Conclusion (provisoire)
Quatre campagnes (016, 018, 020) donnent le même résultat : le solveur ne quitte pas `dnb084`. Ce n'est pas une preuve d'infaisabilité (règle 4) ; ce n'est pas non plus dû aux bornes `hfact` et `c_tf_turn`. Avant de continuer, il faut tester si le redémarrage lui-même est en cause (`rep084`). Rien de surprenant au sens de la règle 9 : pas de PR. Suite : A-05c5 (campagne 021).
