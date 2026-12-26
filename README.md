# Vulnérabilités belges

Site statique sur les vulnérabilités systémiques de la Belgique : dix-sept domaines, un dossier de onze pages sur la guerre hybride avec un registre d'incidents, leurs interactions, des scénarios, une table de correspondance avec les documents de départ, une page d'autocritique et une bibliographie complète. État des connaissances au 26 décembre 2026.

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
| `_atelier/pages_f.py`, `pages_g.py` | Dossier « guerre hybride », onze pages |
| `_atelier/incidents.py` | Registre des incidents : date, type, État, degré d'attribution, suite et sources |
| `_atelier/pages_c.py` | Accueil, interactions, autocritique |
| `_atelier/pages_e.py` | Scénarios et leviers, correspondance avec les documents de départ, méthode et glossaire, page de recherche |
| `_atelier/graphiques.py` | Schéma et graphiques |
| `_atelier/apercu.html` | Modèle de l'image de partage |
| `assets/` | Style, script, police et image de partage |
| `donnees/affirmations.csv` | Chiffres repères et liens entre domaines, avec leurs sources (généré) |
| `donnees/incidents.csv` | Registre des incidents (généré) |
| `donnees/recherche.json` | Index de la recherche interne (généré) |
| `sitemap.xml` | Plan du site pour les moteurs de recherche (généré) |

Une citation s'écrit `[[identifiant]]` ou `[[id1 id2]]`. La construction s'arrête si l'identifiant n'existe pas dans le registre, et signale les sources jamais citées.

### Ajouter un incident au registre

Ajoutez un appel à `_i(...)` dans `_atelier/incidents.py`, puis relancez la construction. Le tableau, le graphique, les totaux cités dans les pages, le fichier CSV et la recherche se mettent à jour seuls. Ne changez pas l'identifiant d'une ligne publiée : il sert de lien permanent.

### Image de partage

`assets/apercu.png` s'affiche quand un lien est partagé. Elle n'est pas régénérée par la construction. Pour la modifier, éditez `_atelier/apercu.html`, ouvrez la page avec un serveur local et enregistrez une capture de 1200 × 630 pixels.

### Moteurs de recherche

Le plan du site peut être déclaré dans Google Search Console à l'adresse https://ouaisfieu.github.io/target/sitemap.xml.

## Limites

Le site a été rédigé avec l'aide d'une intelligence artificielle. Vérifiez la source avant de citer un chiffre. Les biais et les lacunes connus sont décrits dans `critique.html`.

## Licences

La police Literata est distribuée sous licence SIL OFL (`assets/polices/LICENCE-OFL.txt`).
