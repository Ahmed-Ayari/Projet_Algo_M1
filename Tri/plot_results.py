import json
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

RESULTS_FILE = "results.json"
OUTPUT_DIR = "plots"

def load_results():
    """Charge les résultats depuis le fichier JSON"""
    try:
        with open(RESULTS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"✗ Fichier {RESULTS_FILE} introuvable. Exécutez d'abord run_tests.py")
        return None
    except json.JSONDecodeError:
        print(f"✗ Erreur de lecture du fichier {RESULTS_FILE}")
        return None

def create_output_dir():
    """Crée le dossier de sortie pour les graphiques"""
    Path(OUTPUT_DIR).mkdir(exist_ok=True)

def plot_comparison(results):
    """Crée un graphique comparatif de tous les algorithmes"""
    plt.figure(figsize=(14, 8))
    
    test_cases = results["test_cases"]
    positions = np.arange(len(test_cases))
    
    # Couleurs distinctes : Rouge, Noir, Bleu, Vert, Jaune
    colors = ['#FF0000', '#000000', '#0000FF', '#00AA00', '#FFD700']
    markers = ['o', 's', '^', 'D', 'v']
    
    for i, (algo_name, times) in enumerate(results["data"].items()):
        # Filtrer les valeurs None
        valid_indices = [j for j, t in enumerate(times) if t is not None]
        x_vals = [positions[j] for j in valid_indices]
        valid_times = [times[j] for j in valid_indices]
        
        if valid_times:
            plt.plot(x_vals, valid_times, 
                    marker=markers[i % len(markers)], 
                    color=colors[i % len(colors)],
                    linewidth=2.5, 
                    markersize=10,
                    label=algo_name,
                    alpha=0.9)
    
    # Forcer les graduations X à correspondre exactement aux tailles de tests
    ax = plt.gca()
    ax.set_xticks(positions)
    ax.set_xticklabels([str(n) for n in test_cases])

    plt.xlabel('Taille du tableau (n)', fontsize=12, fontweight='bold')
    plt.ylabel('Temps d\'exécution (ms)', fontsize=12, fontweight='bold')
    plt.title('Comparaison des Algorithmes de Tri', fontsize=16, fontweight='bold', pad=20)
    plt.legend(fontsize=10, loc='best', framealpha=0.9)
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.tight_layout()
    
    output_file = Path(OUTPUT_DIR) / "comparison_all.png"
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Graphique sauvegardé: {output_file}")
    plt.close()

def plot_comparison_log_scale(results):
    """Crée un graphique comparatif avec échelle logarithmique"""
    plt.figure(figsize=(14, 8))
    
    test_cases = results["test_cases"]
    positions = np.arange(len(test_cases))
    # Couleurs distinctes : Rouge, Noir, Bleu, Vert, Jaune
    colors = ['#FF0000', '#000000', '#0000FF', '#00AA00', '#FFD700']
    markers = ['o', 's', '^', 'D', 'v']
    
    for i, (algo_name, times) in enumerate(results["data"].items()):
        valid_indices = [j for j, t in enumerate(times) if t is not None]
        x_vals = [positions[j] for j in valid_indices]
        valid_times = [times[j] for j in valid_indices]
        
        if valid_times:
            plt.plot(x_vals, valid_times, 
                    marker=markers[i % len(markers)], 
                    color=colors[i % len(colors)],
                    linewidth=2, 
                    markersize=8,
                    label=algo_name,
                    alpha=0.8)
    
    # Forcer les graduations X à correspondre exactement aux tailles de tests
    ax = plt.gca()
    ax.set_xticks(positions)
    ax.set_xticklabels([str(n) for n in test_cases])

    plt.xlabel('Taille du tableau (n)', fontsize=12, fontweight='bold')
    plt.ylabel('Temps d\'exécution (ms) - Échelle log', fontsize=12, fontweight='bold')
    plt.title('Comparaison des Algorithmes de Tri (Échelle Logarithmique)', 
              fontsize=16, fontweight='bold', pad=20)
    plt.legend(fontsize=10, loc='best', framealpha=0.9)
    plt.yscale('log')
    plt.grid(True, alpha=0.3, linestyle='--', which='both')
    plt.tight_layout()
    
    output_file = Path(OUTPUT_DIR) / "comparison_log.png"
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Graphique sauvegardé: {output_file}")
    plt.close()

