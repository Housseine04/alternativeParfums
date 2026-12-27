# [Catalogue des parfums Alternative](https://alternativeparfums.netlify.app/)

Recherche de correspondances entre un parfum et sa référence, dans les deux sens. Page statique, sans dépendance : Python 3 suffit pour la générer.

| Fichier | Rôle |
|---|---|
| `data.json` | Table extraite de alternativeparfum.fr |
| `marques.py` | Marques, déduites des noms (`?` = marque probable) |
| `template.html` | Page et moteur de recherche |
| `scrape.py` | Met à jour `data.json` |
| `build.py` | Génère `public/index.html` |

## Générer la page

```bash
python3 build.py data.json public/index.html
```

## Mettre à jour le catalogue

```bash
python3 scrape.py data.json
```

Netlify régénère la page à chaque push (`netlify.toml`).
