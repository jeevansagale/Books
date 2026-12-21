#include <algorithm>
#include <cassert>
#include <cmath>
#include <functional>
#include <iostream>
#include <numeric>
#include <queue>
#include <stack>
#include <vector>
using namespace std;

struct Item { int weight, profit, id; double ratio; };
struct Node { int level, weight, profit; double bound; vector<int> picked; };
enum class Strategy { FIFO, LIFO, LC };

// Fractional relaxation is an upper bound for the remaining 0/1 choices.
double bound_of(const Node& node, const vector<Item>& a, int capacity) {
    if (node.weight > capacity) return 0;
    double bound = node.profit;
    int total_weight = node.weight;
    int i = node.level;
    while (i < (int)a.size() && total_weight + a[i].weight <= capacity) {
        total_weight += a[i].weight;
        bound += a[i].profit;
        ++i;
    }
    if (i < (int)a.size()) bound += (capacity - total_weight) * a[i].ratio;
    return bound;
}

struct Result { int profit; vector<int> picked_ids; int expanded; };
Result knapsack_bnb(vector<Item> items, int capacity, Strategy strategy) {
    for (auto& x : items) x.ratio = (double)x.profit / x.weight;
    sort(items.begin(), items.end(), [](const Item& a, const Item& b) { return a.ratio > b.ratio; });
    Node root{0,0,0,0,{}}; root.bound = bound_of(root, items, capacity);
    int best = 0, expanded = 0; vector<int> best_ids;
    queue<Node> fifo; stack<Node> lifo;
    auto cmp = [](const Node& a, const Node& b) { return a.bound < b.bound; };
    priority_queue<Node, vector<Node>, decltype(cmp)> lc(cmp);
    if (strategy == Strategy::FIFO) fifo.push(root);
    else if (strategy == Strategy::LIFO) lifo.push(root);
    else lc.push(root);
    auto has = [&]() { return strategy == Strategy::FIFO ? !fifo.empty() : strategy == Strategy::LIFO ? !lifo.empty() : !lc.empty(); };
    auto pop = [&]() { Node n; if (strategy == Strategy::FIFO) { n=fifo.front(); fifo.pop(); } else if (strategy == Strategy::LIFO) { n=lifo.top(); lifo.pop(); } else { n=lc.top(); lc.pop(); } return n; };
    auto push = [&](Node n) { if (strategy == Strategy::FIFO) fifo.push(move(n)); else if (strategy == Strategy::LIFO) lifo.push(move(n)); else lc.push(move(n)); };
    while (has()) {
        Node u = pop();
        if (u.bound <= best || u.level >= (int)items.size()) continue;
        ++expanded;
        const Item& item = items[u.level];
        Node include = u;
        include.level = u.level + 1;
        include.weight += item.weight;
        include.profit += item.profit;
        include.picked.push_back(item.id);
        if (include.weight <= capacity) {
            if (include.profit > best) { best = include.profit; best_ids = include.picked; }
            include.bound = bound_of(include, items, capacity);
            if (include.bound > best) push(include);
        }
        Node exclude = u;
        exclude.level = u.level + 1;
        exclude.bound = bound_of(exclude, items, capacity);
        if (exclude.bound > best) push(exclude);
    }
    sort(best_ids.begin(), best_ids.end());
    return {best, best_ids, expanded};
}

// Branch-and-bound subset sum for positive integers. Remaining-sum is an upper bound.
bool subset_sum_bnb(const vector<int>& a, int target, vector<int>& chosen) {
    int n = (int)a.size();
    vector<int> suffix(n + 1, 0);
    for (int i = n - 1; i >= 0; --i) suffix[i] = suffix[i + 1] + a[i];
    function<bool(int,int)> dfs = [&](int i, int sum) {
        if (sum == target) return true;
        if (i == n || sum > target || sum + suffix[i] < target) return false;
        chosen.push_back(a[i]);
        if (dfs(i + 1, sum + a[i])) return true;
        chosen.pop_back();
        return dfs(i + 1, sum);
    };
    return dfs(0, 0);
}

