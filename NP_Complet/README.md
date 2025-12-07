# NP_Complet

Benchmark suite for NP-related problems.

Contents:
- C++ implementations for TSP: brute force (small n), nearest neighbor, nearest neighbor + 2-opt improvement
- Python runner to compile, run, and record timings
- Plotting script to visualize performance comparisons

## How to use

1. Ensure a C++17 compiler is available (MinGW g++ on Windows) and Python 3 with packages from `requirements.txt`.
2. From this folder, run tests:
   - `python run_tests_np.py`
3. Generate plots:
   - `python plot_results_np.py`

Artifacts:
- `results_tsp.json/csv` under this folder
- PNG plots saved into `plots/`.

Notes:
- Input test cases are in `Test_Cases/`. The runner will auto-generate reasonable defaults if missing.
- Some algorithms (bruteforce TSP) are limited to small sizes to avoid excessive runtimes.
