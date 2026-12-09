#!/usr/bin/env python3
"""CryptoBox - TP 3, brique 3 : RSA jouet et empreintes SHA-256.

Lancer le menu interactif :  python cryptobox.py
Lancer les tests integres :  python cryptobox.py --test
"""

import hashlib
import itertools
import string
import sys


# ======================================================================
# PARTIE A : RSA jouet (code a la main, sans pow(m, e, n))
# ======================================================================

def verifier_e(e, phi):
    """Aucun nombre de 2 a e ne doit diviser a la fois e et phi."""
    for k in range(2, e + 1):
        if e % k == 0 and phi % k == 0:
            return False
    return True


def trouver_d(e, phi):
    """Essaie d = 1, 2, 3... jusqu'a (e * d) mod phi == 1."""
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    raise ValueError("Aucun d trouve : e et phi ne sont pas premiers entre eux.")


def generer_cles(p, q, e):
    """Retourne (n, phi, d) a partir de p, q et e."""
    n = p * q
    if n <= 25:
        raise ValueError("Il faut n > 25.")
    phi = (p - 1) * (q - 1)
    if not verifier_e(e, phi):
        raise ValueError("e n'est pas valide : il partage un diviseur avec phi.")
    d = trouver_d(e, phi)
    return n, phi, d


def puissance_mod(m, e, n):
    """r = 1, puis repeter e fois : r = (r * m) mod n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def chiffrer_nombre(m, e, n):
    return puissance_mod(m, e, n)


def dechiffrer_nombre(c, d, n):
    return puissance_mod(c, d, n)


def chiffrer_mot(mot, e, n):
    """Chaque lettre (A=0 ... Z=25) est chiffree seule."""
    return [puissance_mod(ord(ch) - ord("A"), e, n) for ch in mot.upper()]


def dechiffrer_mot(nombres, d, n):
    return "".join(chr(puissance_mod(c, d, n) + ord("A")) for c in nombres)


def casser_rsa(n, e, nombres):
    """Retrouve p et q en testant les diviseurs de n, puis dechiffre."""
    p = 2
    while n % p != 0:
        p += 1
    q = n // p
    phi = (p - 1) * (q - 1)
    d = trouver_d(e, phi)
    return p, q, phi, d, dechiffrer_mot(nombres, d, n)


# ======================================================================
# PARTIE B : empreintes SHA-256 (hashlib)
# ======================================================================

def sha256_texte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha256_fichier(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    """True si identiques, False si modifies."""
    return sha256_fichier(chemin1) == sha256_fichier(chemin2)


def retrouver_mot_de_passe(empreinte):
    """Teste AAAA, AAAB... jusqu'a ZZZZ."""
    empreinte = empreinte.strip().lower()
    for lettres in itertools.product(string.ascii_uppercase, repeat=4):
        mot = "".join(lettres)
        if sha256_texte(mot) == empreinte:
            return mot
    return None


# ======================================================================
# Tests (exemples de l'enonce)
# ======================================================================

def lancer_tests():
    n, phi, d = generer_cles(5, 11, 3)
    assert (n, phi, d) == (55, 40, 27)
    assert chiffrer_nombre(9, 3, 55) == 14
    assert dechiffrer_nombre(14, 27, 55) == 9
    assert chiffrer_mot("BSD", 3, 55) == [1, 2, 27]

    n, phi, d = generer_cles(61, 53, 17)
    assert (n, d) == (3233, 2753)
    assert chiffrer_nombre(65, 17, 3233) == 2790

    assert sha256_texte("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    assert sha256_texte("") == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    assert sha256_texte("BSD") == "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"
    print("Tous les tests passent.")


# ======================================================================
# Defi du groupe 24
# ======================================================================

def defi_groupe_24():
    print("--- Flag RSA (cle privee n=2867, d=2179) ---")
    msg = [1614, 2603, 2494, 1513, 1303, 233, 607, 1866]
    print("Flag :", dechiffrer_mot(msg, 2179, 2867))

    print("\n--- Flag casse RSA (cle publique n=11659, e=7) ---")
    msg = [120, 8110, 2187, 7368, 6221, 6221, 1041, 5942]
    p, q, phi, d, mot = casser_rsa(11659, 7, msg)
    print(f"p={p}, q={q}, phi={phi}, d={d}")
    print("Flag :", mot)

    print("\n--- Bonus mot de passe ---")
    h = "dffc95697ae2a50edfd313c750513644dbaffcccc53a4fca5571cdfcb87dfea3"
    print("Mot de passe :", retrouver_mot_de_passe(h))


# ======================================================================
# Interface en ligne de commande
# ======================================================================

def lire_entiers(invite):
    return [int(x) for x in input(invite).split()]


def menu():
    actions = {
        "1": "Generer des cles RSA",
        "2": "Chiffrer un mot (RSA)",
        "3": "Dechiffrer un mot (RSA)",
        "4": "Casser une cle publique RSA",
        "5": "SHA-256 d'un texte",
        "6": "SHA-256 d'un fichier",
        "7": "Comparer deux fichiers",
        "8": "Retrouver un mot de passe (4 lettres)",
        "9": "Defi du groupe 24",
        "0": "Quitter",
    }
    while True:
        print("\n=== CryptoBox ===")
        for k, v in actions.items():
            print(f"{k}. {v}")
        choix = input("Choix : ").strip()
        try:
            if choix == "1":
                p, q, e = lire_entiers("p q e : ")
                n, phi, d = generer_cles(p, q, e)
                print(f"n={n}, phi={phi}, d={d}")
                print(f"Cle publique (n, e) = ({n}, {e}) ; cle privee (n, d) = ({n}, {d})")
            elif choix == "2":
                e, n = lire_entiers("e n : ")
                mot = input("Mot : ")
                print(*chiffrer_mot(mot, e, n))
            elif choix == "3":
                d, n = lire_entiers("d n : ")
                nombres = lire_entiers("Nombres chiffres : ")
                print(dechiffrer_mot(nombres, d, n))
            elif choix == "4":
                n, e = lire_entiers("n e : ")
                nombres = lire_entiers("Nombres chiffres : ")
                p, q, phi, d, mot = casser_rsa(n, e, nombres)
                print(f"p={p}, q={q}, phi={phi}, d={d}\nMot : {mot}")
            elif choix == "5":
                print(sha256_texte(input("Texte : ")))
            elif choix == "6":
                print(sha256_fichier(input("Chemin du fichier : ")))
            elif choix == "7":
                a = input("Fichier 1 : ")
                b = input("Fichier 2 : ")
                print("Identiques" if comparer_fichiers(a, b) else "Modifies (differents)")
            elif choix == "8":
                mot = retrouver_mot_de_passe(input("Empreinte SHA-256 : "))
                print("Mot de passe :", mot if mot else "introuvable")
            elif choix == "9":
                defi_groupe_24()
            elif choix == "0":
                break
            else:
                print("Choix invalide.")
        except (ValueError, OSError) as err:
            print("Erreur :", err)


if __name__ == "__main__":
    if "--test" in sys.argv:
        lancer_tests()
    else:
        menu()