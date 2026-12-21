#include <algorithm>
#include <cassert>
#include <cmath>
#include <functional>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

vector<int> solve_n_queens(int n) {
    vector<int> col(n, -1);
    function<bool(int)> place = [&](int row) {
        if (row == n) return true;
        for (int c = 0; c < n; ++c) {
            bool safe = true;
            for (int r = 0; r < row; ++r)
                if (col[r] == c || abs(col[r] - c) == abs(r - row)) { safe = false; break; }
            if (safe) { col[row] = c; if (place(row + 1)) return true; col[row] = -1; }
        }
        return false;
    };
    if (!place(0)) return {};
    return col;
}

bool graph_coloring(const vector<vector<int>>& g, int colors, vector<int>& assigned) {
    int n = (int)g.size();
    function<bool(int)> dfs = [&](int v) {
        if (v == n) return true;
        for (int c = 1; c <= colors; ++c) {
            bool ok = true;
            for (int u = 0; u < n; ++u) if (g[v][u] && assigned[u] == c) { ok = false; break; }
            if (ok) { assigned[v] = c; if (dfs(v + 1)) return true; assigned[v] = 0; }
        }
        return false;
    };
    return dfs(0);
}

bool subset_sum(const vector<int>& a, int target, vector<int>& picked) {
    int n = (int)a.size();
    function<bool(int,int)> dfs = [&](int i, int remaining) {
        if (remaining == 0) return true;
        if (i == n || remaining < 0) return false;
        if (dfs(i + 1, remaining - a[i])) { picked.push_back(a[i]); return true; }
        return dfs(i + 1, remaining);
    };
    return dfs(0, target);
}

bool knapsack_backtracking(const vector<int>& w, const vector<int>& p, int capacity, int& best) {
    int n = (int)w.size(); best = 0;
    vector<int> suffix(n + 1, 0);
    for (int i = n - 1; i >= 0; --i) suffix[i] = suffix[i + 1] + max(0, p[i]);
    function<void(int,int,int)> dfs = [&](int i, int weight, int profit) {
        if (weight > capacity) return;
        best = max(best, profit);
        if (i == n || profit + suffix[i] <= best) return;
        dfs(i + 1, weight + w[i], profit + p[i]);
        dfs(i + 1, weight, profit);
    };
    dfs(0, 0, 0); return true;
}

bool hamiltonian(const vector<vector<int>>& g, bool require_cycle, vector<int>& path) {
    int n = (int)g.size(); if (n == 0) return false;
    vector<int> starts;
    if (require_cycle) starts.push_back(0); // Any Hamiltonian cycle can be rotated to start at 0.
    else { for (int s = 0; s < n; ++s) starts.push_back(s); }
    for (int start : starts) {
        path = {start}; vector<bool> used(n, false); used[start] = true;
        function<bool()> dfs = [&]() {
            if ((int)path.size() == n) return !require_cycle || g[path.back()][start];
            int u = path.back();
            for (int v = 0; v < n; ++v) if (!used[v] && g[u][v]) {
                used[v] = true; path.push_back(v);
                if (dfs()) return true;
                path.pop_back(); used[v] = false;
            }
            return false;
        };
        if (dfs()) { if (require_cycle) path.push_back(start); return true; }
    }
    path.clear(); return false;
}

bool knight_tour(int n, vector<vector<int>>& board) {
    if (n <= 0) return false;
    const int dr[8] = {2,1,-1,-2,-2,-1,1,2};
    const int dc[8] = {1,2,2,1,-1,-2,-2,-1};
    board.assign(n, vector<int>(n, -1)); board[0][0] = 0;
    function<bool(int,int,int)> dfs = [&](int r, int c, int step) {
        if (step == n*n - 1) return true;
        vector<pair<int,pair<int,int>>> moves;
        for (int k = 0; k < 8; ++k) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < n && board[nr][nc] == -1) {
                int degree = 0;
                for (int t = 0; t < 8; ++t) { int rr = nr + dr[t], cc = nc + dc[t]; if (rr >= 0 && rr < n && cc >= 0 && cc < n && board[rr][cc] == -1) ++degree; }
                moves.push_back({degree,{nr,nc}});
            }
        }
        sort(moves.begin(), moves.end()); // Warnsdorff ordering; still backtracks if needed.
        for (auto move : moves) {
            auto [nr,nc] = move.second; board[nr][nc] = step + 1;
            if (dfs(nr,nc,step + 1)) return true;
            board[nr][nc] = -1;
        }
        return false;
    };
    return dfs(0,0,0);
}

int main() {
    auto q = solve_n_queens(4); assert(q.size() == 4);
    vector<vector<int>> g{{0,1,1,1},{1,0,1,0},{1,1,0,1},{1,0,1,0}};
    vector<int> colors(4, 0); assert(graph_coloring(g, 3, colors));
    vector<int> subset; assert(subset_sum({3,34,4,12,5,2}, 9, subset));
    int best = 0; knapsack_backtracking({2,3,4,5},{3,4,5,6},5,best); assert(best == 7);
    vector<vector<int>> hg{{0,1,1,0},{1,0,1,1},{1,1,0,1},{0,1,1,0}};
    vector<int> path, cycle; assert(hamiltonian(hg,false,path)); assert(hamiltonian(hg,true,cycle));
    vector<vector<int>> path_graph{{0,1,1,0},{1,0,0,1},{1,0,0,0},{0,1,0,0}};
    assert(hamiltonian(path_graph,false,path)); // A valid path exists, but not when forced to start at vertex 0.
    vector<vector<int>> board; assert(knight_tour(5,board));
    vector<bool> seen(25,false); for (auto row : board) for (int v : row) { assert(v >= 0 && v < 25); assert(!seen[v]); seen[v] = true; }

    cout << "4-Queens first solution columns (row 0..3) = "; for (int c : q) cout << c << ' '; cout << '\n';
    cout << "Graph coloring with 3 colors = "; for (int c : colors) cout << c << ' '; cout << '\n';
    cout << "Subset sum target 9 found using = "; for (int x : subset) cout << x << ' '; cout << '\n';
    cout << "Backtracking 0/1 knapsack maximum profit = " << best << '\n';
    cout << "Hamiltonian path exists = true; Hamiltonian cycle exists = true\n";
    cout << "5x5 Knight's Tour covers all 25 squares = true\n";
    for (const auto& row : board) { for (int v : row) cout << v << '\t'; cout << '\n'; }
    cout << "All backtracking assertions passed.\n";
}
