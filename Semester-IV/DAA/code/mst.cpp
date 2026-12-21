// Minimum spanning tree: Kruskal (sort edges + union-find) and Prim (grow one tree with a heap).
#include <bits/stdc++.h>
using namespace std;
struct Edge { int u, v, w; };
vector<int> par;
int findSet(int x) { return par[x] == x ? x : par[x] = findSet(par[x]); }  // path compression

int main() {
    int n = 6;
    vector<Edge> E = {{0,1,4},{0,2,4},{1,2,2},{2,3,3},{2,5,2},{2,4,4},{3,4,3},{5,4,3}};
    // ---- Kruskal ----
    vector<Edge> s = E;
    sort(s.begin(), s.end(), [](const Edge& a, const Edge& b) { return a.w < b.w; });
    par.resize(n); iota(par.begin(), par.end(), 0);
    int kw = 0;
    for (auto& e : s) {
        int a = findSet(e.u), b = findSet(e.v);
        if (a != b) {                       // joins two components -> no cycle
            par[a] = b; kw += e.w;
            printf("Kruskal takes (%d,%d) w=%d\n", e.u, e.v, e.w);
        } else printf("Kruskal skips (%d,%d) w=%d (cycle)\n", e.u, e.v, e.w);
    }
    printf("KRUSKAL_WEIGHT %d\n", kw);
    // ---- Prim ----
    vector<vector<pair<int,int>>> g(n);
    for (auto& e : E) { g[e.u].push_back({e.v, e.w}); g[e.v].push_back({e.u, e.w}); }
    vector<bool> in(n, false);
    priority_queue<tuple<int,int,int>, vector<tuple<int,int,int>>, greater<>> pq;  // (w, to, from)
    pq.push({0, 0, -1});
    int pw = 0;
    while (!pq.empty()) {
        auto [w, v, from] = pq.top(); pq.pop();
        if (in[v]) continue;
        in[v] = true; pw += w;
        if (from >= 0) printf("Prim adds (%d,%d) w=%d\n", from, v, w);
        for (auto [x, c] : g[v]) if (!in[x]) pq.push({c, x, v});
    }
    printf("PRIM_WEIGHT %d\n", pw);
}
