# Makefile pour le projet de visualisation des données

.PHONY: help install test clean docs examples

# Aide par défaut
help:
	@echo "Commandes disponibles :"
	@echo "  install    - Installer les dépendances"
	@echo "  test       - Exécuter les tests"
	@echo "  clean      - Nettoyer les fichiers temporaires"
	@echo "  docs       - Générer la documentation"
	@echo "  examples   - Exécuter les exemples"
	@echo "  format     - Formater le code"
	@echo "  lint       - Vérifier le code"

# Installation des dépendances
install:
	pip install -r requirements.txt

# Installation pour le développement
install-dev:
	pip install -r requirements.txt
	pip install -e .

# Exécution des tests
test:
	python -m pytest tests/ -v

# Nettoyage
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/
	rm -rf dist/
	rm -rf docs/_build/

# Génération de la documentation
docs:
	cd docs && sphinx-build -b html source _build

# Ouverture de la documentation
docs-open:
	cd docs && sphinx-build -b html source _build
	open docs/_build/index.html

# Exécution des exemples
examples:
	@echo "Exécution des exemples de base..."
	python examples/basic/matplotlib_basics.py
	python examples/basic/seaborn_basics.py
	python examples/basic/plotly_basics.py

# Formatage du code
format:
	black .
	isort .

# Vérification du code
lint:
	flake8 .
	black --check .
	isort --check-only .

# Installation complète
setup: install-dev
	@echo "Installation terminée !"
	@echo "Pour exécuter les exemples : make examples"
	@echo "Pour générer la documentation : make docs"

# Déploiement
deploy: clean
	python setup.py sdist bdist_wheel
	twine upload dist/*

# Mise à jour des dépendances
update:
	pip install --upgrade -r requirements.txt

# Vérification de la qualité
quality: lint test
	@echo "Vérification de la qualité terminée !"

# Génération du rapport de couverture
coverage:
	python -m pytest --cov=. --cov-report=html tests/
	open htmlcov/index.html

# Installation des hooks Git
install-hooks:
	pre-commit install

# Exécution des hooks
hooks:
	pre-commit run --all-files
