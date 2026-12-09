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

---

# CryptoBox — TP3 : RSA jouet et empreintes SHA-256

Outil en Python 3, sans bibliothèque externe : uniquement `hashlib`, `itertools`, `string` et `sys` de la bibliothèque standard. Tout le code est dans `cryptobox.py`.

## Lancer l'outil

```bash
python3 cryptobox.py --test     # tests avec les exemples de l'énoncé
python3 cryptobox.py            # menu interactif
```

Le menu propose : générer des clés, chiffrer, déchiffrer, casser une clé publique, SHA-256 d'un texte, SHA-256 d'un fichier, comparer deux fichiers, retrouver un mot de passe, et l'option 9 qui résout le défi du groupe 24.

## Partie A : RSA jouet

Aucune bibliothèque RSA et pas de `pow(m, e, n)` : tout est codé à la main.

- `generer_cles(p, q, e)` : calcule `n = p × q` et `φ = (p − 1) × (q − 1)`, vérifie `n > 25`, vérifie `e`, puis cherche `d`.
- `verifier_e(e, φ)` : refuse `e` si un nombre de 2 à `e` divise à la fois `e` et `φ`.
- `trouver_d(e, φ)` : essaie `d = 1, 2, 3…` jusqu'à `(e × d) mod φ = 1`.
- `puissance_mod(m, e, n)` : `r = 1`, puis on répète `e` fois `r = (r × m) mod n`. Le résultat reste toujours inférieur à `n`, donc les nombres restent petits.
- `chiffrer_nombre` / `dechiffrer_nombre` : `c = puissance_mod(m, e, n)` et `m = puissance_mod(c, d, n)`.
- `chiffrer_mot` / `dechiffrer_mot` : A = 0 … Z = 25, **chaque lettre est chiffrée seule** (un mot de 8 lettres donne 8 nombres).
- `casser_rsa(n, e, nombres)` : teste les diviseurs 2, 3, 4… jusqu'à trouver `p`, en déduit `q = n / p`, puis `φ`, `d`, et déchiffre.

**Pourquoi ça marche :** `d` est l'inverse de `e` modulo `φ`, donc `m^(e×d) ≡ m (mod n)` : déchiffrer annule chiffrer. **Pourquoi la casse fonctionne :** avec un `n` minuscule, trouver `p` par essais est instantané. Avec un vrai RSA (`n` de plusieurs centaines de chiffres), cette recherche est impossible en pratique, et c'est ce qui fait la sécurité.

## Partie B : empreintes SHA-256

Utilise `hashlib` de la bibliothèque standard.

- `sha256_texte(texte)` : encode en UTF-8 puis calcule l'empreinte (64 caractères hexadécimaux).
- `sha256_fichier(chemin)` : lit le fichier en binaire par blocs de 64 Ko et met à jour l'empreinte, ce qui fonctionne même pour un gros fichier.
- `comparer_fichiers(a, b)` : compare les deux empreintes. Identiques : fichiers identiques ; différentes : fichier modifié (le moindre bit changé donne une empreinte totalement différente).
- `retrouver_mot_de_passe(empreinte)` : teste `AAAA, AAAB… ZZZZ` (26⁴ = 456 976 possibilités) et garde le mot dont l'empreinte correspond.

## Tests

`python3 cryptobox.py --test` vérifie tous les exemples de l'énoncé :

- `p = 5, q = 11, e = 3` → `n = 55`, `φ = 40`, `d = 27` ; chiffrer 9 → 14 ; déchiffrer 14 → 9 ; `BSD` → `1 2 27`
- `p = 61, q = 53, e = 17` → `n = 3233`, `d = 2753` ; chiffrer 65 → 2790
- SHA-256 de `abc`, du texte vide et de `BSD`

## Résultats obtenus (groupe 24)

| Question | Réponse |
|---|---|
| Flag RSA (`n = 2867`, `d = 2179`) | `YDCEQLUT` |
| Flag casse RSA (`n = 11659`, `e = 7`) | `GWDYVVXS` |
| Bonus mot de passe | `UPAA` |

Détail de la casse RSA : `n = 89 × 131`, `φ = 11440`, `d = 4903`.

## Limites

- RSA jouet : chaque lettre est chiffrée seule, donc c'est un simple chiffrement par substitution, facile à casser par analyse de fréquence. Ce n'est pas sécurisé.
- `puissance_mod` fait `e` multiplications (ou `d` pour déchiffrer) : trop lent pour de grands exposants, d'où la méthode du carré-multiplié dans les vraies implémentations.
- La recherche du mot de passe ne marche que pour 4 lettres majuscules.

## Captures d'écran

*(à ajouter : sortie de `--test`, du menu, de l'option 9 et d'une comparaison de fichiers)*
