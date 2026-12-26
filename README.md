# Vulnérabilités belges

Site statique sur les vulnérabilités systémiques de la Belgique : dix-sept domaines, leurs interactions, des scénarios, une table de correspondance avec les documents de départ, une page d'autocritique et une bibliographie complète. État des connaissances au 26 décembre 2026.

## Publier avec GitHub Pages

1. Fusionner cette version dans `main`.
2. Ouvrir **Settings > Pages**.
3. Choisir **Deploy from a branch**, puis `main` et `/ (root)`.

Le site sera servi sur https://ouaisfieu.github.io/target/. Une fois ces réglages faits, chaque fusion dans `main` met le site à jour. Aucune étape de compilation n'est nécessaire côté GitHub.

## Modifier le contenu

Les pages HTML à la racine sont générées. Modifiez les fichiers de `_atelier/`, puis relancez :

```sh
python3 _atelier/construire.py
```

Python 3.9 ou plus récent suffit, sans dépendance.

| Fichier | Contenu |
|---|---|
| `_atelier/sources.py` | Registre des sources : titre, éditeur, date, adresse, type, page ouverte ou non |
| `_atelier/pages_a.py`, `pages_b.py`, `pages_d.py` | Les dix-sept pages thématiques |
| `_atelier/pages_c.py` | Accueil, interactions, autocritique |
| `_atelier/pages_e.py` | Scénarios et leviers, correspondance avec les documents de départ |
| `_atelier/graphiques.py` | Schéma et graphiques |
| `assets/` | Style, script et police |
| `donnees/affirmations.csv` | Chiffres repères et liens entre domaines, avec leurs sources (généré) |

Une citation s'écrit `[[identifiant]]` ou `[[id1 id2]]`. La construction s'arrête si l'identifiant n'existe pas dans le registre, et signale les sources jamais citées.

## Limites

Le site a été rédigé avec l'aide d'une intelligence artificielle. Vérifiez la source avant de citer un chiffre. Les biais et les lacunes connus sont décrits dans `critique.html`.

## Licences

La police Literata est distribuée sous licence SIL OFL (`assets/polices/LICENCE-OFL.txt`).