// TSP best-first branch-and-bound for a complete, symmetric cost matrix.
// Lower bound = path cost + MST(unvisited) + cheapest current-to-unvisited
// edge + cheapest unvisited-to-start edge. It is intentionally an under-estimate.
long long mst_cost(const vector<vector<int>>& c, const vector<int>& nodes) {
    if (nodes.size() <= 1) return 0;
    int m = (int)nodes.size(); vector<int> best(m, 1e9); vector<bool> used(m, false); best[0] = 0;
    long long sum = 0;
    for (int it = 0; it < m; ++it) {
        int v = -1;
        for (int i = 0; i < m; ++i) if (!used[i] && (v == -1 || best[i] < best[v])) v = i;
        used[v] = true; sum += best[v];
        for (int u = 0; u < m; ++u) if (!used[u]) best[u] = min(best[u], c[nodes[v]][nodes[u]]);
    }
    return sum;
}
struct TNode { vector<int> path; vector<bool> seen; int current; long long cost, bound; };
struct TCompare { bool operator()(const TNode& a, const TNode& b) const { return a.bound > b.bound; } };
long long tsp_lc(const vector<vector<int>>& c) {
    int n = (int)c.size();
    if (n < 2) return 0;
    auto lower = [&](const TNode& x) -> long long {
        vector<int> rem; for (int i = 0; i < n; ++i) if (!x.seen[i]) rem.push_back(i);
        if (rem.empty()) return x.cost + c[x.current][0];
        int from = 1e9, to = 1e9;
        for (int v : rem) { from = min(from, c[x.current][v]); to = min(to, c[v][0]); }
        return x.cost + from + mst_cost(c, rem) + to;
    };
    priority_queue<TNode, vector<TNode>, TCompare> pq;
    TNode root{{0}, vector<bool>(n,false), 0, 0, 0}; root.seen[0] = true; root.bound = lower(root); pq.push(root);
    long long best = (long long)4e18;
    while (!pq.empty()) {
        TNode u = pq.top(); pq.pop();
        if (u.bound >= best) continue;
        if ((int)u.path.size() == n) { best = min(best, u.cost + c[u.current][0]); continue; }
        for (int v = 1; v < n; ++v) if (!u.seen[v]) {
            TNode child = u; child.current = v; child.cost += c[u.current][v];
            child.seen[v] = true; child.path.push_back(v); child.bound = lower(child);
            if (child.bound < best) pq.push(move(child));
        }
    }
    return best;
}

int main() {
    vector<Item> items{{2,40,1,0},{3,50,2,0},{4,65,3,0},{5,70,4,0}};
    auto f = knapsack_bnb(items, 7, Strategy::FIFO);
    auto l = knapsack_bnb(items, 7, Strategy::LIFO);
    auto lc = knapsack_bnb(items, 7, Strategy::LC);
    assert(f.profit == 115 && l.profit == 115 && lc.profit == 115);
    // Verify all three node-selection policies against exhaustive search on small cases.
    for (int trial = 0; trial < 25; ++trial) {
        vector<Item> sample;
        int n = 1 + trial % 8, capacity = 2 + trial % 12;
        for (int i = 0; i < n; ++i) sample.push_back({1 + (i * 3 + trial) % 7, 5 + (i * 7 + trial) % 31, i + 1, 0});
        int brute = 0;
        for (int mask = 0; mask < (1 << n); ++mask) {
            int weight = 0, profit = 0;
            for (int i = 0; i < n; ++i) if (mask & (1 << i)) { weight += sample[i].weight; profit += sample[i].profit; }
            if (weight <= capacity) brute = max(brute, profit);
        }
        assert(knapsack_bnb(sample, capacity, Strategy::FIFO).profit == brute);
        assert(knapsack_bnb(sample, capacity, Strategy::LIFO).profit == brute);
        assert(knapsack_bnb(sample, capacity, Strategy::LC).profit == brute);
    }

    vector<int> subset; assert(subset_sum_bnb({5,10,12,13,15,18}, 30, subset));
    assert(accumulate(subset.begin(), subset.end(), 0) == 30);

    vector<vector<int>> costs{{0,10,15,20},{10,0,35,25},{15,35,0,30},{20,25,30,0}};
    long long best_tour = tsp_lc(costs);
    assert(best_tour == 80);

    cout << "0/1 knapsack B&B profits: FIFO=" << f.profit << ", LIFO=" << l.profit << ", LC=" << lc.profit << '\n';
    cout << "Best selected item IDs = "; for (int id : lc.picked_ids) cout << id << ' '; cout << '\n';
    cout << "Expanded nodes: FIFO=" << f.expanded << ", LIFO=" << l.expanded << ", LC=" << lc.expanded << '\n';
    cout << "25 deterministic knapsack cases cross-checked across FIFO/LIFO/LC = passed\n";
    cout << "B&B subset sum target 30 found = "; for (int x : subset) cout << x << ' '; cout << '\n';
    cout << "TSP least-cost B&B optimal tour cost = " << best_tour << '\n';
    cout << "All branch-and-bound assertions passed.\n";
}