def plot_individual_algorithms(results):
    """Crée un graphique individuel pour chaque algorithme"""
    test_cases = results["test_cases"]
    positions = np.arange(len(test_cases))
    # Couleurs distinctes : Rouge, Noir, Bleu, Vert, Jaune
    colors = ['#FF0000', '#000000', '#0000FF', '#00AA00', '#FFD700']

    for i, (algo_name, times) in enumerate(results["data"].items()):
        valid_indices = [j for j, t in enumerate(times) if t is not None]
        x_vals = [positions[j] for j in valid_indices]
        valid_times = [times[j] for j in valid_indices]

        if not valid_times:
            continue

        plt.figure(figsize=(10, 6))
        plt.plot(x_vals, valid_times,
                 marker='o',
                 color=colors[i % len(colors)],
                 linewidth=2.5,
                 markersize=10,
                 alpha=0.8)

        # Forcer les graduations X à correspondre exactement aux tailles de tests
        ax = plt.gca()
        ax.set_xticks(positions)
        ax.set_xticklabels([str(n) for n in test_cases])

        plt.xlabel('Taille du tableau (n)', fontsize=12, fontweight='bold')
        plt.ylabel('Temps d\'exécution (ms)', fontsize=12, fontweight='bold')
        plt.title(f'Performance de {algo_name}', fontsize=14, fontweight='bold', pad=15)
        plt.grid(True, alpha=0.3, linestyle='--')
        plt.tight_layout()

        safe_name = algo_name.replace(' ', '_').lower()
        output_file = Path(OUTPUT_DIR) / f"{safe_name}.png"
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"✓ Graphique sauvegardé: {output_file}")
        plt.close()

def plot_bar_comparison(results):
    """Crée un graphique à barres groupées"""
    test_cases = results["test_cases"]
    algorithms = list(results["data"].keys())
    
    fig, ax = plt.subplots(figsize=(15, 8))
    
    x = np.arange(len(test_cases))
    width = 0.15
    
    # Couleurs distinctes : Rouge, Noir, Bleu, Vert, Jaune
    colors = ['#FF0000', '#000000', '#0000FF', '#00AA00', '#FFD700']
    
    for i, algo_name in enumerate(algorithms):
        times = results["data"][algo_name]
        times = [t if t is not None else 0 for t in times]
        offset = width * (i - len(algorithms) / 2 + 0.5)
        ax.bar(x + offset, times, width, label=algo_name, 
               color=colors[i % len(colors)], alpha=0.8)
    
    ax.set_xlabel('Taille du tableau (n)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Temps d\'exécution (ms)', fontsize=12, fontweight='bold')
    ax.set_title('Comparaison par Barres des Algorithmes de Tri', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(test_cases)
    ax.legend(fontsize=10, loc='best', framealpha=0.9)
    ax.grid(True, alpha=0.3, linestyle='--', axis='y')
    
    plt.tight_layout()
    output_file = Path(OUTPUT_DIR) / "comparison_bars.png"
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Graphique sauvegardé: {output_file}")
    plt.close()

def generate_statistics_table(results):
    """Génère un tableau de statistiques"""
    print(f"\n{'='*80}")
    print("STATISTIQUES DES PERFORMANCES")
    print(f"{'='*80}\n")
    
    test_cases = results["test_cases"]
    
    # En-tête
    header = f"{'Algorithme':<20}"
    for size in test_cases:
        header += f"{size:>12}"
    header += f"{'Moyenne':>12}"
    print(header)
    print("-" * len(header))
    
    # Données
    for algo_name, times in results["data"].items():
        row = f"{algo_name:<20}"
        valid_times = []
        for i, t in enumerate(times):
            if t is not None:
                row += f"{t:>11.2f}ms"
                valid_times.append(t)
            else:
                row += f"{'N/A':>12}"
        
        if valid_times:
            avg = sum(valid_times) / len(valid_times)
            row += f"{avg:>11.2f}ms"
        else:
            row += f"{'N/A':>12}"
        
        print(row)
    
    print(f"{'='*80}\n")

def main():
    """Fonction principale"""
    print("\nGénération des graphiques comparatifs...\n")
    
    # Charger les résultats
    results = load_results()
    if not results:
        return
    
    # Créer le dossier de sortie
    create_output_dir()
    
    # Générer les graphiques
    print("Création des graphiques:")
    plot_comparison(results)
    plot_comparison_log_scale(results)
    plot_bar_comparison(results)
    plot_individual_algorithms(results)
    
    # Afficher les statistiques
    generate_statistics_table(results)
    
    print(f"\n{'='*80}")
    print(f"✓ Tous les graphiques ont été générés dans le dossier '{OUTPUT_DIR}'")
    print(f"{'='*80}\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n✗ Erreur: {e}")
        import traceback
        traceback.print_exc()
