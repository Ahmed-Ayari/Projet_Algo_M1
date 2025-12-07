import subprocess, json, csv, os, math, random, sys
from pathlib import Path

CPP_SOURCE = 'np_algorithms.cpp'
CPP_EXEC = 'np_algorithms.exe'
TEST_DIR = 'Test_Cases'

TSP_VARIANTS = ['tsp_bruteforce', 'tsp_held_karp', 'tsp_2opt', 'tsp_christofides']
TSP_SIZES = [8, 10, 15, 25, 40]  # bruteforce up to ~10, Held-Karp up to ~20, heuristics scale better

RESULTS_FILES = {
    'tsp': ('results_tsp.json', 'results_tsp.csv')
}

ALGONAMES = {
    'tsp_bruteforce': 'TSP Bruteforce',
    'tsp_held_karp': 'TSP Held-Karp',
    'tsp_2opt': 'TSP 2-opt',
    'tsp_christofides': 'TSP Christofides'
}


def compile_cpp():
    print('Compiling C++ algorithms...')
    try:
        subprocess.run(['g++','-std=c++17','-O3',CPP_SOURCE,'-o',CPP_EXEC], check=True, capture_output=True, text=True)
        print('  ✓ Compilation OK')
        return True
    except subprocess.CalledProcessError as e:
        print('  ✗ Compilation failed:')
        print(e.stderr)
        if Path(CPP_EXEC).exists():
            print('  ⚠ Using existing executable')
            return True
        return False
    except FileNotFoundError:
        if Path(CPP_EXEC).exists():
            print('  ⚠ g++ not found; using existing executable')
            return True
        print('  ✗ g++ not found; install MinGW and ensure in PATH')
        return False

# ---------------- Test case generation ----------------

def ensure_dirs():
    Path(TEST_DIR).mkdir(exist_ok=True)

def write_tsp_cases():
    for n in TSP_SIZES:
        f = Path(TEST_DIR)/f'tsp_{n}.txt'
        if not f.exists():
            lines=[str(n)]
            for _ in range(n):
                x = random.uniform(0,1000)
                y = random.uniform(0,1000)
                lines.append(f"{x:.3f} {y:.3f}")
            f.write_text('\n'.join(lines)+'\n')

# ---------------- Execution helpers ----------------

def run_algo(algo, test_file, extra=None, timeout=300):
    cmd=[f'./{CPP_EXEC}', algo, str(test_file)]
    if extra is not None:
        cmd.append(str(extra))
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=timeout)
        return float(r.stdout.strip())
    except subprocess.CalledProcessError as e:
        print(f'    ✗ {algo} error: {e.stderr.strip()}')
    except subprocess.TimeoutExpired:
        print(f'    ✗ {algo} timeout')
    except ValueError:
        print(f'    ✗ {algo} parse error: {r.stdout!r}')
    return None

def fmt_time(t: float) -> str:
    if t is None:
        return 'FAILED'
    if t < 1.0:
        return f'{t*1000.0:.2f} µs' if t < 0.001 else f'{t:.3f} ms'
    return f'{t:.2f} ms'

# ---------------- Benchmark suites ----------------

def bench_tsp():
    print('\n=== Traveling Salesperson ===')
    results={'algorithms':[ALGONAMES[a] for a in TSP_VARIANTS],'test_cases':TSP_SIZES,'data':{ALGONAMES[a]:[] for a in TSP_VARIANTS}}
    for n in TSP_SIZES:
        tf=Path(TEST_DIR)/f'tsp_{n}.txt'
        print(f' Nodes {n}:')
        for a in TSP_VARIANTS:
            if a=='tsp_bruteforce' and n>10:
                print(f'  - {ALGONAMES[a]} skipped (n too large)')
                results['data'][ALGONAMES[a]].append(None)
                continue
            if a=='tsp_held_karp' and n>20:
                print(f'  - {ALGONAMES[a]} skipped (n too large)')
                results['data'][ALGONAMES[a]].append(None)
                continue
            print(f'  - {ALGONAMES[a]}...', end=' ', flush=True)
            # Adjust repeats: more for small n, fewer for large
            # Heuristics need more repeats even for large n to get measurable times
            if a in ['tsp_2opt', 'tsp_christofides']:
                if n<=15:
                    repeats = 200
                elif n<=40:
                    repeats = 100
                else:
                    repeats = 50
            elif n<=10:
                repeats = 200
            elif n<=15:
                repeats = 50
            elif n<=25:
                repeats = 10
            else:
                repeats = 1
            t = run_algo(a, tf, repeats)
            print(fmt_time(t))
            results['data'][ALGONAMES[a]].append(t)
    return results

# ---------------- Save helpers ----------------

def save_results(tag, results):
    json_file, csv_file = RESULTS_FILES[tag]
    with open(json_file,'w') as f:
        json.dump(results,f,indent=2)
    with open(csv_file,'w',newline='') as f:
        w=csv.writer(f)
        header=['Test Case'] + results['algorithms']
        w.writerow(header)
        for i,tc in enumerate(results['test_cases']):
            row=[tc]
            for algo in results['algorithms']:
                t=results['data'][algo][i]
                row.append(f'{t:.2f}' if t is not None else 'N/A')
            w.writerow(row)
    print(f'  ✓ Saved {json_file}, {csv_file}')

# ---------------- Main ----------------

def main():
    ensure_dirs()
    write_tsp_cases()
    if not compile_cpp():
        return
    tsp = bench_tsp(); save_results('tsp', tsp)
    print('\nAll benchmarks complete.')

if __name__=='__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nInterrupted.')
