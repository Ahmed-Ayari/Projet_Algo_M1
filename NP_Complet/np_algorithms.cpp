#include <bits/stdc++.h>
#include <chrono>
#include <thread>
#ifdef _GLIBCXX_HAS_GTHREADS
#define HAVE_STD_THREAD 1
#else
#define HAVE_STD_THREAD 0
#endif
using namespace std;
using namespace std::chrono;

// Utilities
struct Timer
{
    high_resolution_clock::time_point s;
    Timer() { s = high_resolution_clock::now(); }
    double ms() const
    {
        auto e = high_resolution_clock::now();
        return duration<double, milli>(e - s).count();
    }
};

// ---------------- TSP ----------------
struct Pt
{
    double x;
    double y;
};

double dist(const Pt &a, const Pt &b)
{
    double dx = a.x - b.x, dy = a.y - b.y;
    return sqrt(dx * dx + dy * dy);
}

double tsp_bruteforce(const vector<Pt> &pts)
{
    int n = (int)pts.size();
    vector<int> perm(n);
    iota(perm.begin(), perm.end(), 0);
    double best = numeric_limits<double>::infinity();
    // fix start at 0 to reduce permutations
    vector<int> ord(n - 1);
    iota(ord.begin(), ord.end(), 1);
    do
    {
        double sum = 0;
        int prev = 0;
        for (int idx : ord)
        {
            sum += dist(pts[prev], pts[idx]);
            prev = idx;
        }
        sum += dist(pts[prev], pts[0]);
        best = min(best, sum);
    } while (next_permutation(ord.begin(), ord.end()));
    return best;
}

// Held-Karp dynamic programming: O(n^2 * 2^n)
// dp[S][i] = min cost to visit subset S ending at i (starting from 0)
double tsp_held_karp(const vector<Pt> &pts)
{
    int n = (int)pts.size();
    if (n <= 1)
        return 0.0;
    const double INF = 1e100;
    int maxmask = (1 << n);
    vector<vector<double>> dp(maxmask, vector<double>(n, INF));
    dp[1][0] = 0.0; // start at city 0, visited set = {0}

    for (int mask = 1; mask < maxmask; ++mask)
    {
        if (!(mask & 1))
            continue; // must include city 0
        for (int i = 0; i < n; ++i)
        {
            if (!(mask & (1 << i)))
                continue;
            if (dp[mask][i] >= INF)
                continue;
            for (int j = 0; j < n; ++j)
            {
                if (mask & (1 << j))
                    continue; // j not yet visited
                int nmask = mask | (1 << j);
                dp[nmask][j] = min(dp[nmask][j], dp[mask][i] + dist(pts[i], pts[j]));
            }
        }
    }

    // close tour: return to city 0
    double best = INF;
    int fullmask = maxmask - 1;
    for (int i = 1; i < n; ++i)
    {
        if (dp[fullmask][i] < INF)
        {
            best = min(best, dp[fullmask][i] + dist(pts[i], pts[0]));
        }
    }
    return best;
}

// 2-opt heuristic: start with nearest neighbor, improve with 2-opt swaps
vector<int> tsp_nearest_neighbor(const vector<Pt> &pts)
{
    int n = (int)pts.size();
    vector<int> tour;
    tour.reserve(n);
    vector<char> used(n, 0);
    int cur = 0;
    tour.push_back(cur);
    used[cur] = 1;
    for (int k = 1; k < n; ++k)
    {
        int nxt = -1;
        double best = 1e100;
        for (int j = 0; j < n; ++j)
        {
            if (!used[j])
            {
                double d = dist(pts[cur], pts[j]);
                if (d < best)
                {
                    best = d;
                    nxt = j;
                }
            }
        }
        cur = nxt;
        used[cur] = 1;
        tour.push_back(cur);
    }
    return tour;
}

