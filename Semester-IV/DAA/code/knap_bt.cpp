// 0/1 knapsack by backtracking (DFS) with a fractional upper bound for pruning.
#include <bits/stdc++.h>
using namespace std;
struct Item { int w, v; };
vector<Item> it; int W, best; long long nodes;

double bound(int k, int p, int wt) {
    double b = p; int cap = W - wt;
    for (int i = k; i < (int)it.size() && cap > 0; i++) {
        if (it[i].w <= cap) { cap -= it[i].w; b += it[i].v; }
        else { b += (double)it[i].v * cap / it[i].w; cap = 0; }
    }
    return b;
}
void bt(int k, int p, int wt) {
    nodes++;
    best = max(best, p);
    if (k == (int)it.size()) return;
    if (wt + it[k].w <= W) bt(k + 1, p + it[k].v, wt + it[k].w);   // include (if feasible)
    if (bound(k + 1, p, wt) > best) bt(k + 1, p, wt);              // exclude only if it can still beat best
}
int main() {
    it = {{4, 40}, {7, 42}, {5, 25}, {3, 12}}; W = 10; best = 0; nodes = 0;
    bt(0, 0, 0);
    printf("INSTANCE1 best=%d nodes=%lld\n", best, nodes);
    it.clear();
    for (int i = 1; i <= 14; i++) it.push_back({(7 * i) % 13 + 3, (11 * i) % 17 + 5});
    sort(it.begin(), it.end(), [](const Item& a, const Item& b) { return (double)a.v / a.w > (double)b.v / b.w; });
    W = 40; best = 0; nodes = 0;
    bt(0, 0, 0);
    printf("INSTANCE2 best=%d nodes=%lld full_tree=%lld\n", best, nodes, (1LL << 15) - 1);
}
