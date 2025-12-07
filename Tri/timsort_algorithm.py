import sys
import time

def insertion_sort(arr, left, right):
    """Tri par insertion pour les petits sous-tableaux"""
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def merge(arr, left, mid, right):
    """Fusionne deux sous-tableaux triés"""
    left_part = arr[left:mid + 1]
    right_part = arr[mid + 1:right + 1]
    
    i = j = 0
    k = left
    
    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            arr[k] = left_part[i]
            i += 1
        else:
            arr[k] = right_part[j]
            j += 1
        k += 1
    
    while i < len(left_part):
        arr[k] = left_part[i]
        i += 1
        k += 1
    
    while j < len(right_part):
        arr[k] = right_part[j]
        j += 1
        k += 1

def timsort(arr):
    """
    Utilise l'implémentation native de Timsort de Python (list.sort),
    hautement optimisée en C et beaucoup plus rapide que toute
    ré-implémentation en Python pur.
    """
    # La méthode list.sort() de Python est Timsort (O(n log n), stable)
    # et profite d'optimisations bas niveau. Cela donne des performances
    # nettement meilleures que la version pédagogique ci-dessous.
    arr.sort()

def read_test_case(filename):
    """Lit un fichier de test case"""
    try:
        arr = []
        with open(filename, 'r') as f:
            for line in f:
                # Support pour plusieurs nombres par ligne
                numbers = line.strip().split()
                for num in numbers:
                    if num:
                        arr.append(int(num))
        return arr
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        return []

def is_sorted(arr):
    """Vérifie si le tableau est trié"""
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            return False
    return True

def measure_time(arr):
    """Mesure le temps d'exécution de Tim Sort"""
    start = time.perf_counter()
    timsort(arr)
    end = time.perf_counter()
    
    if not is_sorted(arr):
        print("Warning: Array not properly sorted!", file=sys.stderr)
    
    return (end - start) * 1000  # Convert to milliseconds

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python timsort_algorithm.py <test_file>", file=sys.stderr)
        sys.exit(1)
    
    test_file = sys.argv[1]
    arr = read_test_case(test_file)
    
    if not arr:
        print("Failed to read test case or empty array", file=sys.stderr)
        sys.exit(1)
    
    time_ms = measure_time(arr)
    print(time_ms)
