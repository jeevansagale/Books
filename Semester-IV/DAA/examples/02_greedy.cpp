#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <functional>
#include <limits>
#include <numeric>
#include <queue>
#include <stdexcept>
#include <tuple>
#include <vector>
using namespace std;

struct Item { int weight, profit, id; };
struct FractionalResult { double profit; vector<pair<int, double>> chosen; };
FractionalResult fractional_knapsack(vector<Item> items, int capacity) {
    sort(items.begin(), items.end(), [](const Item& a, const Item& b) {
        return (double)a.profit / a.weight > (double)b.profit / b.weight;
    });
    FractionalResult result{0.0, {}};
    for (const auto& item : items) {
        if (capacity == 0) break;
        double fraction = min(1.0, (double)capacity / item.weight);
        result.profit += fraction * item.profit;
        result.chosen.push_back({item.id, fraction});
        capacity -= static_cast<int>(fraction * item.weight);
    }
    return result;
}

struct Job { int id, deadline, profit; };
struct JobResult { int profit; vector<int> sequence; };
JobResult job_sequencing(vector<Job> jobs) {
    sort(jobs.begin(), jobs.end(), [](const Job& a, const Job& b) { return a.profit > b.profit; });
    int max_deadline = 0;
    for (const auto& j : jobs) max_deadline = max(max_deadline, j.deadline);
    vector<int> parent(max_deadline + 1);
    iota(parent.begin(), parent.end(), 0);
    function<int(int)> find = [&](int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); };
    vector<int> slots(max_deadline + 1, -1);
    int total = 0;
    for (const auto& job : jobs) {
        int slot = find(min(job.deadline, max_deadline));
        if (slot > 0) {
            slots[slot] = job.id;
            total += job.profit;
            parent[slot] = find(slot - 1);
        }
    }
    vector<int> sequence;
    for (int t = 1; t <= max_deadline; ++t) if (slots[t] != -1) sequence.push_back(slots[t]);
    return {total, sequence};
}

using Edge = pair<int, int>; // neighbour, weight
vector<long long> dijkstra(const vector<vector<Edge>>& graph, int source) {
    const long long INF = numeric_limits<long long>::max() / 4;
    int n = (int)graph.size();
    vector<long long> dist(n, INF);
    priority_queue<pair<long long,int>, vector<pair<long long,int>>, greater<pair<long long,int>>> pq;
    dist[source] = 0; pq.push({0, source});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (d != dist[u]) continue; // ignore stale heap entries
        for (auto [v, w] : graph[u]) {
            if (w < 0) throw invalid_argument("Dijkstra requires non-negative edge weights.");
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                pq.push({dist[v], v});
            }
        }
    }
    for (auto& d : dist) if (d == INF) d = -1;
    return dist;
}

struct DSU {
    vector<int> p, r;
    explicit DSU(int n) : p(n), r(n, 0) { iota(p.begin(), p.end(), 0); }
    int find(int x) { return p[x] == x ? x : p[x] = find(p[x]); }
    bool unite(int a, int b) {
        a = find(a); b = find(b); if (a == b) return false;
        if (r[a] < r[b]) swap(a, b);
        p[b] = a;
        if (r[a] == r[b]) ++r[a];
        return true;
    }
};
long long kruskal_mst(int n, vector<tuple<int,int,int>> edges) {
    sort(edges.begin(), edges.end());
    DSU dsu(n); long long total = 0; int used = 0;
    for (auto [w, u, v] : edges) if (dsu.unite(u, v)) { total += w; ++used; }
    if (used != n - 1) throw runtime_error("Graph is disconnected; no spanning tree exists.");
    return total;
}

int main() {
    auto f = fractional_knapsack({{10,60,1},{20,100,2},{30,120,3}}, 50);
    assert(abs(f.profit - 240.0) < 1e-9);
    auto jobs = job_sequencing({{1,2,100},{2,1,19},{3,2,27},{4,1,25},{5,3,15}});
    assert(jobs.profit == 142);

    // 15 rooms (0..14); room 14 is deliberately unreachable.
    vector<vector<Edge>> g(15);
    auto add = [&](int u, int v, int w) { g[u].push_back({v,w}); g[v].push_back({u,w}); };
    add(0,1,4); add(0,2,3); add(1,3,5); add(2,3,2); add(2,4,7); add(3,5,3);
    add(4,5,1); add(5,6,6); add(6,7,2); add(7,8,4); add(8,9,2); add(9,10,3);
    add(10,11,1); add(11,12,5); add(12,13,2);
    auto dist = dijkstra(g, 0);
    assert(dist[0] == 0 && dist[3] == 5 && dist[13] == 33 && dist[14] == -1);
    assert(kruskal_mst(4, {{1,0,1},{3,0,2},{2,1,2},{4,1,3},{5,2,3}}) == 7);
    bool rejected_negative = false;
    try { dijkstra({{{1,-1}},{}}, 0); }
    catch (const invalid_argument&) { rejected_negative = true; }
    assert(rejected_negative);

    cout << "Fractional knapsack maximum value = " << f.profit << '\n';
    cout << "Job sequencing profit = " << jobs.profit << "; slots = ";
    for (int id : jobs.sequence) cout << id << ' ';
    cout << '\n';
    cout << "Dijkstra from room 0: "; for (auto d : dist) cout << d << ' '; cout << "(unreachable = -1)\n";
    cout << "Kruskal MST weight = 7\n";
    cout << "Negative-edge Dijkstra guard = passed\n";
    cout << "All greedy assertions passed.\n";
}
