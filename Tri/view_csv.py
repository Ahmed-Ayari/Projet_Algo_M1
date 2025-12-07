import csv
import os

def display_csv_results():
    """Affiche les résultats CSV de manière formatée"""
    csv_file = "results.csv"
    
    if not os.path.exists(csv_file):
        print(f"✗ Fichier {csv_file} introuvable")
        return
    
    print("\n" + "="*90)
    print("RÉSULTATS DES TESTS - FORMAT CSV")
    print("="*90 + "\n")
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)
        
        # Afficher l'en-tête
        header = rows[0]
        print(f"{header[0]:<25}", end="")
        for algo in header[1:]:
            print(f"{algo:>15}", end="")
        print("\n" + "-"*90)
        
        # Afficher les données
        for row in rows[1:]:
            print(f"{row[0]:<25}", end="")
            for value in row[1:]:
                print(f"{value:>15} ms", end="")
            print()
    
    print("\n" + "="*90)
    print(f"✓ Fichier CSV disponible: {csv_file}")
    print("  Vous pouvez l'ouvrir dans Excel ou tout autre tableur")
    print("="*90 + "\n")

if __name__ == "__main__":
    display_csv_results()
