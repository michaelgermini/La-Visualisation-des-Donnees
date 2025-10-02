# Chapitre 3 - Les canaux d'encodage visuel

## 3.1 Définition

Chaque visualisation repose sur une idée simple : traduire une donnée en une caractéristique visuelle perceptible par l'œil humain. Ces caractéristiques sont appelées **variables visuelles** ou **canaux d'encodage visuel**.

### Qu'est-ce qu'un canal d'encodage visuel ?

Un canal d'encodage visuel est une propriété visuelle (position, taille, couleur, forme, etc.) utilisée pour représenter une dimension d'un jeu de données.

**Exemples :**
- La longueur d'une barre dans un histogramme encode une valeur numérique
- La couleur d'un point dans un nuage encode une catégorie
- La position d'un cercle sur un axe encode une mesure quantitative

> **Principe clé** : Plus le canal est intuitif et facile à interpréter, plus la visualisation est efficace.

## 3.2 Les 7 variables visuelles de Jacques Bertin

Jacques Bertin a identifié sept canaux fondamentaux :

### 1. Position
- **Définition** : Où l'élément est placé sur un axe ou une surface
- **Usage** : Puissant pour représenter des valeurs quantitatives
- **Exemple** : La position verticale d'un point sur un graphique montre une valeur numérique

### 2. Taille
- **Définition** : Grandeur relative d'un élément
- **Usage** : Permet de montrer des quantités ou des comparaisons
- **Exemple** : Diagrammes en bulles (plus la bulle est grande, plus la valeur est forte)

### 3. Forme
- **Définition** : Apparence géométrique de l'élément
- **Usage** : Efficace pour distinguer des catégories (nominales)
- **Exemple** : Cercles vs carrés pour comparer deux groupes

### 4. Teinte (couleur)
- **Définition** : Variation dans le spectre des couleurs
- **Usage** : Idéale pour différencier des catégories nominales
- **Exemple** : Rouge pour une équipe, bleu pour une autre

### 5. Valeur (luminosité de la couleur)
- **Définition** : Du clair au foncé
- **Usage** : Bonne pour indiquer une intensité (ordinale)
- **Exemple** : Cartes de chaleur (heatmaps)

### 6. Orientation
- **Définition** : Angle d'un symbole
- **Usage** : Rarement utilisée, mais utile pour montrer une direction
- **Exemple** : Flèches indiquant le vent sur une carte météo

### 7. Texture
- **Définition** : Motifs visuels (hachures, points, etc.)
- **Usage** : Utile pour distinguer des surfaces
- **Exemple** : Cartes anciennes différenciant les zones par hachures

## 3.3 Adapter les canaux aux types de données

Il existe trois grands types de données :

### Types de données

1. **Quantitatives** : valeurs numériques (âge, revenu)
2. **Ordinales** : catégories ordonnées (faible, moyen, élevé)
3. **Nominales** : catégories sans ordre (rouge, vert, bleu)

### Hiérarchie d'efficacité (d'après Mackinlay et Card)

| Type de données | Meilleur canal | Second choix | Troisième choix |
|----------------|----------------|--------------|-----------------|
| **Quantitatives** | Position | Longueur | Angle, Zone |
| **Ordinales** | Position | Densité | Saturation, Teinte |
| **Nominales** | Position | Couleur | Forme, Texture |

> **Principe fondamental** : Position est le canal le plus puissant pour tous les types, car l'œil humain est très sensible aux différences de placement.

## 3.4 Exemple concret

Prenons un jeu de données simple :
- **Âge** (quantitatif)
- **Satisfaction** (ordinale : faible, moyen, élevé)
- **Sexe** (nominal : homme/femme)

### Comment les représenter ?

- **L'âge** : axe horizontal (position)
- **La satisfaction** : intensité de la couleur (valeur)
- **Le sexe** : forme des symboles (cercle vs carré)

**Résultat** : un nuage de points multivarié où chaque point encode trois dimensions différentes de données.

## 3.5 Bonnes pratiques pour le choix des canaux

### Règles d'or

1. **Position d'abord** : Utilisez la position pour les variables les plus importantes
2. **Cohérence** : Utilisez le même canal pour le même type de variable
3. **Simplicité** : Évitez de surcharger avec trop de canaux différents
4. **Accessibilité** : Pensez aux daltoniens et aux contrastes

### Erreurs courantes à éviter

- Utiliser la couleur pour des variables quantitatives (préférer la position ou la taille)
- Mélanger les canaux sans logique claire
- Ignorer les limitations de perception humaine
- Négliger l'accessibilité

## Conclusion

Ce chapitre montre que la force d'une visualisation ne dépend pas seulement du type de graphique choisi (barres, courbes, etc.), mais surtout du choix judicieux des canaux visuels.

**Points clés à retenir :**
- Les 7 variables visuelles de Bertin sont les fondements de toute visualisation
- La position est le canal le plus efficace pour tous les types de données
- L'adaptation des canaux aux types de données est cruciale
- La simplicité et la cohérence sont essentielles

Dans le prochain chapitre, nous approfondirons l'adaptation des variables visuelles aux différents types de données avec des exemples pratiques.
