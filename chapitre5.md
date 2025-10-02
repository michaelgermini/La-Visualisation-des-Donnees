# Chapitre 5 - Tableaux et hiérarchie d'efficacité

## 5.1 Introduction aux hiérarchies d'efficacité

Les chercheurs en visualisation, notamment **Jock D. Mackinlay** et **Stuart Card**, ont établi des hiérarchies d'efficacité pour les canaux visuels selon les types de données. Ces hiérarchies sont basées sur des études de perception humaine et d'efficacité cognitive.

### Principe fondamental

La hiérarchie d'efficacité indique dans quel ordre les canaux visuels sont perçus et interprétés par l'œil humain. Plus un canal est haut dans la hiérarchie, plus il est efficace pour transmettre l'information.

## 5.2 Hiérarchie pour les données quantitatives

### Classement complet (du plus efficace au moins efficace)

1. **Position** - La plus efficace pour tous les types
2. **Longueur** - Extension de la position, très intuitive
3. **Angle** - Efficace pour les proportions (graphiques en secteurs)
4. **Pente** - Utile pour les tendances temporelles
5. **Zone** - Bonne pour les comparaisons de surfaces
6. **Volume** - Efficace mais limitée aux graphiques 3D
7. **Densité** - Utile pour les cartes de chaleur
8. **Saturation** - Bonne pour les intensités
9. **Teinte** - Moins efficace pour les quantités
10. **Texture** - Peu efficace pour les données quantitatives
11. **Connexion** - Spécialisée pour les réseaux
12. **Endiguement** - Spécialisée pour les zones
13. **Forme** - Inefficace pour les données quantitatives

### Exemples d'application

**Position :** Graphiques en barres, nuages de points
**Longueur :** Histogrammes, barres horizontales
**Angle :** Graphiques en secteurs (camemberts)
**Zone :** Diagrammes en bulles
**Volume :** Graphiques 3D (à utiliser avec parcimonie)

## 5.3 Hiérarchie pour les données ordinales

### Classement complet

1. **Position** - Toujours la plus efficace
2. **Densité** - Excellente pour les intensités
3. **Saturation** - Bonne pour les niveaux
4. **Teinte** - Efficace pour les catégories ordonnées
5. **Texture** - Utile pour les surfaces
6. **Connexion** - Spécialisée pour les relations
7. **Endiguement** - Spécialisée pour les zones
8. **Longueur** - Moins efficace que pour les quantitatifs
9. **Angle** - Peu efficace pour les ordres
10. **Pente** - Spécialisée pour les tendances
11. **Zone** - Moins efficace que pour les quantitatifs
12. **Volume** - Limité aux 3D
13. **Forme** - Inefficace pour les ordres

### Exemples d'application

**Position :** Graphiques en barres ordonnées
**Densité :** Cartes de chaleur avec intensité
**Saturation :** Graphiques avec couleurs plus ou moins vives
**Teinte :** Échelles de couleurs ordonnées

## 5.4 Hiérarchie pour les données nominales

### Classement complet

1. **Position** - Toujours la plus efficace
2. **Teinte** - Excellente pour distinguer les catégories
3. **Texture** - Bonne pour les surfaces
4. **Connexion** - Spécialisée pour les réseaux
5. **Endiguement** - Spécialisée pour les zones
6. **Densité** - Utile pour les intensités
7. **Saturation** - Bonne pour les variations
8. **Forme** - Efficace pour les symboles
9. **Longueur** - Moins efficace que pour les quantitatifs
10. **Angle** - Peu efficace pour les catégories
11. **Pente** - Spécialisée pour les tendances
12. **Zone** - Moins efficace que pour les quantitatifs
13. **Volume** - Limité aux 3D

### Exemples d'application

**Position :** Graphiques en barres groupées
**Teinte :** Nuages de points colorés par catégorie
**Forme :** Symboles différents (cercles, carrés, triangles)
**Texture :** Motifs différents pour les surfaces

## 5.5 Tableau synthétique de référence

| Rang | Quantitatif | Ordinal | Nominal |
|------|-------------|---------|---------|
| 1 | Position | Position | Position |
| 2 | Longueur | Densité | Teinte |
| 3 | Angle | Saturation | Texture |
| 4 | Pente | Teinte | Connexion |
| 5 | Zone | Texture | Endiguement |
| 6 | Volume | Connexion | Densité |
| 7 | Densité | Endiguement | Saturation |
| 8 | Saturation | Longueur | Forme |
| 9 | Teinte | Angle | Longueur |
| 10 | Texture | Pente | Angle |
| 11 | Connexion | Zone | Pente |
| 12 | Endiguement | Volume | Zone |
| 13 | Forme | Forme | Volume |

## 5.6 Points clés sur ces classements

### Règles générales

1. **Position règne en maître** : La position est la meilleure option pour tous les types de variables
2. **Espace limité** : Dans un environnement 2D, la position est limitée (généralement 2 axes)
3. **Choix stratégique** : Il faut choisir soigneusement quelles variables représenter par la position
4. **Hiérarchie après position** : L'ordre change selon le type de variable

### Implications pratiques

**Pour les quantitatifs :**
- Longueur est une extension de la position, particulièrement utile pour les comparaisons
- Angle et zone sont efficaces pour les proportions
- Éviter la forme et la texture

**Pour les ordinaux :**
- Densité et saturation sont idéales car les spectateurs n'ont pas besoin de valeurs exactes
- Teinte fonctionne bien pour les catégories ordonnées
- Éviter la forme et le volume

**Pour les nominaux :**
- Teinte et forme fonctionnent bien pour distinguer les catégories
- Texture et connexion sont utiles pour les relations
- Éviter l'angle et le volume

## 5.7 Exemples d'application pratique

### Exemple 1 : Dashboard de ventes

**Variables :**
- Ventes (quantitatif) → Position (axe Y)
- Produit (nominal) → Position (axe X) + Couleur
- Région (nominal) → Forme des symboles
- Période (ordinal) → Saturation de la couleur

### Exemple 2 : Analyse de satisfaction

**Variables :**
- Niveau de satisfaction (ordinal) → Position (axe Y)
- Département (nominal) → Position (axe X) + Couleur
- Nombre d'employés (quantitatif) → Taille des symboles

## Conclusion

La compréhension des hiérarchies d'efficacité est cruciale pour créer des visualisations efficaces. Ces hiérarchies nous guident dans le choix des canaux visuels appropriés selon le type de données.

**Points clés à retenir :**
- La position est toujours le canal le plus efficace
- L'espace 2D limite l'utilisation de la position
- Les hiérarchies diffèrent selon le type de données
- Le choix des canaux doit être stratégique et cohérent

Dans le prochain chapitre, nous explorerons la carte de Minard, un exemple magistral d'application de ces principes théoriques.
