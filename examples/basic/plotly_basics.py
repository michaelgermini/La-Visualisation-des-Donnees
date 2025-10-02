#!/usr/bin/env python3
"""
Exemples de base avec Plotly
Illustre les concepts fondamentaux de la visualisation avec Plotly
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

def exemple_graphique_ligne():
    """Exemple de graphique en ligne avec Plotly"""
    print("=== Graphique en ligne interactif ===")
    
    # Données d'exemple
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    # Création du graphique
    fig = px.line(x=x, y=y, title="Graphique en ligne - Fonction sinusoïdale")
    fig.update_layout(
        xaxis_title="X",
        yaxis_title="Y",
        hovermode="x unified"
    )
    fig.show()

def exemple_graphique_barres():
    """Exemple de graphique en barres avec Plotly"""
    print("=== Graphique en barres interactif ===")
    
    # Données d'exemple
    categories = ['A', 'B', 'C', 'D', 'E']
    values = [23, 45, 56, 78, 32]
    
    # Création du graphique
    fig = px.bar(x=categories, y=values, title="Graphique en barres - Comparaison des catégories")
    fig.update_layout(
        xaxis_title="Catégories",
        yaxis_title="Valeurs"
    )
    fig.show()

def exemple_scatter_plot():
    """Exemple de nuage de points avec Plotly"""
    print("=== Nuage de points interactif ===")
    
    # Données d'exemple
    np.random.seed(42)
    x = np.random.randn(100)
    y = 2 * x + np.random.randn(100)
    colors = np.random.randn(100)
    
    # Création du graphique
    fig = px.scatter(x=x, y=y, color=colors, size=colors,
                     title="Nuage de points - Relation entre X et Y")
    fig.update_layout(
        xaxis_title="X",
        yaxis_title="Y"
    )
    fig.show()

def exemple_histogramme():
    """Exemple d'histogramme avec Plotly"""
    print("=== Histogramme interactif ===")
    
    # Données d'exemple
    np.random.seed(42)
    data = np.random.normal(100, 15, 1000)
    
    # Création du graphique
    fig = px.histogram(x=data, nbins=30, title="Histogramme - Distribution des données")
    fig.update_layout(
        xaxis_title="Valeurs",
        yaxis_title="Fréquence"
    )
    fig.show()

def exemple_graphiques_multiples():
    """Exemple de graphiques multiples avec Plotly"""
    print("=== Graphiques multiples ===")
    
    # Données d'exemple
    x = np.linspace(0, 2*np.pi, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)
    y3 = np.sin(x) * np.cos(x)
    
    # Création des sous-graphiques
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Sinus', 'Cosinus', 'Produit', 'Superposition'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Ajout des graphiques
    fig.add_trace(go.Scatter(x=x, y=y1, name='sin(x)', line=dict(color='blue')), row=1, col=1)
    fig.add_trace(go.Scatter(x=x, y=y2, name='cos(x)', line=dict(color='red')), row=1, col=2)
    fig.add_trace(go.Scatter(x=x, y=y3, name='sin(x)*cos(x)', line=dict(color='green')), row=2, col=1)
    fig.add_trace(go.Scatter(x=x, y=y1, name='sin(x)', line=dict(color='blue')), row=2, col=2)
    fig.add_trace(go.Scatter(x=x, y=y2, name='cos(x)', line=dict(color='red')), row=2, col=2)
    
    fig.update_layout(height=600, title_text="Graphiques multiples")
    fig.show()

def exemple_heatmap():
    """Exemple de heatmap avec Plotly"""
    print("=== Heatmap interactif ===")
    
    # Données d'exemple
    np.random.seed(42)
    data = np.random.randn(10, 10)
    
    # Création du graphique
    fig = px.imshow(data, title="Heatmap - Matrice de données")
    fig.show()

def exemple_3d():
    """Exemple de graphique 3D avec Plotly"""
    print("=== Graphique 3D interactif ===")
    
    # Données d'exemple
    x = np.linspace(-5, 5, 50)
    y = np.linspace(-5, 5, 50)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(np.sqrt(X**2 + Y**2))
    
    # Création du graphique
    fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y)])
    fig.update_layout(title="Surface 3D - Fonction sinusoïdale")
    fig.show()

