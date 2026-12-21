// Bellman-Ford: single-source shortest paths with negative edges + negative-cycle detection.
#include <bits/stdc++.h>
using namespace std;
struct Edge { int u, v, w; };

bool bellmanFord(int n, const vector<Edge>& E, int src, vector<long long>& d, bool trace) {
    const long long INF = LLONG_MAX / 4;
    d.assign(n, INF);
    d[src] = 0;
    for (int pass = 1; pass <= n - 1; pass++) {          // shortest paths use at most n-1 edges
        for (auto& e : E)
            if (d[e.u] < INF && d[e.u] + e.w < d[e.v]) d[e.v] = d[e.u] + e.w;   // relax
        if (trace) {
            printf("after pass %d:", pass);
            for (int i = 0; i < n; i++) { if (d[i] >= INF) printf(" inf"); else printf(" %lld", d[i]); }
            printf("\n");
        }
    }
    for (auto& e : E)                                    // n-th pass: any improvement => negative cycle
        if (d[e.u] < INF && d[e.u] + e.w < d[e.v]) return false;
    return true;
}

int main() {
    // vertices: 0=s 1=t 2=x 3=y 4=z
    vector<Edge> E = {{0,1,6},{0,3,7},{1,2,5},{1,3,8},{1,4,-4},{2,1,-2},{3,2,-3},{3,4,9},{4,0,2},{4,2,7}};
    vector<long long> d;
    bool ok = bellmanFord(5, E, 0, d, true);
    printf("NO_NEGATIVE_CYCLE %d\n", ok);
    printf("DIST");
    for (auto x : d) printf(" %lld", x);
    printf("\n");
    // same graph but edge t->x weight 5 becomes 1  => cycle t->x->t has weight 1+(-2) = -1
    E[2].w = 1;
    ok = bellmanFord(5, E, 0, d, false);
    printf("SECOND_GRAPH_NO_NEGATIVE_CYCLE %d\n", ok);
}
