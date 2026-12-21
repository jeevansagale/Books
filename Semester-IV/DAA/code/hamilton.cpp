// LAB 7: Hamiltonian path and Hamiltonian cycle by backtracking.
#include <bits/stdc++.h>
using namespace std;
int n;
vector<vector<int>> adj;
vector<int> path;
vector<bool> used;
bool wantCycle;

bool extend(int k) {                          // path[0..k-1] is filled
    if (k == n) return wantCycle ? adj[path[n - 1]][path[0]] == 1 : true;   // cycle must close
    for (int v = 0; v < n; v++) {
        if (used[v] || !adj[path[k - 1]][v]) continue;   // must be new and adjacent to the last vertex
        used[v] = true; path[k] = v;
        if (extend(k + 1)) return true;
        used[v] = false;                                  // backtrack
    }
    return false;
}

bool search(bool cycle) {
    wantCycle = cycle;
    path.assign(n, -1);
    // For a cycle start at vertex 0 only; for a path try every start vertex.
    for (int s = 0; s < (cycle ? 1 : n); s++) {
        used.assign(n, false);
        used[s] = true; path[0] = s;
        if (extend(1)) return true;
    }
    return false;
}

void run(const char* name, int nn, vector<pair<int,int>> E) {
    n = nn;
    adj.assign(n, vector<int>(n, 0));
    for (auto& e : E) adj[e.first][e.second] = adj[e.second][e.first] = 1;
    bool p = search(false);
    printf("%s path=%d", name, p);
    if (p) { printf(" ["); for (int v : path) printf("%d ", v); printf("]"); }
    bool c = search(true);
    printf(" cycle=%d", c);
    if (c) { printf(" ["); for (int v : path) printf("%d ", v); printf("%d]", path[0]); }
    printf("\n");
}

int main() {
    run("G1(5-cycle+chord)", 5, {{0,1},{1,2},{2,3},{3,4},{4,0},{0,2}});
    run("G2(path with branch)", 5, {{0,1},{1,2},{2,3},{3,4},{1,3}});
    run("G3(star K1,3)", 4, {{0,1},{0,2},{0,3}});
    run("G4(K4)", 4, {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}});
    run("G5(two triangles joined by a bridge)", 6, {{0,1},{1,2},{2,0},{3,4},{4,5},{5,3},{2,3}});
}
