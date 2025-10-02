#!/usr/bin/env python3
"""
Exemples de base avec Seaborn
Illustre les concepts fondamentaux de la visualisation avec Seaborn
"""

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Configuration pour un meilleur rendu
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def exemple_dataset_integre():
    """Exemple avec un dataset intégré de Seaborn"""
    print("=== Dataset intégré - Tips ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    print(f"Dataset tips : {tips.shape}")
    print(tips.head())
    
    # Graphique en barres
    plt.figure(figsize=(12, 6))
    sns.barplot(x="day", y="total_bill", data=tips, hue="sex")
    plt.title("Total des factures par jour et par sexe")
    plt.show()

def exemple_scatter_plot():
    """Exemple de nuage de points avec Seaborn"""
    print("=== Nuage de points - Scatter plot ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Nuage de points simple
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x="total_bill", y="tip", data=tips, hue="time", size="size")
    plt.title("Relation entre facture totale et pourboire")
    plt.show()

def exemple_histogramme():
    """Exemple d'histogramme avec Seaborn"""
    print("=== Histogramme - Distribution ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Histogramme simple
    plt.figure(figsize=(10, 6))
    sns.histplot(data=tips, x="total_bill", hue="time", multiple="stack")
    plt.title("Distribution des factures totales par moment")
    plt.show()

def exemple_boxplot():
    """Exemple de boxplot avec Seaborn"""
    print("=== Boxplot - Comparaison des distributions ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Boxplot
    plt.figure(figsize=(12, 6))
    sns.boxplot(x="day", y="total_bill", data=tips, hue="time")
    plt.title("Distribution des factures par jour et moment")
    plt.show()

def exemple_heatmap():
    """Exemple de heatmap avec Seaborn"""
    print("=== Heatmap - Matrice de corrélation ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Calcul de la matrice de corrélation
    numeric_cols = tips.select_dtypes(include=[np.number]).columns
    corr_matrix = tips[numeric_cols].corr()
    
    # Heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", center=0)
    plt.title("Matrice de corrélation")
    plt.show()

def exemple_pairplot():
    """Exemple de pairplot avec Seaborn"""
    print("=== Pairplot - Relations multiples ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Sélection des colonnes numériques
    numeric_cols = tips.select_dtypes(include=[np.number]).columns
    
    # Pairplot
    sns.pairplot(tips[numeric_cols], diag_kind="hist")
    plt.suptitle("Relations entre toutes les variables numériques", y=1.02)
    plt.show()

def exemple_violin_plot():
    """Exemple de violin plot avec Seaborn"""
    print("=== Violin plot - Distribution détaillée ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Violin plot
    plt.figure(figsize=(12, 6))
    sns.violinplot(x="day", y="total_bill", data=tips, hue="time", split=True)
    plt.title("Distribution détaillée des factures par jour et moment")
    plt.show()

def exemple_regression():
    """Exemple de graphique de régression avec Seaborn"""
    print("=== Graphique de régression ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Graphique de régression
    plt.figure(figsize=(10, 6))
    sns.regplot(x="total_bill", y="tip", data=tips, scatter_kws={"alpha": 0.6})
    plt.title("Relation linéaire entre facture totale et pourboire")
    plt.show()

def exemple_facet_grid():
    """Exemple de FacetGrid avec Seaborn"""
    print("=== FacetGrid - Graphiques multiples ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # FacetGrid
    g = sns.FacetGrid(tips, col="time", row="sex", height=4)
    g.map(sns.scatterplot, "total_bill", "tip")
    g.add_legend()
    plt.suptitle("Relation facture-pourboire par moment et sexe", y=1.02)
    plt.show()

def exemple_customisation():
    """Exemple de customisation avancée avec Seaborn"""
    print("=== Customisation avancée ===")
    
    # Chargement du dataset
    tips = sns.load_dataset("tips")
    
    # Configuration du style
    sns.set_style("whitegrid")
    sns.set_palette("Set2")
    
    # Création du graphique
    plt.figure(figsize=(12, 8))
    
    # Graphique principal
    ax = sns.barplot(x="day", y="total_bill", data=tips, hue="time", 
                     capsize=0.1, errwidth=2)
    
    # Customisation
    ax.set_title("Factures moyennes par jour et moment", fontsize=16, fontweight='bold')
    ax.set_xlabel("Jour de la semaine", fontsize=12, fontweight='bold')
    ax.set_ylabel("Facture totale ($)", fontsize=12, fontweight='bold')
    
    # Rotation des étiquettes
    plt.xticks(rotation=45)
    
    # Légende
    plt.legend(title="Moment", title_fontsize=12, fontsize=10)
    
    # Grille
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def main():
    """Fonction principale pour exécuter tous les exemples"""
    print("Exemples de base avec Seaborn")
    print("=" * 40)
    
    try:
        exemple_dataset_integre()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_scatter_plot()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_histogramme()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_boxplot()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_heatmap()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_pairplot()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_violin_plot()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_regression()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_facet_grid()
        input("Appuyez sur Entrée pour continuer...")
        
        exemple_customisation()
        
    except KeyboardInterrupt:
        print("\nExécution interrompue par l'utilisateur")
    except Exception as e:
        print(f"Erreur lors de l'exécution : {e}")

if __name__ == "__main__":
    main()
