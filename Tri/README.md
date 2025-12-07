# 📊 Projet: Comparaison d'Algorithmes de Tri

Ce projet implémente et compare 5 algorithmes de tri différents sur des jeux de données de tailles variées, avec export automatique en JSON et CSV.

## 🎯 Algorithmes Implémentés

### Algorithmes en C++ (optimisés avec -O3)
1. **Heap Sort** (🔴 Rouge) - Tri par tas utilisant une structure de tas binaire
2. **Counting Sort** (⚫ Noir) - Tri par comptage (efficace pour petites plages de valeurs)
3. **Radix Sort** (🔵 Bleu) - Tri par base avec gestion des nombres négatifs
4. **Shell Sort** (🟢 Vert) - Amélioration du tri par insertion avec des gaps

### Algorithme en Python
5. **Tim Sort** (🟡 Jaune) - Algorithme hybride (insertion + merge) utilisé par Python

## 🎨 Couleurs des Graphiques

Chaque algorithme est représenté par une couleur distinctive :
- 🔴 **Rouge** (#FF0000) - Heap Sort
- ⚫ **Noir** (#000000) - Counting Sort
- 🔵 **Bleu** (#0000FF) - Radix Sort
- 🟢 **Vert** (#00AA00) - Shell Sort
- 🟡 **Jaune** (#FFD700) - Tim Sort

## 📁 Structure du Projet

```
Projet/
├── Test_Cases/                    # Dossier contenant les jeux de tests
│   ├── 1000 Case Array.txt
│   ├── 2000 Case Array.txt
│   ├── 5000 Case Array.txt
│   ├── 10000 Case Array.txt
│   └── 100000 Case Array.txt
├── sorting_algorithms.cpp         # Implémentation C++ des 4 algorithmes
├── timsort_algorithm.py           # Implémentation Python de Tim Sort
├── run_tests.py                   # Script pour exécuter tous les tests
├── plot_results.py                # Script pour générer les graphiques
├── view_csv.py                    # Script pour visualiser le CSV
├── requirements.txt               # Dépendances Python
├── README.md                      # Ce fichier
├── run_all.bat                    # Script batch pour tout automatiser
├── results.json                   # Résultats au format JSON
├── results.csv                    # Résultats au format CSV ⭐ NOUVEAU
└── plots/                         # Dossier généré contenant les graphiques
```

## Prérequis

### Pour Windows (PowerShell):

1. **Compilateur C++**: MinGW-w64 avec g++
   - Télécharger depuis: https://sourceforge.net/projects/mingw-w64/
   - Ajouter le dossier `bin` au PATH système

2. **Python 3.7+**: 
   - Télécharger depuis: https://www.python.org/downloads/
   - S'assurer que Python est dans le PATH

3. **Bibliothèques Python**:
   ```powershell
   pip install -r requirements.txt
   ```

## Installation

1. Clonez ou téléchargez ce projet
2. Ouvrez PowerShell dans le dossier du projet
3. Installez les dépendances:
   ```powershell
   pip install -r requirements.txt
   ```

## 🚀 Utilisation

### Méthode 1: Script Automatique (Recommandé)

Exécutez simplement le fichier batch :
```powershell
.\run_all.bat
```

Ce script va automatiquement :
1. ✅ Compiler le code C++
2. ✅ Exécuter tous les algorithmes sur tous les test cases
3. ✅ Sauvegarder les résultats en JSON et CSV
4. ✅ Générer tous les graphiques comparatifs
5. ✅ Ouvrir le dossier avec les résultats

### Méthode 2: Scripts Individuels

```powershell
# Étape 1 : Exécuter les tests
python run_tests.py

# Étape 2 : Générer les graphiques
python plot_results.py

# Étape 3 : Visualiser le CSV (optionnel)
python view_csv.py
```

### Méthode 3: Tests Manuels

1. **Compiler le code C++**:
   ```powershell
   g++ -std=c++17 -O3 sorting_algorithms.cpp -o sorting_algorithms.exe
   ```

2. **Tester un algorithme C++**:
   ```powershell
   .\sorting_algorithms.exe heap "Test_Cases\1000 Case Array.txt"
   ```
   
   Algorithmes disponibles: `heap`, `counting`, `radix`, `shell`

3. **Tester Tim Sort (Python)**:
   ```powershell
   python timsort_algorithm.py "Test_Cases\1000 Case Array.txt"
   ```

## 📊 Formats de Sortie

### 1. Format JSON (`results.json`)
Fichier structuré contenant toutes les données de performance :
```json
{
  "algorithms": ["Heap Sort", "Counting Sort", ...],
  "test_cases": [1000, 2000, 5000, ...],
  "data": {
    "Heap Sort": [1.0, 1.0, 9.99, ...],
    ...
  }
}
```

### 2. Format CSV (`results.csv`) ⭐ NOUVEAU
Tableau compatible Excel/LibreOffice :
```csv
Taille du tableau (n),Heap Sort,Counting Sort,Radix Sort,Shell Sort,Tim Sort
1000,1.00,0.00,0.00,0.00,1.85
10000,1.00,0.00,0.93,1.00,34.20
...
```

### 3. Graphiques PNG (dossier `plots/`)
- **comparison_all.png** - Comparaison de tous les algorithmes avec couleurs distinctes
- **comparison_log.png** - Comparaison avec échelle logarithmique
- **comparison_bars.png** - Graphique à barres groupées
- **[algorithme].png** - 5 graphiques individuels par algorithme

## 📈 Graphiques Générés

Le script `plot_results.py` génère plusieurs types de visualisations dans le dossier `plots/`:

1. **comparison_all.png** - Comparaison de tous les algorithmes (échelle linéaire)
2. **comparison_log.png** - Comparaison avec échelle logarithmique
3. **comparison_bars.png** - Graphique à barres groupées
4. **heap_sort.png** - Performance individuelle de Heap Sort
5. **counting_sort.png** - Performance individuelle de Counting Sort
6. **radix_sort.png** - Performance individuelle de Radix Sort
7. **shell_sort.png** - Performance individuelle de Shell Sort
8. **tim_sort.png** - Performance individuelle de Tim Sort

## Complexités Théoriques

| Algorithme     | Meilleur Cas | Cas Moyen    | Pire Cas     | Espace    |
|----------------|--------------|--------------|--------------|-----------|
| Heap Sort      | O(n log n)   | O(n log n)   | O(n log n)   | O(1)      |
| Counting Sort  | O(n + k)     | O(n + k)     | O(n + k)     | O(n + k)  |
| Radix Sort     | O(d(n + k))  | O(d(n + k))  | O(d(n + k))  | O(n + k)  |
| Shell Sort     | O(n log n)   | O(n^(4/3))   | O(n^2)       | O(1)      |
| Tim Sort       | O(n)         | O(n log n)   | O(n log n)   | O(n)      |

*k = plage de valeurs, d = nombre de chiffres*

## Interprétation des Résultats

- **Counting Sort** est le plus rapide pour de petites plages de valeurs
- **Radix Sort** performe bien sur des entiers avec un nombre limité de chiffres
- **Heap Sort** offre une complexité garantie O(n log n)
- **Shell Sort** est efficace pour des tableaux de taille moyenne
- **Tim Sort** combine les avantages de l'insertion sort et du merge sort

## Notes Importantes

- Les temps d'exécution incluent uniquement l'algorithme de tri (pas la lecture des fichiers)
- Chaque algorithme vérifie que le tableau est correctement trié
- Les algorithmes C++ sont compilés avec `-O3` pour l'optimisation maximale
- Tim Sort en Python peut être plus lent en raison de l'interprétation Python

## Dépannage

### "g++ n'est pas reconnu"
→ Installer MinGW-w64 et ajouter son dossier `bin` au PATH système

### "python n'est pas reconnu"
→ Installer Python et cocher "Add Python to PATH" lors de l'installation

### Erreur de compilation C++
→ Vérifier que vous avez MinGW-w64 avec support C++17

### Graphiques ne s'affichent pas
→ Vérifier que matplotlib est installé: `pip install matplotlib`

## Auteur

Projet de comparaison d'algorithmes de tri pour M1 Data Science
