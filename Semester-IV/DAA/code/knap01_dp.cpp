// 0/1 knapsack by dynamic programming, plus the greedy-by-ratio counter-example.
#include <bits/stdc++.h>
using namespace std;

int knapDP(const vector<int>& w, const vector<int>& v, int W, bool show) {
    int n = w.size();
    vector<vector<int>> K(n + 1, vector<int>(W + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int c = 0; c <= W; c++) {
            K[i][c] = K[i - 1][c];                                           // skip item i
            if (w[i - 1] <= c) K[i][c] = max(K[i][c], K[i - 1][c - w[i - 1]] + v[i - 1]);  // take item i
        }
    if (show) {
        printf("TABLE\n");
        for (int i = 0; i <= n; i++) { for (int c = 0; c <= W; c++) printf("%3d", K[i][c]); printf("\n"); }
        printf("CHOSEN:");
        int c = W;
        for (int i = n; i >= 1; i--)                                         // trace back
            if (K[i][c] != K[i - 1][c]) { printf(" %d", i); c -= w[i - 1]; }
        printf("\n");
    }
    return K[n][W];
}

int main() {
    printf("Instance 1\n");
    int r = knapDP({2, 3, 4, 5}, {3, 4, 5, 6}, 5, true);
    printf("OPT1 %d\n", r);
    printf("Instance 2 (greedy fails)\n");
    vector<int> w = {10, 20, 30}, v = {60, 100, 120};
    int W = 50;
    int opt = knapDP(w, v, W, true);
    // greedy by ratio (items already sorted by ratio 6,5,4)
    int cap = W, g = 0;
    for (int i = 0; i < 3; i++) if (w[i] <= cap) { cap -= w[i]; g += v[i]; }
    printf("GREEDY %d OPT2 %d\n", g, opt);
}
