# Chapitre 4 - Adapter les variables aux types de données

## 4.1 Types de données : rappel et nuances

Avant de choisir les canaux visuels appropriés, il est crucial de bien comprendre les différents types de données et leurs caractéristiques.

### Données quantitatives

**Définition** : Valeurs numériques dont l'ordre naturel est adapté aux opérations mathématiques.

**Caractéristiques :**
- Possibilité d'additionner, soustraire, multiplier, diviser
- Ordre naturel clair
- Distances entre valeurs significatives

**Exemples :**
- Âge, salaire, température
- Nombre de ventes, population
- Revenus, dépenses

**Piège à éviter :** Un nombre n'est pas toujours quantitatif. Par exemple, les codes postaux sont des nombres, mais ils n'ont pas d'ordre naturel et ne permettent pas d'effectuer d'opérations mathématiques. Le code postal est donc une variable **nominale**.

### Données ordinales

**Définition** : Catégories avec un ordre naturel, mais sans possibilité d'opérations mathématiques.

**Caractéristiques :**
- Ordre naturel (du plus petit au plus grand)
- Pas d'opérations mathématiques possibles
- Distances entre catégories non définies

**Exemples :**
- Échelles de satisfaction (Très insatisfait, Insatisfait, Neutre, Satisfait, Très satisfait)
- Niveaux d'éducation (Primaire, Secondaire, Supérieur)
- Taille de vêtement (XS, S, M, L, XL)

### Données nominales

**Définition** : Catégories sans ordre naturel.

**Caractéristiques :**
- Pas d'ordre naturel
- Pas d'opérations mathématiques possibles
- Distinction par différence qualitative

**Exemples :**
- Couleur (rouge, vert, bleu)
- Sexe (homme, femme)
- Marque de voiture (Toyota, BMW, Mercedes)
- Code postal (75001, 75002, 75003)

## 4.2 Hiérarchie d'efficacité des canaux visuels

### Pour les données quantitatives

**Hiérarchie d'efficacité :**
1. **Position** (la plus efficace)
2. **Longueur** (extension de la position)
3. **Angle** (pour les graphiques en secteurs)
4. **Zone** (superficie des formes)
5. **Volume** (pour les graphiques 3D)
6. **Couleur** (densité, saturation)

**Exemples d'application :**
- **Position** : Graphique en barres, nuage de points
- **Longueur** : Histogrammes, barres horizontales
- **Angle** : Graphiques en secteurs (camemberts)
- **Zone** : Diagrammes en bulles

### Pour les données ordinales

**Hiérarchie d'efficacité :**
1. **Position** (la plus efficace)
2. **Densité** (intensité de la couleur)
3. **Saturation** (pureté de la couleur)
4. **Teinte** (couleur elle-même)
5. **Texture** (motifs visuels)

**Exemples d'application :**
- **Position** : Graphiques en barres ordonnées
- **Densité** : Cartes de chaleur avec intensité
- **Saturation** : Graphiques avec couleurs plus ou moins vives

### Pour les données nominales

**Hiérarchie d'efficacité :**
1. **Position** (la plus efficace)
2. **Couleur** (teinte)
3. **Forme** (géométrie des symboles)
4. **Texture** (motifs visuels)
5. **Connexion** (liens entre éléments)

**Exemples d'application :**
- **Position** : Graphiques en barres groupées
- **Couleur** : Nuages de points colorés par catégorie
- **Forme** : Symboles différents (cercles, carrés, triangles)

## 4.3 Exemples pratiques

### Exemple 1 : Ventes par région et produit

**Données :**
- Région (nominal) : Nord, Sud, Est, Ouest
- Produit (nominal) : A, B, C
- Ventes (quantitatif) : 100, 150, 200, etc.

**Choix des canaux :**
- **Région** : Position (axe X) ou couleur
- **Produit** : Position (axe X) ou couleur
- **Ventes** : Position (axe Y) ou longueur des barres

**Visualisation recommandée :** Graphique en barres groupées avec couleur pour différencier les produits.

### Exemple 2 : Satisfaction client par âge

**Données :**
- Âge (quantitatif) : 18, 25, 35, 45, 55, 65
- Satisfaction (ordinal) : Très insatisfait, Insatisfait, Neutre, Satisfait, Très satisfait
- Nombre de clients (quantitatif) : 50, 75, 100, etc.

**Choix des canaux :**
- **Âge** : Position (axe X)
- **Satisfaction** : Position (axe Y) ou couleur
- **Nombre** : Position (axe Y) ou taille des symboles

**Visualisation recommandée :** Graphique en barres empilées ou heatmap.

## 4.4 Pièges courants et solutions

### Piège 1 : Confondre nominal et ordinal

**Erreur :** Traiter des données nominales comme ordinales
**Exemple :** Utiliser une échelle de couleurs pour des marques de voiture
**Solution :** Utiliser des couleurs distinctes sans ordre

### Piège 2 : Surcharger avec trop de canaux

**Erreur :** Utiliser position + couleur + forme + taille simultanément
**Solution :** Limiter à 2-3 canaux maximum par graphique

### Piège 3 : Ignorer les limitations de perception

**Erreur :** Utiliser la forme pour des données quantitatives
**Solution :** Réserver la forme aux données nominales

### Piège 4 : Négliger l'accessibilité

**Erreur :** Utiliser uniquement la couleur pour transmettre l'information
**Solution :** Combiner couleur et forme, ou couleur et texture

## 4.5 Tableau de référence rapide

| Type de données | Meilleur canal | Second choix | Troisième choix | À éviter |
|----------------|----------------|--------------|-----------------|----------|
| **Quantitatif** | Position | Longueur | Angle, Zone | Forme, Texture |
| **Ordinal** | Position | Densité | Saturation | Forme, Volume |
| **Nominal** | Position | Couleur | Forme | Angle, Volume |

## Conclusion

L'adaptation des variables visuelles aux types de données est un art qui nécessite :

1. **Une compréhension claire** des types de données
2. **Une connaissance** de la hiérarchie d'efficacité des canaux
3. **Une pratique** régulière avec des exemples concrets
4. **Une attention** aux pièges courants

**Principe fondamental :** La position reste le canal le plus efficace pour tous les types de données, mais l'espace 2D est limité. Il faut donc choisir judicieusement quelles variables représenter par la position et quelles autres par des canaux alternatifs.

Dans le prochain chapitre, nous explorerons les tableaux et hiérarchies d'efficacité plus en détail, avec des exemples concrets de visualisations réussies.
