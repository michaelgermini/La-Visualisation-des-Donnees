#!/usr/bin/env python3
"""
Tests pour les exemples de visualisation
"""

import unittest
import sys
import os

# Ajouter le répertoire parent au path pour importer les modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

class TestExamples(unittest.TestCase):
    """Tests pour les exemples de visualisation"""
    
    def test_imports(self):
        """Test que tous les modules peuvent être importés"""
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            import plotly.express as px
            import pandas as pd
            import numpy as np
        except ImportError as e:
            self.fail(f"Impossible d'importer les modules requis : {e}")
    
    def test_data_files_exist(self):
        """Test que les fichiers de données existent"""
        data_files = [
            'examples/data/sample_data.csv',
            'examples/data/performance_data.csv',
            'examples/data/sample_data.json'
        ]
        
        for file_path in data_files:
            with self.subTest(file=file_path):
                self.assertTrue(os.path.exists(file_path), 
                              f"Le fichier {file_path} n'existe pas")
    
    def test_example_scripts_exist(self):
        """Test que les scripts d'exemple existent"""
        example_scripts = [
            'examples/basic/matplotlib_basics.py',
            'examples/basic/seaborn_basics.py',
            'examples/basic/plotly_basics.py'
        ]
        
        for script_path in example_scripts:
            with self.subTest(script=script_path):
                self.assertTrue(os.path.exists(script_path), 
                              f"Le script {script_path} n'existe pas")
    
    def test_data_loading(self):
        """Test que les données peuvent être chargées"""
        import pandas as pd
        import json
        
        # Test CSV
        try:
            df = pd.read_csv('examples/data/sample_data.csv')
            self.assertGreater(len(df), 0, "Le fichier CSV est vide")
        except Exception as e:
            self.fail(f"Impossible de charger le fichier CSV : {e}")
        
        # Test JSON
        try:
            with open('examples/data/sample_data.json', 'r') as f:
                data = json.load(f)
            self.assertIn('metadata', data, "Le fichier JSON ne contient pas de métadonnées")
        except Exception as e:
            self.fail(f"Impossible de charger le fichier JSON : {e}")

if __name__ == '__main__':
    unittest.main()
