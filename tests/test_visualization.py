#!/usr/bin/env python3
"""
Tests pour les fonctions de visualisation
"""

import unittest
import sys
import os
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import pandas as pd
import numpy as np

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

class TestVisualization(unittest.TestCase):
    """Tests pour les fonctions de visualisation"""
    
    def setUp(self):
        """Configuration des tests"""
        # Données de test
        self.test_data = pd.DataFrame({
            'x': [1, 2, 3, 4, 5],
            'y': [2, 4, 6, 8, 10],
            'category': ['A', 'B', 'A', 'B', 'A']
        })
    
    def test_matplotlib_basic(self):
        """Test des fonctionnalités de base de Matplotlib"""
        fig, ax = plt.subplots()
        ax.plot(self.test_data['x'], self.test_data['y'])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_title('Test Matplotlib')
        
        # Vérifier que le graphique peut être créé
        self.assertIsNotNone(fig)
        self.assertIsNotNone(ax)
        
        plt.close(fig)
    
    def test_seaborn_basic(self):
        """Test des fonctionnalités de base de Seaborn"""
        fig, ax = plt.subplots()
        sns.scatterplot(data=self.test_data, x='x', y='y', hue='category', ax=ax)
        ax.set_title('Test Seaborn')
        
        # Vérifier que le graphique peut être créé
        self.assertIsNotNone(fig)
        self.assertIsNotNone(ax)
        
        plt.close(fig)
    
    def test_plotly_basic(self):
        """Test des fonctionnalités de base de Plotly"""
        fig = px.scatter(self.test_data, x='x', y='y', color='category',
                        title='Test Plotly')
        
        # Vérifier que le graphique peut être créé
        self.assertIsNotNone(fig)
        self.assertIn('data', fig.to_dict())
    
    def test_data_types(self):
        """Test que les types de données sont corrects"""
        # Test des types de colonnes
        self.assertEqual(self.test_data['x'].dtype, 'int64')
        self.assertEqual(self.test_data['y'].dtype, 'int64')
        self.assertEqual(self.test_data['category'].dtype, 'object')
    
    def test_data_quality(self):
        """Test de la qualité des données"""
        # Pas de valeurs manquantes
        self.assertFalse(self.test_data.isnull().any().any())
        
        # Pas de doublons
        self.assertFalse(self.test_data.duplicated().any())
        
        # Données cohérentes
        self.assertTrue((self.test_data['y'] == 2 * self.test_data['x']).all())
    
    def test_visualization_parameters(self):
        """Test des paramètres de visualisation"""
        # Test des couleurs
        colors = ['red', 'blue', 'green']
        for color in colors:
            fig, ax = plt.subplots()
            ax.plot(self.test_data['x'], self.test_data['y'], color=color)
            plt.close(fig)
        
        # Test des styles
        styles = ['-', '--', '-.', ':']
        for style in styles:
            fig, ax = plt.subplots()
            ax.plot(self.test_data['x'], self.test_data['y'], linestyle=style)
            plt.close(fig)
    
    def test_interactive_features(self):
        """Test des fonctionnalités interactives"""
        # Test Plotly interactif
        fig = px.scatter(self.test_data, x='x', y='y', color='category')
        
        # Vérifier que les fonctionnalités interactives sont présentes
        fig_dict = fig.to_dict()
        self.assertIn('layout', fig_dict)
        self.assertIn('data', fig_dict)
    
    def test_error_handling(self):
        """Test de la gestion des erreurs"""
        # Test avec des données invalides
        invalid_data = pd.DataFrame({
            'x': [1, 2, np.nan, 4, 5],
            'y': [2, 4, 6, 8, 10]
        })
        
        # Le graphique doit pouvoir être créé même avec des NaN
        fig, ax = plt.subplots()
        ax.plot(invalid_data['x'], invalid_data['y'])
        plt.close(fig)
    
    def test_performance(self):
        """Test de performance avec des données volumineuses"""
        # Création de données volumineuses
        large_data = pd.DataFrame({
            'x': np.random.randn(1000),
            'y': np.random.randn(1000),
            'category': np.random.choice(['A', 'B', 'C'], 1000)
        })
        
        # Test que les graphiques peuvent être créés rapidement
        import time
        start_time = time.time()
        
        fig, ax = plt.subplots()
        ax.scatter(large_data['x'], large_data['y'])
        plt.close(fig)
        
        end_time = time.time()
        self.assertLess(end_time - start_time, 5, "La création du graphique prend trop de temps")

if __name__ == '__main__':
    unittest.main()
