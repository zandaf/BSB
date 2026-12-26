# 🔍 L’interro a fuité : enquête de la Team 24

## Verdict

| Coupable | Score | Clé de Vigenère | Code |
|---|---|---|---|
| Team 7 | **0,840** | `NOISETTE` | **CAMEMBERT** |

Message déchiffré :

```
UN SYSTEME BIOMETRIQUE VOUS RECONNAIT, MAIS
IL NE VOUS DONNE PAS LE SUJET POUR AUTANT.
LE CODE EST CAMEMBERT.
```

## Empreinte du coupable annotée

Le rectangle rouge montre la zone où la trace a été prise.

![Empreinte du coupable annotée](coupable_annote.png)

## Méthode

1. La trace est comparée aux 49 empreintes avec `cv2.matchTemplate` (`TM_CCOEFF_NORMED`).
2. Les images sont réduites de moitié. Seul le centre de la trace est utilisé, pour que le fond gris de la clé ne fausse pas le score.
3. La trace est tournée de -60° à 60° par pas de 3°, et on garde le meilleur score.
4. Si ce score dépasse **0,60**, le nom de l’empreinte est la clé qui déchiffre le message.

Nous avons aussi essayé les 49 noms comme clés : seule `NOISETTE` donne une phrase contenant « LE CODE EST », ce qui confirme le résultat.

## Le piège : le faux jumeau

`CANNELLE` (Team 9, dans notre carnet) ressemble beaucoup à `NOISETTE` : même motif en spirale avec deux deltas. À l’œil, on peut les confondre. Le score les sépare : **0,840** pour `NOISETTE` contre **0,493** pour `CANNELLE`, sous le seuil. `NOISETTE` est la seule empreinte à dépasser 0,60.

## Tous les scores

Seuil utilisé : **0,60**

| Rang | Clé | Score |
|---|---|---|
| 1 | **NOISETTE** | **0,840** |
| 2 | CANNELLE | 0,493 |
| 3 | PIMENT | 0,440 |
| 4 | MYRTILLE | 0,397 |
| 5 | OLIVIER | 0,395 |
| 6 | VANILLE | 0,389 |
| 7 | ORANGER | 0,383 |
| 8 | COTON | 0,361 |
| 9 | PECHER | 0,350 |
| 10 | PLATANE | 0,348 |
| 11 | LAVANDE | 0,340 |
| 12 | MENTHE | 0,337 |
| 13 | TAMARIN | 0,330 |
| 14 | ERABLE | 0,325 |
| 15 | FUSAIN | 0,322 |
| 16 | CERISIER | 0,320 |
| 17 | ANIS | 0,319 |
| 18 | ORCHIDEE | 0,314 |
| 19 | EBENE | 0,313 |
| 20 | ACACIA | 0,311 |
| 21 | SAFRAN | 0,293 |
| 22 | AMANDE | 0,290 |
| 23 | SAPIN | 0,287 |
| 24 | MUSCADE | 0,283 |
| 25 | CITRON | 0,282 |
| 26 | JASMIN | 0,269 |
| 27 | CHENE | 0,268 |
| 28 | CORIANDRE | 0,261 |
| 29 | FIGUIER | 0,259 |
| 30 | SEQUOIA | 0,252 |
| 31 | NOYER | 0,248 |
| 32 | LILAS | 0,242 |
| 33 | BASILIC | 0,241 |
| 34 | HETRE | 0,238 |
| 35 | TILLEUL | 0,236 |
| 36 | PEUPLIER | 0,218 |
| 37 | PIVOINE | 0,213 |
| 38 | TULIPE | 0,208 |
| 39 | CUMIN | 0,205 |
| 40 | CYPRES | 0,201 |
| 41 | BOULEAU | 0,201 |
| 42 | MIMOSA | 0,198 |
| 43 | BAMBOU | 0,196 |
| 44 | GINGEMBRE | 0,195 |
| 45 | FRAMBOISE | 0,193 |
| 46 | POIVRIER | 0,189 |
| 47 | MELEZE | 0,182 |
| 48 | GLYCINE | 0,157 |
| 49 | ROMARIN | 0,153 |

## Lancer le programme

```
py -m pip install -r requirements.txt
py analyse.py trace.png empreintes
```

⚠️ Le programme réécrit ce `README.md` à chaque lancement.
