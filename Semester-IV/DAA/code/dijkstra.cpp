// LAB 3: Dijkstra single-source shortest paths (non-negative weights). Unreachable = -1.
#include <bits/stdc++.h>
using namespace std;
typedef pair<int, int> pii;            // (distance, vertex)

vector<int> dijkstra(int n, const vector<vector<pii>>& g, int src, vector<int>& parent, bool trace) {
    const int INF = INT_MAX;
    vector<int> dist(n, INF);
    vector<bool> done(n, false);
    parent.assign(n, -1);
    priority_queue<pii, vector<pii>, greater<pii>> pq;   // min-heap
    dist[src] = 0;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (done[u]) continue;                           // stale heap entry
        done[u] = true;                                  // dist[u] is now final
        if (trace) printf("extract %d (dist %d)\n", u, d);
        for (auto [v, w] : g[u]) {                       // relax every edge u->v
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                parent[v] = u;
                pq.push({dist[v], v});
                if (trace) printf("   relax %d: dist=%d via %d\n", v, dist[v], u);
            }
        }
    }
    return dist;
}

int main() {
    // Part A: small example with trace (undirected)
    {
        int n = 6;
        vector<vector<pii>> g(n);
        auto addE = [&](int a, int b, int w) { g[a].push_back({b, w}); g[b].push_back({a, w}); };
        addE(0, 1, 7); addE(0, 2, 9); addE(0, 5, 14); addE(1, 2, 10); addE(1, 3, 15);
        addE(2, 3, 11); addE(2, 5, 2); addE(3, 4, 6); addE(4, 5, 9);
        vector<int> parent;
        auto d = dijkstra(n, g, 0, parent, true);
        printf("SMALL_DIST");
        for (int x : d) printf(" %d", x);
        printf("\n");
    }
    // Part B: dungeon of 16 rooms; rooms 14 and 15 are sealed off
    {
        int n = 16;
        vector<vector<pii>> g(n);
        auto addE = [&](int a, int b, int w) { g[a].push_back({b, w}); g[b].push_back({a, w}); };
        int E[][3] = {{0,1,4},{0,2,2},{1,2,1},{1,3,5},{2,4,8},{3,4,2},{3,5,6},{4,6,3},{5,7,1},{6,7,4},
                      {6,8,7},{7,9,2},{8,10,3},{9,10,5},{9,11,6},{10,12,2},{11,12,1},{12,13,4},{11,13,9},{14,15,3}};
        for (auto& e : E) addE(e[0], e[1], e[2]);
        vector<int> parent;
        auto d = dijkstra(n, g, 0, parent, false);
        printf("room distance\n");
        for (int i = 0; i < n; i++) printf("%d %d\n", i, d[i] == INT_MAX ? -1 : d[i]);
        // path to room 13
        vector<int> path;
        for (int v = 13; v != -1; v = parent[v]) path.push_back(v);
        reverse(path.begin(), path.end());
        printf("PATH_TO_13");
        for (int v : path) printf(" %d", v);
        printf("\n");
    }
}
