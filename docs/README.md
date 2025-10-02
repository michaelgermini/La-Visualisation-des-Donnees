# Documentation

Ce dossier contient la documentation complète du livre sur la visualisation des données.

## Structure

- `source/` - Sources de la documentation
- `build/` - Documentation générée (ignoré par Git)
- `conf.py` - Configuration Sphinx
- `index.rst` - Page d'accueil de la documentation

## Génération de la documentation

### Prérequis

```bash
pip install sphinx sphinx-rtd-theme
```

### Génération

```bash
# Générer la documentation HTML
sphinx-build -b html source build

# Générer la documentation PDF
sphinx-build -b latex source build
```

### Visualisation

Ouvrez `build/index.html` dans votre navigateur pour voir la documentation générée.

## Configuration

La configuration Sphinx se trouve dans `conf.py`. Vous pouvez modifier :
- Le titre et l'auteur
- Les extensions utilisées
- Le thème de la documentation
- Les options de build

## Ajout de contenu

Pour ajouter du contenu à la documentation :

1. Créez un nouveau fichier `.rst` dans le dossier `source/`
2. Ajoutez-le à `index.rst` dans la table des matières
3. Régénérez la documentation

## Thèmes disponibles

- `sphinx_rtd_theme` (par défaut) - Thème Read the Docs
- `sphinx_book_theme` - Thème moderne pour les livres
- `furo` - Thème moderne et élégant

Pour changer de thème, modifiez la variable `html_theme` dans `conf.py`.
