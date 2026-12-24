# Computational Techniques for Smart Manufacturing in Industry 5.0: Methods and Applications

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

Sous la direction de · Kim Phuc Tran · Zhenglei He  
CRC Press · 2025

[Fiche de l’ouvrage chez CRC Press](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) · [Lancer l’expérience](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=fr) · [Modèle Python](lab.py) · [Exercices](EXERCISES.md) · [BibTeX](book.bib)

## Quel retard accepteriez-vous pour espacer les tâches pénibles ?

Six commandes passent par un même poste de travail. Chaque changement de famille de produits prend du temps. Examinez les 720 séquences possibles et comparez la meilleure pour chaque nombre de paires de tâches pénibles consécutives.

[![Aperçu de l’expérience avec les réglages initiaux](preview.webp)](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=fr)

Pour une pénalité de six unités, la séquence retenue est ADBECF. La somme des retards vaut quatre unités et aucune tâche pénible ne suit immédiatement une autre tâche pénible.

Trouvez la plus petite pénalité qui modifie l’ordre optimal. Comparez l’heure de fin de la séquence et la somme des retards. Ces indicateurs mesurent des coûts différents.

## Reproduire l’exemple

[Téléchargez l’atelier](https://github.com/kimphuctran/computational-techniques-industry-5/archive/refs/heads/master.zip), décompressez l’archive et ouvrez un terminal dans le dossier contenant `lab.py`. Utilisez Python 3.10 ou une version ultérieure. Le modèle repose uniquement sur la bibliothèque standard.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Pour travailler hors ligne, ouvrez `index.html`. Choisissez **Fixer la référence**, déplacez un curseur et comparez les nouvelles barres aux traits noirs. Le volet **Reproduire cette configuration en Python** indique la commande correspondant aux valeurs choisies. Le fichier CSV conserve les résultats sans arrondi.

Pour recalculer toutes les configurations et reconstruire `index.html`, lancez `python tools/build.py` à la racine du dépôt. Le script lit les [données bibliographiques](book.json) et exécute `lab.py` pour chaque configuration.

## Notice bibliographique

ISBN imprimé 978-1-032-50620-3 · ISBN numérique 978-1-003-39932-2 · [DOI 10.1201/9781003399322](https://doi.org/10.1201/9781003399322)

Les noms indiqués sont ceux des responsables de l’ouvrage. Cet exemple pédagogique indépendant utilise des données simulées. Il ne reproduit ni le texte du livre ni les résultats de ses chapitres.

[Tous les ateliers](https://kimphuctran.github.io/book-labs/?lang=fr) · [Livres et actes de conférences](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
