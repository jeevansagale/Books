// m-colouring of a graph by backtracking.
#include <bits/stdc++.h>
using namespace std;
int n, m;
vector<vector<int>> adj;
vector<int> color;
long long nodes, solutions;

bool ok(int v, int c) {                       // can vertex v take colour c?
    for (int u = 0; u < n; u++) if (adj[v][u] && color[u] == c) return false;
    return true;
}
void colorGraph(int v, bool print) {
    nodes++;
    if (v == n) {
        solutions++;
        if (print && solutions <= 3) { printf("COLORING"); for (int c : color) printf(" %d", c); printf("\n"); }
        return;
    }
    for (int c = 1; c <= m; c++)
        if (ok(v, c)) { color[v] = c; colorGraph(v + 1, print); color[v] = 0; }   // try, recurse, undo
}

int main() {
    n = 5;
    adj.assign(n, vector<int>(n, 0));
    int E[][2] = {{0,1},{0,2},{0,3},{1,2},{2,3},{3,4}};
    for (auto& e : E) adj[e[0]][e[1]] = adj[e[1]][e[0]] = 1;
    for (m = 1; m <= 4; m++) {
        color.assign(n, 0); nodes = solutions = 0;
        colorGraph(0, m == 3);
        printf("m=%d colourings=%lld nodes=%lld\n", m, solutions, nodes);
    }
}