double tour_length(const vector<Pt> &pts, const vector<int> &tour)
{
    double sum = 0;
    int n = tour.size();
    for (int i = 0; i < n - 1; ++i)
        sum += dist(pts[tour[i]], pts[tour[i + 1]]);
    sum += dist(pts[tour.back()], pts[tour.front()]);
    return sum;
}

bool two_opt_once(const vector<Pt> &pts, vector<int> &tour)
{
    int n = (int)tour.size();
    auto tourDist = [&](int i, int j)
    { return dist(pts[tour[i]], pts[tour[j]]); };
    for (int i = 0; i < n - 1; ++i)
    {
        for (int j = i + 2; j < n; ++j)
        {
            int i1 = i, i2 = (i + 1) % n;
            int j1 = j, j2 = (j + 1) % n;
            double d1 = tourDist(i1, i2) + tourDist(j1, j2);
            double d2 = tourDist(i1, j1) + tourDist(i2, j2);
            if (d2 + 1e-9 < d1)
            {
                reverse(tour.begin() + i2, tour.begin() + j1 + 1);
                return true;
            }
        }
    }
    return false;
}

double tsp_2opt(const vector<Pt> &pts)
{
    auto tour = tsp_nearest_neighbor(pts);
    int iters = 0;
    while (two_opt_once(pts, tour) && iters++ < 1000)
    {
    }
    return tour_length(pts, tour);
}

// Christofides algorithm: MST + minimum matching on odd-degree vertices + shortcutting
// Simplified: use Prim's MST, greedy matching, Eulerian path, shortcut
struct Edge
{
    int u, v;
    double w;
    bool operator<(const Edge &o) const { return w < o.w; }
};

int find_set(int u, vector<int> &p) { return p[u] == u ? u : p[u] = find_set(p[u], p); }
void union_set(int u, int v, vector<int> &p, vector<int> &r)
{
    u = find_set(u, p);
    v = find_set(v, p);
    if (u == v)
        return;
    if (r[u] < r[v])
        swap(u, v);
    p[v] = u;
    if (r[u] == r[v])
        r[u]++;
}

double tsp_christofides(const vector<Pt> &pts)
{
    int n = (int)pts.size();
    if (n <= 2)
        return (n == 2) ? 2.0 * dist(pts[0], pts[1]) : 0.0;

    // Step 1: Build MST using Kruskal
    vector<Edge> edges;
    for (int i = 0; i < n; ++i)
        for (int j = i + 1; j < n; ++j)
            edges.push_back({i, j, dist(pts[i], pts[j])});
    sort(edges.begin(), edges.end());
    vector<int> p(n), r(n, 0);
    iota(p.begin(), p.end(), 0);
    vector<Edge> mst;
    for (auto &e : edges)
    {
        if (find_set(e.u, p) != find_set(e.v, p))
        {
            mst.push_back(e);
            union_set(e.u, e.v, p, r);
            if ((int)mst.size() == n - 1)
                break;
        }
    }

    // Build adjacency list from MST
    vector<vector<int>> adj(n);
    vector<int> degree(n, 0);
    for (auto &e : mst)
    {
        adj[e.u].push_back(e.v);
        adj[e.v].push_back(e.u);
        degree[e.u]++;
        degree[e.v]++;
    }

    // Step 2: Find odd-degree vertices
    vector<int> odd;
    for (int i = 0; i < n; ++i)
        if (degree[i] % 2 == 1)
            odd.push_back(i);

    // Step 3: Minimum weight matching on odd vertices (greedy approximation)
    vector<bool> matched(n, false);
    for (size_t i = 0; i < odd.size(); ++i)
    {
        if (matched[odd[i]])
            continue;
        int best = -1;
        double bestd = 1e100;
        for (size_t j = i + 1; j < odd.size(); ++j)
        {
            if (matched[odd[j]])
                continue;
            double d = dist(pts[odd[i]], pts[odd[j]]);
            if (d < bestd)
            {
                bestd = d;
                best = j;
            }
        }
        if (best != -1)
        {
            adj[odd[i]].push_back(odd[best]);
            adj[odd[best]].push_back(odd[i]);
            matched[odd[i]] = matched[odd[best]] = true;
        }
    }

    // Step 4: Build Eulerian circuit via DFS (all vertices now even degree)
    vector<int> tour;
    vector<bool> used_edge(n * n, false);
    auto edge_id = [&](int u, int v)
    { return u * n + v; };
    function<void(int)> dfs = [&](int u)
    {
        for (int v : adj[u])
        {
            int eid1 = edge_id(u, v), eid2 = edge_id(v, u);
            if (!used_edge[eid1] && !used_edge[eid2])
            {
                used_edge[eid1] = used_edge[eid2] = true;
                dfs(v);
            }
        }
        tour.push_back(u);
    };
    dfs(0);

    // Step 5: Shortcut: remove duplicates to get Hamiltonian cycle
    vector<bool> visited(n, false);
    vector<int> ham;
    for (int u : tour)
    {
        if (!visited[u])
        {
            ham.push_back(u);
            visited[u] = true;
        }
    }

    return tour_length(pts, ham);
}

