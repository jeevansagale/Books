#include <algorithm>
#include <cassert>
#include <iostream>
#include <limits>
#include <random>
#include <tuple>
#include <vector>
using namespace std;

struct BFResult { vector<long long> dist; bool reachable_negative_cycle; };
BFResult bellman_ford(int n, const vector<tuple<int,int,int>>& edges, int source) {
    const long long INF = numeric_limits<long long>::max() / 4;
    vector<long long> d(n, INF); d[source] = 0;
    for (int i = 1; i <= n - 1; ++i) {
        bool changed = false;
        for (auto [u,v,w] : edges) if (d[u] != INF && d[u] + w < d[v]) {
            d[v] = d[u] + w; changed = true;
        }
        if (!changed) break;
    }
    bool neg = false;
    for (auto [u,v,w] : edges) if (d[u] != INF && d[u] + w < d[v]) neg = true;
    for (auto& x : d) if (x == INF) x = -1;
    return {d, neg};
}

vector<vector<long long>> floyd_warshall(vector<vector<long long>> d, long long INF) {
    int n = (int)d.size();
    for (int k = 0; k < n; ++k)
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (d[i][k] < INF && d[k][j] < INF)
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
    return d;
}

long long binomial(int n, int r) {
    if (r < 0 || r > n) return 0;
    vector<long long> row(r + 1, 0); row[0] = 1;
    for (int i = 1; i <= n; ++i)
        for (int j = min(i, r); j >= 1; --j)
            row[j] += row[j - 1];
    return row[r];
}

struct KnapsackResult { int profit; vector<int> item_indices; };
KnapsackResult knapsack01(const vector<int>& w, const vector<int>& p, int capacity) {
    int n = (int)w.size();
    vector<vector<int>> dp(n + 1, vector<int>(capacity + 1, 0));
    for (int i = 1; i <= n; ++i)
        for (int c = 0; c <= capacity; ++c) {
            dp[i][c] = dp[i - 1][c];
            if (w[i - 1] <= c) dp[i][c] = max(dp[i][c], p[i - 1] + dp[i - 1][c - w[i - 1]]);
        }
    vector<int> chosen; int c = capacity;
    for (int i = n; i >= 1; --i) if (dp[i][c] != dp[i - 1][c]) {
        chosen.push_back(i - 1); c -= w[i - 1];
    }
    reverse(chosen.begin(), chosen.end());
    return {dp[n][capacity], chosen};
}

// Standard OBST expected cost with successful p[1..n] and unsuccessful q[0..n] probabilities.
double optimal_bst_expected_cost(const vector<double>& p, const vector<double>& q) {
    int n = (int)p.size();
    if ((int)q.size() != n + 1) throw invalid_argument("OBST requires n successful and n+1 unsuccessful probabilities.");
    const double INF = numeric_limits<double>::infinity();
    vector<vector<double>> e(n + 2, vector<double>(n + 1, 0.0));
    vector<vector<double>> w(n + 2, vector<double>(n + 1, 0.0));
    for (int i = 1; i <= n + 1; ++i) { e[i][i - 1] = q[i - 1]; w[i][i - 1] = q[i - 1]; }
    for (int len = 1; len <= n; ++len)
        for (int i = 1; i <= n - len + 1; ++i) {
            int j = i + len - 1;
            e[i][j] = INF;
            w[i][j] = w[i][j - 1] + p[j - 1] + q[j];
            for (int r = i; r <= j; ++r)
                e[i][j] = min(e[i][j], e[i][r - 1] + e[r + 1][j] + w[i][j]);
        }
    return e[1][n];
}

// Simplified OBST variant when only successful-search frequencies are supplied.
// This deliberately omits unsuccessful-search probabilities q[0..n].
long long optimal_bst_cost(const vector<int>& freq) {
    int n = (int)freq.size();
    vector<vector<long long>> dp(n, vector<long long>(n, 0));
    vector<long long> prefix(n + 1, 0);
    for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + freq[i];
    for (int len = 1; len <= n; ++len)
        for (int i = 0; i + len <= n; ++i) {
            int j = i + len - 1;
            dp[i][j] = numeric_limits<long long>::max() / 4;
            long long sum = prefix[j + 1] - prefix[i];
            for (int r = i; r <= j; ++r) {
                long long left = (r == i) ? 0 : dp[i][r - 1];
                long long right = (r == j) ? 0 : dp[r + 1][j];
                dp[i][j] = min(dp[i][j], left + right + sum);
            }
        }
    return n ? dp[0][n - 1] : 0;
}

int main() {
    auto bf = bellman_ford(5, {{0,1,6},{0,2,7},{1,2,8},{1,3,5},{1,4,-4},{2,3,-3},{2,4,9},{3,1,-2},{4,0,2},{4,3,7}}, 0);
    assert(!bf.reachable_negative_cycle);
    assert((bf.dist == vector<long long>{0,2,7,4,-2}));
    auto neg_cycle = bellman_ford(3, {{0,1,1},{1,2,-1},{2,1,-1}}, 0);
    assert(neg_cycle.reachable_negative_cycle);

    const long long INF = 1LL << 50;
    vector<vector<long long>> matrix{{0,3,10,INF},{INF,0,2,8},{INF,INF,0,1},{INF,INF,INF,0}};
    auto all = floyd_warshall(matrix, INF);
    assert(all[0][3] == 6 && all[1][3] == 3);
    assert(binomial(5,2) == 10);
    auto ks = knapsack01({2,3,4,5}, {3,4,5,6}, 5);
    assert(ks.profit == 7);
    assert(optimal_bst_cost({34,8,50}) == 142);
    vector<double> p{0.15,0.10,0.05,0.10,0.20};
    vector<double> q{0.05,0.10,0.05,0.05,0.05,0.10};
    assert(abs(optimal_bst_expected_cost(p,q) - 2.75) < 1e-9);
    // Cross-check 80 deterministic small knapsack instances against exhaustive search.
    mt19937 rng(17); uniform_int_distribution<int> wdist(1, 8), pdist(1, 20);
    for (int trial = 0; trial < 80; ++trial) {
        int n = 1 + trial % 8, capacity = 1 + trial % 15;
        vector<int> rw(n), rp(n);
        for (int i = 0; i < n; ++i) { rw[i] = wdist(rng); rp[i] = pdist(rng); }
        int brute = 0;
        for (int mask = 0; mask < (1 << n); ++mask) {
            int weight = 0, profit = 0;
            for (int i = 0; i < n; ++i) if (mask & (1 << i)) { weight += rw[i]; profit += rp[i]; }
            if (weight <= capacity) brute = max(brute, profit);
        }
        assert(knapsack01(rw, rp, capacity).profit == brute);
    }

    cout << "Bellman-Ford distances from 0 = "; for (auto x : bf.dist) cout << x << ' '; cout << '\n';
    cout << "Bellman-Ford reachable negative cycle = false; detection test = passed\n";
    cout << "Floyd-Warshall distance 0 -> 3 = " << all[0][3] << '\n';
    cout << "C(5,2) = " << binomial(5,2) << '\n';
    cout << "0/1 knapsack optimum = " << ks.profit << " (items indexed from 0: "; for (int i : ks.item_indices) cout << i << ' '; cout << ")\n";
    cout << "OBST successful-frequency cost = " << optimal_bst_cost({34,8,50}) << '\n';
    cout << "OBST standard expected cost (p and q) = " << optimal_bst_expected_cost(p,q) << '\n';
    cout << "80 randomized 0/1-knapsack cross-checks = passed\n";
    cout << "All dynamic-programming assertions passed.\n";
}
