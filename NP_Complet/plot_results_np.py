import json, sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

FILES = [
    ('Traveling Salesperson', 'results_tsp.json', 'tsp')
]
PLOT_DIR = Path('plots')
PLOT_DIR.mkdir(exist_ok=True)

COLORS = ['#D32F2F', '#1976D2', '#388E3C', '#FBC02D', '#7B1FA2', '#00796B', '#FFA000', '#455A64']
MARKERS = ['o','s','^','D','v','>','<','p']

def load_json(path):
    try:
        with open(path,'r') as f: return json.load(f)
    except FileNotFoundError:
        print(f'  ✗ Missing {path}')
    except json.JSONDecodeError:
        print(f'  ✗ Corrupted {path}')
    return None


def plot_suite(title, data, tag):
    test_cases = data['test_cases']
    algos = data['algorithms']
    x = np.arange(len(test_cases))

    # Line plot
    plt.figure(figsize=(12,7))
    for i,a in enumerate(algos):
        times = data['data'][a]
        valid_idx=[j for j,t in enumerate(times) if t is not None]
        if not valid_idx: continue
        xx = [x[j] for j in valid_idx]
        yy = [times[j] for j in valid_idx]
        plt.plot(xx, yy, marker=MARKERS[i%len(MARKERS)], color=COLORS[i%len(COLORS)], linewidth=2.2, markersize=9, label=a)
    plt.xticks(x, test_cases)
    plt.xlabel('Test Case')
    plt.ylabel('Time (ms)')
    plt.title(f'{title} Performance Comparison')
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.legend()
    plt.tight_layout()
    out = PLOT_DIR / f'{tag}_comparison.png'
    plt.savefig(out, dpi=300, bbox_inches='tight')
    plt.close()
    print(f'  ✓ Saved {out}')

    # Log scale
    plt.figure(figsize=(12,7))
    for i,a in enumerate(algos):
        times = data['data'][a]
        valid_idx=[j for j,t in enumerate(times) if t is not None]
        if not valid_idx: continue
        xx = [x[j] for j in valid_idx]
        yy = [times[j] for j in valid_idx]
        plt.plot(xx, yy, marker=MARKERS[i%len(MARKERS)], color=COLORS[i%len(COLORS)], linewidth=2.0, markersize=8, label=a)
    plt.xticks(x, test_cases)
    plt.xlabel('Test Case')
    plt.ylabel('Time (ms, log)')
    plt.yscale('log')
    plt.title(f'{title} (Log Scale)')
    plt.grid(True, alpha=0.3, linestyle='--', which='both')
    plt.legend()
    plt.tight_layout()
    out = PLOT_DIR / f'{tag}_comparison_log.png'
    plt.savefig(out, dpi=300, bbox_inches='tight')
    plt.close()
    print(f'  ✓ Saved {out}')

    # Individual plots
    for i,a in enumerate(algos):
        times = data['data'][a]
        valid_idx=[j for j,t in enumerate(times) if t is not None]
        if not valid_idx: continue
        xx = [x[j] for j in valid_idx]
        yy = [times[j] for j in valid_idx]
        plt.figure(figsize=(9,5))
        plt.plot(xx, yy, marker='o', color=COLORS[i%len(COLORS)], linewidth=2.2, markersize=9)
        plt.xticks(x, test_cases)
        plt.xlabel('Test Case')
        plt.ylabel('Time (ms)')
        plt.title(f'{a} Performance')
        plt.grid(True, alpha=0.3, linestyle='--')
        plt.tight_layout()
        safe = a.lower().replace(' ','_')
        out = PLOT_DIR / f'{tag}_{safe}.png'
        plt.savefig(out, dpi=300, bbox_inches='tight')
        plt.close()
        print(f'    • {out.name}')


def main():
    print('Generating plots for NP_Complet benchmarks...')
    for title, jf, tag in FILES:
        data = load_json(jf)
        if not data:
            continue
        print(f'\n{title}:')
        plot_suite(title, data, tag)

if __name__=='__main__':
    try:
        main()
    except Exception as e:
        print('Error:', e)