// Integer Linear Programming (ILP) for TSP using a simple branch-and-bound MTZ formulation
// Note: This is a minimal ILP solver placeholder. For production, use libraries like GLPK, Gurobi, or CPLEX.
// Here we implement a simplified exact approach via exhaustive edge selection respecting constraints.
double tsp_ilp(const vector<Pt> &pts)
{
    // For simplicity, we reuse brute force for small n (ILP setup overhead not worth it)
    // In practice, you'd formulate the MTZ or subtour elimination constraints and call an LP solver.
    // Placeholder: use Held-Karp as an exact substitute for demonstration
    return tsp_held_karp(pts);
}

// ---------------- Parsing helpers ----------------
// TSP test file format:
// first line: n
// next n lines: x y
vector<Pt> read_tsp(const string &filename)
{
    ifstream f(filename);
    int n;
    f >> n;
    vector<Pt> v(n);
    for (int i = 0; i < n; ++i)
    {
        f >> v[i].x >> v[i].y;
    }
    return v;
}

int main(int argc, char *argv[])
{
    if (argc < 3)
    {
        cerr << "Usage: " << argv[0] << " <algorithm> <test_file> [extra]" << endl;
        cerr << "Algorithms: tsp_bruteforce, tsp_held_karp, tsp_2opt, tsp_christofides" << endl;
        return 1;
    }
    string algo = argv[1];
    string testFile = argv[2];

    double time_ms = 0.0;

    if (algo == "tsp_bruteforce" || algo == "tsp_held_karp" || algo == "tsp_2opt" || algo == "tsp_christofides")
    {
        auto pts = read_tsp(testFile);
        int repeats = (argc >= 4) ? max(1, stoi(argv[3])) : 1;
        if (algo == "tsp_bruteforce")
        {
            Timer t;
            volatile double last = 0.0;
            for (int r = 0; r < repeats; ++r)
            {
                last = tsp_bruteforce(pts);
            }
            time_ms = t.ms() / (double)repeats;
        }
        else if (algo == "tsp_held_karp")
        {
            Timer t;
            volatile double last = 0.0;
            for (int r = 0; r < repeats; ++r)
            {
                last = tsp_held_karp(pts);
            }
            time_ms = t.ms() / (double)repeats;
        }
        else if (algo == "tsp_2opt")
        {
            Timer t;
            volatile double last = 0.0;
            for (int r = 0; r < repeats; ++r)
            {
                last = tsp_2opt(pts);
            }
            time_ms = t.ms() / (double)repeats;
        }
        else
        {
            Timer t;
            volatile double last = 0.0;
            for (int r = 0; r < repeats; ++r)
            {
                last = tsp_christofides(pts);
            }
            time_ms = t.ms() / (double)repeats;
        }
        cout << time_ms << "\n";
        return 0;
    }
    else
    {
        cerr << "Unknown algorithm: " << algo << endl;
        return 1;
    }
}
