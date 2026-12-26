"""Usage : python analyse.py trace.png dossier_empreintes"""
import sys, glob, os
import cv2

SEUIL = 0.60

def score(trace, empreinte):
    """Score de l'enonce ; renvoie aussi la position du meilleur alignement."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur, pos = -1, (0, 0)
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h//4:3*h//4, w//4:3*w//4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, val, _, loc = cv2.minMaxLoc(res)
        if val > meilleur:
            meilleur, pos = val, loc
    return meilleur, pos

trace = cv2.imread(sys.argv[1], 0)
if trace is None:
    sys.exit("Trace illisible : " + sys.argv[1])

resultats = []
for f in glob.glob(os.path.join(sys.argv[2], "*.png")):
    if os.path.abspath(f) == os.path.abspath(sys.argv[1]):
        continue
    s, pos = score(trace, cv2.imread(f, 0))
    resultats.append((s, os.path.splitext(os.path.basename(f))[0], pos, f))
resultats.sort(reverse=True)

def dechiffrer(texte, cle):
    """Vigenere : la cle n'avance que sur les lettres."""
    sortie, i = [], 0
    for c in texte:
        if c.isalpha():
            decalage = ord(cle[i % len(cle)]) - ord("A")
            sortie.append(chr((ord(c) - ord("A") - decalage) % 26 + ord("A")))
            i += 1
        else:
            sortie.append(c)
    return "".join(sortie)

(s1, nom1, pos, fichier), (s2, nom2, _, _) = resultats[0], resultats[1]
lignes = ["# L'interro a fuité (Team 24)", "",
          "## Méthode", "",
          "La trace est comparée à chaque empreinte avec `cv2.matchTemplate` "
          "(centre de la trace, images réduites de moitié, rotations de -60° à 60° "
          "par pas de 3°). Seul le meilleur score compte, s'il dépasse le seuil.", "",
          "Lancement : `python analyse.py trace.png empreintes`", "",
          "## Scores", "",
          f"Seuil utilisé : {SEUIL:.2f}", "",
          "| Rang | Clé | Score |", "|---|---|---|"]
lignes += [f"| {i} | {n} | {s:.3f} |" for i, (s, n, _, _) in enumerate(resultats, 1)]
lignes += ["", "## Le piège", ""]

if s1 > SEUIL:
    lignes.append(f"Coupable : {nom1} ({s1:.3f}). Le deuxième, {nom2} ({s2:.3f}), "
                  "a le score le plus proche ; on retient uniquement le meilleur "
                  "score, et seulement s'il dépasse le seuil.")
    img = cv2.imread(fichier)
    h, w = trace.shape
    h2, w2 = int(round(h*0.5)), int(round(w*0.5))
    x, y = 2*pos[0], 2*pos[1]
    cv2.rectangle(img, (x, y), (x + 2*(w2//2), y + 2*(h2//2)), (0, 0, 255), 3)
    cv2.imwrite("coupable_annote.png", img)
    lignes += ["", "## Empreinte annotée", "", "![coupable](coupable_annote.png)"]
else:
    lignes.append(f"Faux doigt : le meilleur score ({nom1}, {s1:.3f}) ne dépasse "
                  "pas le seuil. La trace n'appartient à personne : INCONNU.")

lignes += ["", "## Résultat", ""]
if s1 > SEUIL:
    with open("message.txt", encoding="utf-8") as m:
        clair = dechiffrer(m.read().strip(), nom1)
    lignes += [f"Clé de Vigenère : `{nom1}`", "", "```", clair, "```"]
else:
    lignes.append("Réponse : INCONNU (rien à déchiffrer).")

open("README.md", "w", encoding="utf-8").write("\n".join(lignes) + "\n")
print("\n".join(lignes))
