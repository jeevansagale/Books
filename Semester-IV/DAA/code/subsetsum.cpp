// Sum of subsets: backtracking (DFS) and branch-and-bound (FIFO / BFS) with the same bounding function.
#include <bits/stdc++.h>
using namespace std;
vector<int> w;          // weights sorted ascending
int m;                  // target sum
long long nodesBT = 0;

// s = sum chosen so far, k = next item index, r = sum of weights w[k..n-1]
void sumOfSub(int s, int k, int r, vector<int>& x) {
    nodesBT++;
    int n = w.size();
    if (s == m) {                                         // solution found
        printf("SOLUTION");
        for (int i = 0; i < k; i++) if (x[i]) printf(" %d", w[i]);
        printf("\n");
        return;
    }
    if (k == n) return;
    if (s + w[k] <= m) {                                  // bound 1: including item k does not overshoot
        x[k] = 1;
        sumOfSub(s + w[k], k + 1, r - w[k], x);
    }
    if (s + r - w[k] >= m) {                              // bound 2: without item k, target is still reachable
        x[k] = 0;
        sumOfSub(s, k + 1, r - w[k], x);
    }
}

int main() {
    w = {5, 10, 12, 13, 15, 18};
    m = 30;
    int total = accumulate(w.begin(), w.end(), 0);
    vector<int> x(w.size(), 0);
    sumOfSub(0, 0, total, x);
    printf("BACKTRACK_NODES %lld FULL_TREE_NODES %d\n", nodesBT, (1 << (w.size() + 1)) - 1);
    // Branch and bound, FIFO queue of (level, sum, remaining)
    struct S { int k, s, r; };
    queue<S> q;
    q.push({0, 0, total});
    long long nodes = 0, sols = 0;
    int n = w.size();
    while (!q.empty()) {
        S c = q.front(); q.pop();
        nodes++;
        if (c.s == m) { sols++; continue; }
        if (c.k == n) continue;
        if (c.s + w[c.k] <= m) q.push({c.k + 1, c.s + w[c.k], c.r - w[c.k]});
        if (c.s + c.r - w[c.k] >= m) q.push({c.k + 1, c.s, c.r - w[c.k]});
    }
    printf("BNB_FIFO_NODES %lld SOLUTIONS %lld\n", nodes, sols);
}
