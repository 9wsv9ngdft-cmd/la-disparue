# La Disparue

Une histoire en huit chapitres, à lire en trois versions :

- **Original** : le texte tel qu'il a été écrit, fautes comprises.
- **Corrigé** : le même texte, orthographe corrigée.
- **Remix noir** : la même histoire réécrite façon film noir.

> *Joyeuse fête des pères, je t'aime énormément papa.*

## Ce que fait l'appli

- Un chapitre par écran, barre de progression, reprise là où on s'était arrêté.
- Choix de la version sur la couverture, et passage d'une version à l'autre au même chapitre.
- Taille du texte réglable, ambiance Nuit ou Papier.
- Pluie à l'écran et en fond sonore (coupable), choc au chapitre 6, oiseaux à l'aube du dernier chapitre.
- L'enveloppe « Souviens-toi » à ouvrir, la page du carnet en écriture manuscrite.
- Sommaire sans spoiler : les titres se dévoilent au fil de la lecture.
- Lien à partager et impression / export PDF.

Aucun fichier son ni image externe : tout est dans `index.html`.

## Mettre en ligne avec GitHub Pages

1. Pousser ce dossier dans le dépôt `la-disparue`.
2. Sur GitHub : **Settings → Pages → Build and deployment → Deploy from a branch**, choisir `main` et le dossier `/ (root)`.
3. Après une minute, l'appli est en ligne à `https://<ton-pseudo>.github.io/la-disparue/`.

## Modifier

Les textes sont dans `textes/` et ne sont jamais réécrits par l'appli (les fautes de la version originale sont gardées volontairement).
Après un changement dans `src/index.src.html` ou `textes/`, régénérer la page :

```sh
python3 build.py
```
