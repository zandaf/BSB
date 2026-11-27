"""CryptoBox - brique 1 : Cesar, Substitution, Transposition par colonnes.

Aucune bibliotheque de cryptographie. Lettres majuscules A-Z uniquement.

Usage :
    python cryptobox.py          # menu interactif
    python cryptobox.py test     # lance les tests (exemples du TP + aller-retour)
"""

import sys

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# --------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------
def clean(text):
    """Met en majuscules et retire les espaces. Refuse tout ce qui n'est pas A-Z."""
    text = text.upper().replace(" ", "")
    if not text:
        raise ValueError("Le texte est vide.")
    for c in text:
        if c not in ALPHABET:
            raise ValueError(f"Caractere interdit : {c!r} (lettres A-Z sans accents uniquement).")
    return text


def check_substitution_key(key):
    key = clean(key)
    if len(key) != 26 or len(set(key)) != 26:
        raise ValueError("La cle de substitution doit contenir les 26 lettres, chacune une seule fois.")
    return key


# --------------------------------------------------------------------------
# Cesar : C = (M + k) mod 26
# --------------------------------------------------------------------------
def caesar_encrypt(text, k):
    text = clean(text)
    return "".join(ALPHABET[(ALPHABET.index(c) + k) % 26] for c in text)


def caesar_decrypt(text, k):
    return caesar_encrypt(text, -k)


def caesar_bruteforce(text):
    """Retourne la liste des 25 candidats [(k, texte_dechiffre), ...]."""
    return [(k, caesar_decrypt(text, k)) for k in range(1, 26)]


# --------------------------------------------------------------------------
# Substitution : A -> 1re lettre de la cle, B -> 2e, etc.
# --------------------------------------------------------------------------
def substitution_encrypt(text, key):
    text = clean(text)
    key = check_substitution_key(key)
    return "".join(key[ALPHABET.index(c)] for c in text)


def substitution_decrypt(text, key):
    text = clean(text)
    key = check_substitution_key(key)
    return "".join(ALPHABET[key.index(c)] for c in text)


# --------------------------------------------------------------------------
# Transposition par colonnes
# --------------------------------------------------------------------------
def _column_order(keyword):
    """Indices des colonnes dans l'ordre alphabetique du mot-cle.
    Lettres repetees : departagees de gauche a droite."""
    return sorted(range(len(keyword)), key=lambda i: (keyword[i], i))


def transposition_encrypt(text, keyword):
    text = clean(text)
    keyword = clean(keyword)
    n = len(keyword)
    text += "X" * ((-len(text)) % n)  # completer la derniere ligne
    rows = len(text) // n
    return "".join(text[r * n + col] for col in _column_order(keyword) for r in range(rows))


def transposition_decrypt(text, keyword):
    text = clean(text)
    keyword = clean(keyword)
    n = len(keyword)
    if len(text) % n != 0:
        raise ValueError(f"La longueur du texte ({len(text)}) doit etre un multiple de {n}.")
    rows = len(text) // n
    columns = {}
    for j, col in enumerate(_column_order(keyword)):
        columns[col] = text[j * rows:(j + 1) * rows]
    return "".join(columns[col][r] for r in range(rows) for col in range(n))


# --------------------------------------------------------------------------
# Tests
# --------------------------------------------------------------------------
def run_tests():
    QWERTY = "QWERTYUIOPASDFGHJKLZXCVBNM"
    checks = [
        ("Cesar k=3", caesar_encrypt("BONJOUR", 3), "ERQMRXU"),
        ("Cesar dechiffre", caesar_decrypt("ERQMRXU", 3), "BONJOUR"),
        ("Substitution", substitution_encrypt("ATTAQUE", QWERTY), "QZZQJXT"),
        ("Substitution dechiffre", substitution_decrypt("QZZQJXT", QWERTY), "ATTAQUE"),
        ("Transposition", transposition_encrypt("RENDEZVOUSAMIDI", "PORTE"), "ESIEVMRZANOIDUD"),
        ("Transposition dechiffre", transposition_decrypt("ESIEVMRZANOIDUD", "PORTE"), "RENDEZVOUSAMIDI"),
        ("Brute force contient k=3", dict(caesar_bruteforce("ERQMRXU"))[3], "BONJOUR"),
    ]
    # Aller-retour avec mot-cle a lettres repetees et message non multiple
    msg = "LATTAQUEACOMMENCE"
    checks.append(("Aller-retour transposition (lettres repetees)",
                   transposition_decrypt(transposition_encrypt(msg, "BANANE"), "BANANE")[:len(msg)], msg))

    ok = True
    for name, got, expected in checks:
        status = "OK " if got == expected else "ECHEC"
        if got != expected:
            ok = False
        print(f"[{status}] {name}: {got}" + ("" if got == expected else f" (attendu {expected})"))
    print("\nTous les tests passent." if ok else "\nDes tests ont echoue.")
    return ok


# --------------------------------------------------------------------------
# Interface terminal
# --------------------------------------------------------------------------
def ask(prompt):
    return input(prompt).strip()


def ask_int(prompt):
    while True:
        try:
            return int(ask(prompt))
        except ValueError:
            print("Entrez un nombre entier.")


def menu_caesar():
    print("\n--- Cesar ---\n1. Chiffrer\n2. Dechiffrer\n3. Force brute (25 cles)")
    choice = ask("Choix : ")
    text = ask("Texte : ")
    if choice == "1":
        print("Resultat :", caesar_encrypt(text, ask_int("Cle k : ")))
    elif choice == "2":
        print("Resultat :", caesar_decrypt(text, ask_int("Cle k : ")))
    elif choice == "3":
        for k, candidate in caesar_bruteforce(text):
            print(f"k = {k:2d} : {candidate}")
    else:
        print("Choix invalide.")


def menu_substitution():
    print("\n--- Substitution ---\n1. Chiffrer\n2. Dechiffrer")
    choice = ask("Choix : ")
    text = ask("Texte : ")
    key = ask("Cle (26 lettres) : ")
    if choice == "1":
        print("Resultat :", substitution_encrypt(text, key))
    elif choice == "2":
        print("Resultat :", substitution_decrypt(text, key))
    else:
        print("Choix invalide.")


def menu_transposition():
    print("\n--- Transposition par colonnes ---\n1. Chiffrer\n2. Dechiffrer")
    choice = ask("Choix : ")
    text = ask("Texte : ")
    keyword = ask("Mot-cle : ")
    if choice == "1":
        print("Resultat :", transposition_encrypt(text, keyword))
    elif choice == "2":
        print("Resultat :", transposition_decrypt(text, keyword))
    else:
        print("Choix invalide.")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        sys.exit(0 if run_tests() else 1)

    actions = {"1": menu_caesar, "2": menu_substitution, "3": menu_transposition}
    while True:
        print("\n=== CryptoBox ===\n1. Cesar\n2. Substitution\n3. Transposition\n0. Quitter")
        choice = ask("Choix : ")
        if choice == "0":
            break
        if choice not in actions:
            print("Choix invalide.")
            continue
        try:
            actions[choice]()
        except ValueError as error:
            print("Erreur :", error)


if __name__ == "__main__":
    main()