#!/usr/bin/env python3
"""
Exemples de base avec Matplotlib
Illustre les concepts fondamentaux de la visualisation avec Matplotlib
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Configuration pour un meilleur rendu
plt.style.use('seaborn-v0_8')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

def exemple_graphique_ligne():
    """Exemple de graphique en ligne"""
    print("=== Graphique en ligne ===")
    
    # Données d'exemple
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    # Création du graphique
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, label='sin(x)', linewidth=2, color='blue')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Graphique en ligne - Fonction sinusoïdale')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def exemple_graphique_barres():
    """Exemple de graphique en barres"""
    print("=== Graphique en barres ===")
    
    # Données d'exemple
    categories = ['A', 'B', 'C', 'D', 'E']
    values = [23, 45, 56, 78, 32]
    
    # Création du graphique
    plt.figure(figsize=(10, 6))
    bars = plt.bar(categories, values, color=['red', 'green', 'blue', 'orange', 'purple'])
    plt.xlabel('Catégories')
    plt.ylabel('Valeurs')
    plt.title('Graphique en barres - Comparaison des catégories')
    
    # Ajout des valeurs sur les barres
    for bar, value in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                str(value), ha='center', va='bottom')
    
    plt.show()

def exemple_scatter_plot():
    """Exemple de nuage de points"""
    print("=== Nuage de points ===")
    
    # Données d'exemple
    np.random.seed(42)
    x = np.random.randn(100)
    y = 2 * x + np.random.randn(100)
    
    # Création du graphique
    plt.figure(figsize=(10, 6))
    plt.scatter(x, y, alpha=0.6, c='red', s=50)
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Nuage de points - Relation entre X et Y')
    plt.grid(True, alpha=0.3)
    plt.show()

def exemple_histogramme():
    """Exemple d'histogramme"""
    print("=== Histogramme ===")
    
    # Données d'exemple
    np.random.seed(42)
    data = np.random.normal(100, 15, 1000)
    
    # Création du graphique
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
    plt.xlabel('Valeurs')
    plt.ylabel('Fréquence')
    plt.title('Histogramme - Distribution des données')
    plt.grid(True, alpha=0.3)
    plt.show()

def exemple_graphiques_multiples():
    """Exemple de graphiques multiples"""
    print("=== Graphiques multiples ===")
    
    # Données d'exemple
    x = np.linspace(0, 2*np.pi, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)
    y3 = np.sin(x) * np.cos(x)
    
    # Création des sous-graphiques
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Graphiques multiples', fontsize=16)
    
    # Graphique 1
    axes[0, 0].plot(x, y1, 'b-', label='sin(x)')
    axes[0, 0].set_title('Sinus')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Graphique 2
    axes[0, 1].plot(x, y2, 'r-', label='cos(x)')
    axes[0, 1].set_title('Cosinus')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Graphique 3
    axes[1, 0].plot(x, y3, 'g-', label='sin(x)*cos(x)')
    axes[1, 0].set_title('Produit')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Graphique 4
    axes[1, 1].plot(x, y1, 'b-', label='sin(x)')
    axes[1, 1].plot(x, y2, 'r-', label='cos(x)')
    axes[1, 1].set_title('Superposition')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def exemple_customisation():
    """Exemple de customisation avancée"""
    print("=== Customisation avancée ===")
    
    # Données d'exemple
    x = np.linspace(0, 10, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)
    
    # Création du graphique avec customisation
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Lignes avec styles différents
    ax.plot(x, y1, 'b-', linewidth=3, label='sin(x)', alpha=0.8)
    ax.plot(x, y2, 'r--', linewidth=3, label='cos(x)', alpha=0.8)
    
    # Customisation des axes
    ax.set_xlabel('X (radians)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Y (amplitude)', fontsize=14, fontweight='bold')
    ax.set_title('Customisation avancée avec Matplotlib', fontsize=16, fontweight='bold')
    
    # Customisation de la grille
    ax.grid(True, linestyle='--', alpha=0.5, color='gray')
    ax.set_axisbelow(True)
    
    # Customisation de la légende
    ax.legend(loc='upper right', fontsize=12, framealpha=0.9)
    
    # Ajout d'annotations
    ax.annotate('Maximum', xy=(np.pi/2, 1), xytext=(np.pi/2 + 1, 1.2),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2),
                fontsize=12, color='blue')
    
    # Customisation des limites
    ax.set_xlim(0, 10)
    ax.set_ylim(-1.5, 1.5)
    
    # Ajout d'une ligne horizontale
    ax.axhline(y=0, color='black', linestyle='-', alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def main():
    """Fonction principale pour exécuter tous les exemples"""
    print("Exemples de base avec Matplotlib")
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
        
        exemple_customisation()
        
    except KeyboardInterrupt:
        print("\nExécution interrompue par l'utilisateur")
    except Exception as e:
        print(f"Erreur lors de l'exécution : {e}")

if __name__ == "__main__":
    main()
