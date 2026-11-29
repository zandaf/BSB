# CryptoBox — TP2 : Vigenère

Outil en Python 3, sans bibliothèque externe (uniquement `unicodedata` et `collections` de la bibliothèque standard).

## Lancer l'outil

```bash
python3 cryptobox_vigenere.py test                      # tests de la partie A
python3 cryptobox_vigenere.py chiffrer CLE "ATTAQUE A L'AUBE"
python3 cryptobox_vigenere.py dechiffrer UUCEPKL "WSFAGVJA"
python3 cryptobox_vigenere.py casser texte.txt 9        # partie B, L connu
python3 cryptobox_vigenere.py bonus texte.txt           # essaie L = 2 à 10
```

## Partie A : chiffrement et déchiffrement

- `normaliser` : passe en majuscules et retire les accents (décomposition Unicode NFD, on supprime les marques diacritiques). `Clé à l'école` devient `CLE A L'ECOLE`.
- `_vig(texte, cle, sens)` : parcourt le texte normalisé. Pour une lettre, on ajoute (`sens = +1`) ou on retire (`sens = -1`) le décalage de la lettre de clé courante, modulo 26, avec A = 0. Les espaces, chiffres et ponctuation sont recopiés tels quels et **ne consomment pas de lettre de clé** (l'indice de clé `i` n'avance que sur les lettres).
- `chiffrer` et `dechiffrer` sont deux appels à `_vig` avec des sens opposés.

Exemples du sujet vérifiés par `test` : `CLE` : `ATTAQUE A L'AUBE` → `CEXCBYG L P'CFFG` ; `TP` : `LA CLE, 14H` → `EP VAX, 14W`.

## Partie B : casseur

`casser(texte, L)` :

1. Garde uniquement les lettres du texte normalisé.
2. Découpe en L colonnes (`lettres[j::L]` : lettres j, j+L, j+2L…).
3. Dans chaque colonne, prend la lettre la plus fréquente (`Counter.most_common`).
4. Calcule le décalage `(lettre − E) mod 26` : la lettre de clé est la lettre de ce rang.
5. Assemble les L lettres pour obtenir la clé.

**Pourquoi ça marche :** toutes les lettres d'une même colonne ont été décalées par la même lettre de clé, donc chaque colonne est un chiffrement de César. En français, E est la lettre la plus fréquente ; dans la colonne chiffrée, la lettre la plus fréquente correspond donc très probablement à un E.

**Bonus (longueur inconnue)** : `bonus` appelle `casser` pour L = 2 à 10 et affiche le début du déchiffrement ; la bonne longueur est la plus petite qui donne un texte lisible. Une longueur multiple de la vraie (par ex. 8 pour une clé de 4) donne la clé répétée, ce qui explique la règle « la plus petite ».

## Limites

- Le casseur suppose un texte français assez long (quelques centaines de mots) : sur un texte court, la lettre la plus fréquente d'une colonne n'est pas forcément le E.
- Il ne devine pas L : c'est une entrée (sauf avec `bonus`, qui demande de lire les résultats).

## Résultats obtenus

| Question | Réponse |
|---|---|
| Flag Vigenère (clé `UUCEPKL`) | `CYDWRLYG` |
| Flag casseur (L = 9) | `KZUGDFMZU` |
| Bonus (L = 4) | `YQJB` |

## Captures d'écran

*(à ajouter : sortie de `test`, de `casser` et de `bonus`)*
