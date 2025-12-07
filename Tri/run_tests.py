import subprocess
import os
import json
import csv
import sys
from pathlib import Path

# Configuration
TEST_CASES_DIR = "Test_Cases"
CPP_EXECUTABLE = "sorting_algorithms.exe"
CPP_SOURCE = "sorting_algorithms.cpp"
PYTHON_TIMSORT = "timsort_algorithm.py"
RESULTS_FILE = "results.json"
RESULTS_CSV = "results.csv"

# Algorithmes à tester
CPP_ALGORITHMS = ["heap", "counting", "radix", "shell"]
ALGORITHM_NAMES = {
    "heap": "Heap Sort",
    "counting": "Counting Sort",
    "radix": "Radix Sort",
    "shell": "Shell Sort",
    "timsort": "Tim Sort"
}

def compile_cpp():
    """Compile le fichier C++"""
    print("Compilation du code C++...")
    try:
        result = subprocess.run(
            ["g++", "-std=c++17", "-O3", CPP_SOURCE, "-o", CPP_EXECUTABLE],
            capture_output=True,
            text=True,
            check=True
        )
        print("✓ Compilation réussie")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Erreur de compilation:")
        print(e.stderr)
        # Si une ancienne version de l'exécutable existe, proposer de l'utiliser
        if Path(CPP_EXECUTABLE).exists():
            print(f"⚠️ Utilisation de l'exécutable existant '{CPP_EXECUTABLE}'")
            return True
        return False
    except FileNotFoundError:
        # g++ non disponible (ex: environnement Windows sans MinGW)
        if Path(CPP_EXECUTABLE).exists():
            print(f"⚠️ g++ introuvable. Utilisation de l'exécutable existant '{CPP_EXECUTABLE}'.")
            return True
        print("✗ g++ n'est pas trouvé. Assurez-vous que MinGW est installé et dans le PATH")
        return False

def extract_size_from_filename(filename):
    """Extrait la taille du tableau depuis le nom du fichier"""
    name = filename.stem
    # Ex: "1000 Case Array" -> 1000
    try:
        return int(name.split()[0])
    except:
        return 0

def count_numbers_in_file(filepath: Path) -> int:
    """Compte le nombre total d'entiers dans un fichier de test (tolère plusieurs nombres par ligne)."""
    try:
        count = 0
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                # Séparer par espaces et filtrer les vides
                parts = line.strip().split()
                for p in parts:
                    # Essayez de parser en entier (ignore silencieusement ce qui n'est pas un entier)
                    try:
                        int(p)
                        count += 1
                    except ValueError:
                        continue
        return count
    except Exception:
        return 0

def get_test_files():
    """Récupère tous les fichiers de test cases"""
    test_dir = Path(TEST_CASES_DIR)
    if not test_dir.exists():
        print(f"✗ Le dossier {TEST_CASES_DIR} n'existe pas")
        return []
    
    test_files = list(test_dir.glob("*.txt"))
    # Trier par taille numérique (1000 -> 2000 -> 5000 -> 10000 -> 100000)
    test_files.sort(key=lambda f: extract_size_from_filename(f))
    return test_files

def run_cpp_algorithm(algorithm, test_file):
    """Execute un algorithme C++"""
    try:
        result = subprocess.run(
            [f"./{CPP_EXECUTABLE}", algorithm, str(test_file)],
            capture_output=True,
            text=True,
            timeout=300,  # 5 minutes timeout
            check=True
        )
        time_ms = float(result.stdout.strip())
        return time_ms
    except subprocess.TimeoutExpired:
        print(f"  ✗ Timeout pour {algorithm}")
        return None
    except subprocess.CalledProcessError as e:
        print(f"  ✗ Erreur d'exécution pour {algorithm}: {e.stderr}")
        return None
    except ValueError:
        print(f"  ✗ Erreur de parsing du temps pour {algorithm}")
        return None

