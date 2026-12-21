// LAB 5: 0/1 knapsack by Branch and Bound with three node-selection strategies: FIFO, LIFO, LC (least cost = best bound first).
#include <bits/stdc++.h>
using namespace std;

struct Item { int w, v; };
struct Node { int level; int profit, weight; double bound; };   // level = items decided so far

vector<Item> items;     // sorted by v/w descending
int W;

// Upper bound: profit so far + fractional fill with the remaining items (relaxation).
double upperBound(int level, int profit, int weight) {
    double b = profit; int cap = W - weight;
    for (int i = level; i < (int)items.size() && cap > 0; i++) {
        if (items[i].w <= cap) { cap -= items[i].w; b += items[i].v; }
        else { b += (double)items[i].v * cap / items[i].w; cap = 0; }
    }
    return b;
}

struct Result { int best; long long generated, expanded; };

Result solve(const string& mode, bool trace) {
    int n = items.size(), best = 0;
    long long generated = 1, expanded = 0;
    deque<Node> dq;                                           // used as queue (FIFO) or stack (LIFO)
    auto cmp = [](const Node& a, const Node& b) { return a.bound < b.bound; };
    priority_queue<Node, vector<Node>, decltype(cmp)> pq(cmp); // LC: largest bound first
    Node root = {0, 0, 0, upperBound(0, 0, 0)};
    if (mode == "LC") pq.push(root); else dq.push_back(root);
    auto empty = [&]() { return mode == "LC" ? pq.empty() : dq.empty(); };
    while (!empty()) {
        Node cur;
        if (mode == "FIFO") { cur = dq.front(); dq.pop_front(); }
        else if (mode == "LIFO") { cur = dq.back(); dq.pop_back(); }
        else { cur = pq.top(); pq.pop(); }
        if (cur.bound <= best || cur.level == n) continue;    // prune: cannot beat the best known
        expanded++;
        if (trace) printf("%s expand level=%d profit=%d weight=%d bound=%.2f\n", mode.c_str(), cur.level, cur.profit, cur.weight, cur.bound);
        Item it = items[cur.level];
        // child 1: exclude the item
        Node ex = {cur.level + 1, cur.profit, cur.weight, upperBound(cur.level + 1, cur.profit, cur.weight)};
        // child 2: include the item (only if it fits)
        bool canInc = cur.weight + it.w <= W;
        Node in = {cur.level + 1, cur.profit + it.v, cur.weight + it.w, 0};
        if (canInc) {
            in.bound = upperBound(in.level, in.profit, in.weight);
            best = max(best, in.profit);                      // every feasible node is a candidate answer
        }
        best = max(best, ex.profit);
        auto push = [&](const Node& x) {
            generated++;
            if (mode == "LC") pq.push(x); else dq.push_back(x);
        };
        if (mode == "LIFO") {                                  // push exclude first so include is explored first
            push(ex); if (canInc) push(in);
        } else {
            if (canInc) push(in);
            push(ex);
        }
    }
    return {best, generated, expanded};
}

int main() {
    // Instance 1: textbook size
    items = {{4, 40}, {7, 42}, {5, 25}, {3, 12}};
    W = 10;
    printf("INSTANCE1 W=%d\nITEMS", W);
    for (auto& i : items) printf(" (%d,%d)", i.w, i.v);
    printf("\nROOT_BOUND %.2f\n", upperBound(0, 0, 0));
    for (string m : {"FIFO", "LIFO", "LC"}) {
        Result r = solve(m, false);
        printf("%s best=%d generated=%lld expanded=%lld\n", m.c_str(), r.best, r.generated, r.expanded);
    }
    printf("LC trace:\n");
    solve("LC", true);
    // Instance 2: 14 items, deterministic formula
    items.clear();
    for (int i = 1; i <= 14; i++) items.push_back({(7 * i) % 13 + 3, (11 * i) % 17 + 5});
    sort(items.begin(), items.end(), [](const Item& a, const Item& b) { return (double)a.v / a.w > (double)b.v / b.w; });
    W = 40;
    printf("INSTANCE2 W=%d\nITEMS", W);
    for (auto& i : items) printf(" (%d,%d)", i.w, i.v);
    printf("\n");
    for (string m : {"FIFO", "LIFO", "LC"}) {
        Result r = solve(m, false);
        printf("%s best=%d generated=%lld expanded=%lld\n", m.c_str(), r.best, r.generated, r.expanded);
    }
    printf("FULL_TREE_NODES %lld\n", (1LL << 15) - 1);
}