def exemple_dataset_integre():
    """Exemple avec un dataset intégré de Plotly"""
    print("=== Dataset intégré - Gapminder ===")
    
    # Chargement du dataset
    df = px.data.gapminder()
    
    # Graphique en barres animé
    fig = px.bar(df, x="continent", y="pop", color="continent",
                 animation_frame="year", animation_group="country",
                 range_y=[0, 1000000000])
    fig.update_layout(title="Population par continent au fil du temps")
    fig.show()

def exemple_customisation():
    """Exemple de customisation avancée avec Plotly"""
    print("=== Customisation avancée ===")
    
    # Données d'exemple
    x = np.linspace(0, 10, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)
    
    # Création du graphique
    fig = go.Figure()
    
    # Ajout des traces
    fig.add_trace(go.Scatter(x=x, y=y1, name='sin(x)', 
                            line=dict(color='blue', width=3),
                            mode='lines+markers'))
    fig.add_trace(go.Scatter(x=x, y=y2, name='cos(x)', 
                            line=dict(color='red', width=3, dash='dash'),
                            mode='lines+markers'))
    
    # Customisation du layout
    fig.update_layout(
        title=dict(text="Customisation avancée avec Plotly", 
                  font=dict(size=20, color="darkblue")),
        xaxis=dict(title="X (radians)", titlefont=dict(size=14)),
        yaxis=dict(title="Y (amplitude)", titlefont=dict(size=14)),
        legend=dict(x=0.02, y=0.98),
        hovermode="x unified",
        template="plotly_white"
    )
    
    # Ajout d'annotations
    fig.add_annotation(x=np.pi/2, y=1, text="Maximum", 
                      showarrow=True, arrowhead=2, arrowsize=1,
                      arrowcolor="blue", arrowwidth=2)
    
    fig.show()

def exemple_interactivite():
    """Exemple d'interactivité avancée avec Plotly"""
    print("=== Interactivité avancée ===")
    
    # Données d'exemple
    np.random.seed(42)
    n_points = 100
    x = np.random.randn(n_points)
    y = np.random.randn(n_points)
    colors = np.random.randn(n_points)
    sizes = np.random.randint(10, 100, n_points)
    
    # Création du graphique
    fig = px.scatter(x=x, y=y, color=colors, size=sizes,
                     title="Nuage de points interactif avec couleurs et tailles",
                     labels={'x': 'X', 'y': 'Y', 'color': 'Couleur', 'size': 'Taille'})
    
    # Customisation des axes
    fig.update_layout(
        xaxis=dict(showgrid=True, gridwidth=1, gridcolor='lightgray'),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='lightgray'),
        plot_bgcolor='white'
    )
    
    # Ajout de boutons de contrôle
    fig.update_layout(
        updatemenus=[
            dict(
                type="buttons",
                direction="left",
                buttons=list([
                    dict(label="Zoom", method="relayout", args=["xaxis.autorange", True]),
                    dict(label="Reset", method="relayout", args=["xaxis.autorange", True, "yaxis.autorange", True])
                ]),
                pad={"r": 10, "t": 10},
                showactive=True,
                x=0.01,
                xanchor="left",
                y=1.02,
                yanchor="top"
            ),
        ]
    )
    
    fig.show()

def main():
    """Fonction principale pour exécuter tous les exemples"""
    print("Exemples de base avec Plotly")
    print("=" * 40)
    
    try:
        exemple_graphique_ligne()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_graphique_barres()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_scatter_plot()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_histogramme()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_graphiques_multiples()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_heatmap()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_3d()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_dataset_integre()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_customisation()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_interactivite()
        
    except KeyboardInterrupt:
        print("\nExécution interrompue par l'utilisateur")
    except Exception as e:
        print(f"Erreur lors de l'exécution : {e}")

if __name__ == "__main__":
    main()
