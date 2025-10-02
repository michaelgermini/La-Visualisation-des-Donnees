# Chapitre 8 - Bonnes pratiques en visualisation

## 8.1 Introduction

Maintenant que nous avons exploré les fondements théoriques et les exemples historiques, il est temps de nous concentrer sur les bonnes pratiques modernes en visualisation des données. Ces pratiques s'appuient sur les principes théoriques tout en intégrant les possibilités technologiques actuelles.

## 8.2 Clarté et simplicité

### Principe fondamental

Un graphique doit révéler l'information, pas la masquer. Trop d'éléments graphiques peuvent détourner l'attention du message essentiel.

### Règles d'or

1. **Moins c'est mieux** : Éliminer tout élément décoratif superflu ("chartjunk")
2. **Un message, un graphique** : Éviter de vouloir montrer trop d'idées dans une seule figure
3. **Hiérarchie visuelle claire** : Les éléments importants doivent être immédiatement visibles
4. **Lisibilité** : Titres explicites, axes clairs, légendes concises

### Data-ink ratio

**Concept de Tufte :** La proportion d'encre utilisée pour représenter réellement les données, plutôt que des artifices décoratifs.

**Objectif :** Maximiser cette proportion pour une efficacité maximale.

## 8.3 Choix des échelles et représentations

### Importance des échelles

Un graphique peut être trompeur si l'échelle n'est pas choisie correctement.

### Exemples d'erreurs courantes

**Axe tronqué :** Commencer un axe Y à 50 au lieu de 0 peut exagérer une différence
**Échelle logarithmique :** Utile pour comparer des données très dispersées
**Proportions :** Un camembert doit toujours représenter une somme de 100%

### Règle d'or

Choisir l'échelle qui reflète fidèlement la réalité et facilite l'interprétation, sans manipuler la perception.

## 8.4 Couleurs et accessibilité

### Bonnes pratiques pour les couleurs

**Palette cohérente :** Utiliser une palette harmonieuse plutôt que l'arc-en-ciel par défaut
**Contraste suffisant :** Assurer la lisibilité avec des contrastes appropriés
**Cohérence culturelle :** Harmoniser avec la culture et le contexte

### Accessibilité

**Daltonisme :** Éviter de transmettre l'information uniquement par la couleur
**Contraste :** Privilégier des contrastes suffisants pour assurer la lisibilité
**Alternatives :** Combiner couleur et forme, ou couleur et texture

### Palettes recommandées

**Séquentielles :** Pour les données ordinales (du clair au foncé)
**Divergentes :** Pour les données avec point central (chaud/froid)
**Catégorielles :** Pour les données nominales (couleurs distinctes)

## 8.5 Éthique et intégrité

### Responsabilité du data-analyst

La visualisation n'est pas seulement technique, elle est aussi éthique. Un graphique peut orienter l'opinion.

### Erreurs (ou manipulations) fréquentes

**Axe tronqué :** Pour amplifier une variation
**3D inutile :** Qui déforme la perception des valeurs
**Proportions trompeuses :** Camemberts mal calibrés
**Sélection biaisée :** Choisir seulement une partie des données

### Principes éthiques

1. **Fidélité** : Représenter les données de manière fidèle
2. **Clarté** : Rendre l'information compréhensible
3. **Honnêteté** : Ne pas manipuler la perception
4. **Transparence** : Indiquer les sources et méthodes

## 8.6 Perception visuelle et cognition

### Attributs pré-attentifs

L'être humain perçoit naturellement certaines différences visuelles plus vite que d'autres.

**Hiérarchie d'efficacité :**
1. **Position** (la plus forte)
2. **Longueur**
3. **Couleur**
4. **Forme**
5. **Orientation et mouvement**

### Applications pratiques

**Mise en évidence :** Utiliser les attributs pré-attentifs pour attirer l'attention
**Hiérarchie visuelle :** Organiser l'information selon l'importance
**Cohérence :** Utiliser les mêmes attributs pour les mêmes types d'information

## 8.7 Outils et technologies

### Choix des outils

**Python :** Matplotlib, Seaborn, Plotly
**R :** ggplot2
**JavaScript :** D3.js, Chart.js
**Logiciels :** Tableau, Power BI, Looker Studio

### Critères de choix

1. **Public cible** : Technique vs non-technique
2. **Type de visualisation** : Statique vs interactive
3. **Contraintes techniques** : Performance, intégration
4. **Budget** : Gratuit vs payant

## 8.8 Workflow de création

### Étapes recommandées

1. **Comprendre les données** : Types, relations, objectifs
2. **Choisir le type de graphique** : Selon les variables et l'objectif
3. **Sélectionner les canaux visuels** : Selon les hiérarchies d'efficacité
4. **Créer une première version** : Simple et claire
5. **Tester et itérer** : Améliorer selon les retours
6. **Valider l'accessibilité** : Vérifier la lisibilité pour tous

### Questions à se poser

- Quel est l'objectif de cette visualisation ?
- Qui est le public cible ?
- Quelles variables sont les plus importantes ?
- Comment éviter la surcharge visuelle ?
- L'information est-elle accessible à tous ?

## 8.9 Exemples de bonnes pratiques

### Dashboard de ventes

**Variables :** Ventes, produits, régions, périodes
**Canaux :** Position pour ventes et temps, couleur pour régions, forme pour produits
**Principe :** Hiérarchie claire avec les KPI principaux en évidence

### Analyse de performance

**Variables :** Performance, équipes, périodes
**Canaux :** Position pour performance et temps, couleur pour équipes
**Principe :** Simplicité avec focus sur les tendances

## Conclusion

Les bonnes pratiques en visualisation combinent théorie solide, technique appropriée et éthique professionnelle.

**Points clés à retenir :**
- La clarté et la simplicité sont essentielles
- Les échelles doivent refléter fidèlement la réalité
- L'accessibilité est une responsabilité
- L'éthique guide les choix techniques

**Principe fondamental :** Une visualisation efficace communique clairement, honnêtement et de manière accessible.

Dans le prochain chapitre, nous explorerons les écueils à éviter pour créer des visualisations efficaces.
