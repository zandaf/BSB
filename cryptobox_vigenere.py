"""CryptoBox - TP2 : module Vigenere (partie A) et casseur (partie B)."""
import sys
import unicodedata
from collections import Counter

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normaliser(t):
    """Majuscules, accents retires (Cle a l'ecole -> CLE A L'ECOLE)."""
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return t.upper()


def _vig(texte, cle, sens):
    """sens = +1 pour chiffrer, -1 pour dechiffrer.
    La cle n'avance que sur les lettres ; le reste est recopie tel quel."""
    cle = [A.index(c) for c in normaliser(cle) if c in A]
    out, i = [], 0
    for c in normaliser(texte):
        if c in A:
            out.append(A[(A.index(c) + sens * cle[i % len(cle)]) % 26])
            i += 1
        else:
            out.append(c)
    return "".join(out)


def chiffrer(texte, cle):
    return _vig(texte, cle, +1)


def dechiffrer(texte, cle):
    return _vig(texte, cle, -1)


def casser(texte, L):
    """Retrouve la cle de longueur L par analyse frequentielle :
    dans chaque colonne, la lettre la plus frequente est un E chiffre."""
    lettres = [c for c in normaliser(texte) if c in A]
    cle = ""
    for j in range(L):
        colonne = lettres[j::L]
        plus_frequente = Counter(colonne).most_common(1)[0][0]
        cle += A[(A.index(plus_frequente) - A.index("E")) % 26]
    return cle


def bonus(texte, lmin=2, lmax=10):
    """Affiche un apercu du dechiffrement pour chaque longueur L essayee."""
    for L in range(lmin, lmax + 1):
        k = casser(texte, L)
        apercu = dechiffrer(texte, k)[:70].replace("\n", " ")
        print(f"L={L:2d}  cle={k:<10s}  {apercu}")


def tests():
    assert chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
    assert chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"
    assert dechiffrer("CEXCBYG L P'CFFG", "CLE") == "ATTAQUE A L'AUBE"
    print("Tests OK")


USAGE = """Usage :
  python3 cryptobox_vigenere.py test
  python3 cryptobox_vigenere.py chiffrer    CLE "texte"
  python3 cryptobox_vigenere.py dechiffrer  CLE "texte"
  python3 cryptobox_vigenere.py casser      fichier.txt L
  python3 cryptobox_vigenere.py bonus       fichier.txt
"""


def main(argv):
    if len(argv) < 2 or argv[1] == "test":
        tests()
    elif argv[1] == "chiffrer" and len(argv) == 4:
        print(chiffrer(argv[3], argv[2]))
    elif argv[1] == "dechiffrer" and len(argv) == 4:
        print(dechiffrer(argv[3], argv[2]))
    elif argv[1] == "casser" and len(argv) == 4:
        texte = open(argv[2], encoding="utf-8").read()
        cle = casser(texte, int(argv[3]))
        print("Cle :", cle)
        print(dechiffrer(texte, cle)[:300])
    elif argv[1] == "bonus" and len(argv) == 3:
        bonus(open(argv[2], encoding="utf-8").read())
    else:
        print(USAGE)


if __name__ == "__main__":
    main(sys.argv)
