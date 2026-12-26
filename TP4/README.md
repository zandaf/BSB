# L’interro a fuité (Team 24)

## Résultat

- Clé de Vigenère : `NOISETTE`
- Code : **CAMEMBERT**

```
UN SYSTEME BIOMETRIQUE VOUS RECONNAIT, MAIS
IL NE VOUS DONNE PAS LE SUJET POUR AUTANT.
LE CODE EST CAMEMBERT.
```

## Méthode

La clé a été trouvée en essayant comme clé de Vigenère les 49 noms du fichier d’empreintes. `NOISETTE` est la seule qui donne une phrase contenant « LE CODE EST ».

Le programme `analyse.py` compare la trace à chaque empreinte avec `cv2.matchTemplate` : centre de la trace, images réduites de moitié, rotations de -60° à 60° par pas de 3°.

Lancement : `python analyse.py trace.png empreintes`

## Scores

Seuil utilisé : **0,60**. Les scores sur la trace de la Team 24 restent à calculer.

| Rang | Clé | Score |
|---|---|---|
| 1 | à compléter | à compléter |
| 2 | à compléter | à compléter |
| 3 | à compléter | à compléter |

## Les pièges

- **Faux jumeau** : une empreinte très ressemblante à celle du coupable, mais avec un score plus bas. Il faut retenir le meilleur score, pas le premier qui semble convenir.
- **Faux doigt** : la trace n’appartient à personne. Aucun score ne dépasse alors 0,60 et la réponse est INCONNU.
