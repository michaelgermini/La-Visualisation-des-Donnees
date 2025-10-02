# Exemples de code

Ce dossier contient des exemples de code Python pour illustrer les concepts du livre.

## Structure

```
examples/
├── README.md              # Ce fichier
├── basic/                 # Exemples de base
│   ├── matplotlib_basics.py
│   ├── seaborn_basics.py
│   └── plotly_basics.py
├── interactive/           # Exemples interactifs
│   ├── dash_dashboard.py
│   ├── streamlit_app.py
│   └── bokeh_server.py
├── advanced/              # Exemples avancés
│   ├── multivariate.py
│   ├── big_data.py
│   └── real_time.py
└── data/                  # Données d'exemple
    ├── sales_data.csv
    ├── performance_data.csv
    └── sample_data.json
```

## Utilisation

### Prérequis

```bash
pip install -r requirements.txt
```

### Exécution des exemples

```bash
# Exemples de base
python examples/basic/matplotlib_basics.py
python examples/basic/seaborn_basics.py
python examples/basic/plotly_basics.py

# Exemples interactifs
python examples/interactive/dash_dashboard.py
streamlit run examples/interactive/streamlit_app.py

# Exemples avancés
python examples/advanced/multivariate.py
python examples/advanced/big_data.py
```

## Exemples disponibles

### Exemples de base
- **matplotlib_basics.py** : Graphiques statiques avec Matplotlib
- **seaborn_basics.py** : Visualisations statistiques avec Seaborn
- **plotly_basics.py** : Graphiques interactifs avec Plotly

### Exemples interactifs
- **dash_dashboard.py** : Dashboard interactif avec Dash
- **streamlit_app.py** : Application Streamlit
- **bokeh_server.py** : Serveur Bokeh avec widgets

### Exemples avancés
- **multivariate.py** : Visualisations multivariées
- **big_data.py** : Traitement de grandes données
- **real_time.py** : Visualisation en temps réel

## Données d'exemple

Les fichiers de données sont fournis pour tester les exemples :
- `sales_data.csv` : Données de ventes
- `performance_data.csv` : Données de performance
- `sample_data.json` : Données d'exemple au format JSON

## Personnalisation

Vous pouvez modifier les exemples pour :
- Changer les données
- Ajuster les couleurs et styles
- Modifier les paramètres d'interactivité
- Adapter aux besoins spécifiques

## Contribution

Pour ajouter de nouveaux exemples :
1. Créez un nouveau fichier Python
2. Ajoutez des commentaires explicatifs
3. Incluez des données d'exemple si nécessaire
4. Mettez à jour ce README

## Support

Si vous rencontrez des problèmes avec les exemples :
1. Vérifiez que toutes les dépendances sont installées
2. Consultez la documentation des bibliothèques
3. Créez une issue sur GitHub
4. Consultez les ressources du livre