def run_timsort(test_file):
    """Execute Tim Sort en Python"""
    try:
        result = subprocess.run(
            ["python", PYTHON_TIMSORT, str(test_file)],
            capture_output=True,
            text=True,
            timeout=300,  # 5 minutes timeout
            check=True
        )
        time_ms = float(result.stdout.strip())
        return time_ms
    except subprocess.TimeoutExpired:
        print(f"  ✗ Timeout pour Tim Sort")
        return None
    except subprocess.CalledProcessError as e:
        print(f"  ✗ Erreur d'exécution pour Tim Sort: {e.stderr}")
        return None
    except ValueError:
        print(f"  ✗ Erreur de parsing du temps pour Tim Sort")
        return None

def save_results_to_csv(results):
    """Sauvegarde les résultats au format CSV"""
    try:
        with open(RESULTS_CSV, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # En-tête
            header = ['Taille du tableau (n)'] + results["algorithms"]
            writer.writerow(header)
            
            # Données
            for i, size in enumerate(results["test_cases"]):
                row = [size]
                for algo_name in results["algorithms"]:
                    time = results["data"][algo_name][i]
                    row.append(f"{time:.2f}" if time is not None else "N/A")
                writer.writerow(row)
        
        print(f"✓ CSV créé avec succès")
    except Exception as e:
        print(f"✗ Erreur lors de la création du CSV: {e}")

def run_all_tests():
    """Execute tous les tests"""
    # Compilation
    if not compile_cpp():
        return
    
    # Récupération des fichiers de test
    test_files = get_test_files()
    if not test_files:
        print("✗ Aucun fichier de test trouvé")
        return
    
    print(f"\n{'='*60}")
    print(f"Tests trouvés: {len(test_files)} fichiers")
    for tf in test_files:
        size = extract_size_from_filename(tf)
        print(f"  - {tf.name} (taille: {size})")
    print(f"{'='*60}\n")
    
    # Structure pour stocker les résultats
    results = {
        "algorithms": list(ALGORITHM_NAMES.values()),
        "test_cases": [],
        "data": {name: [] for name in ALGORITHM_NAMES.values()}
    }
    
    # Exécuter les tests pour chaque fichier
    for test_file in test_files:
        expected_size = extract_size_from_filename(test_file)
        actual_size = count_numbers_in_file(test_file)
        size_label = actual_size if actual_size > 0 else expected_size
        if actual_size != expected_size and actual_size > 0:
            print(f"\nTest avec {test_file.name} (n annoncé={expected_size}, n réel={actual_size}):")
        else:
            print(f"\nTest avec {test_file.name} (n={size_label}):")
        results["test_cases"].append(size_label)
        
        # Tests des algorithmes C++
        for algo in CPP_ALGORITHMS:
            print(f"  - {ALGORITHM_NAMES[algo]}...", end=" ", flush=True)
            time_ms = run_cpp_algorithm(algo, test_file)
            if time_ms is not None:
                print(f"{time_ms:.2f} ms")
                results["data"][ALGORITHM_NAMES[algo]].append(time_ms)
            else:
                print("FAILED")
                results["data"][ALGORITHM_NAMES[algo]].append(None)
        
        # Test de Tim Sort (Python)
        print(f"  - {ALGORITHM_NAMES['timsort']}...", end=" ", flush=True)
        time_ms = run_timsort(test_file)
        if time_ms is not None:
            print(f"{time_ms:.2f} ms")
            results["data"][ALGORITHM_NAMES["timsort"]].append(time_ms)
        else:
            print("FAILED")
            results["data"][ALGORITHM_NAMES["timsort"]].append(None)
    
    # Sauvegarder les résultats en JSON
    with open(RESULTS_FILE, 'w') as f:
        json.dump(results, f, indent=2)
    
    # Sauvegarder les résultats en CSV
    save_results_to_csv(results)
    
    print(f"\n{'='*60}")
    print(f"✓ Tous les tests terminés!")
    print(f"✓ Résultats sauvegardés dans {RESULTS_FILE}")
    print(f"✓ Résultats sauvegardés dans {RESULTS_CSV}")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print("\n\n✗ Tests interrompus par l'utilisateur")
        sys.exit(1)
