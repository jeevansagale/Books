// Optimal Binary Search Tree (Horowitz-Sahani formulation, with success p[i] and failure q[i] weights).
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n = 4;
    vector<int> p = {0, 3, 3, 1, 1};         // p[1..n]: successful search weights
    vector<int> q = {2, 3, 1, 1, 1};         // q[0..n]: unsuccessful search weights
    vector<vector<int>> w(n + 2, vector<int>(n + 2, 0)), c = w, r = w;
    for (int i = 0; i <= n; i++) { w[i][i] = q[i]; c[i][i] = 0; r[i][i] = 0; }
    for (int len = 1; len <= n; len++)
        for (int i = 0; i + len <= n; i++) {
            int j = i + len;
            w[i][j] = w[i][j - 1] + p[j] + q[j];          // total weight of keys i+1..j
            int best = INT_MAX, bk = -1;
            for (int k = i + 1; k <= j; k++) {            // try every key as the root
                int cost = c[i][k - 1] + c[k][j];
                if (cost < best) { best = cost; bk = k; }
            }
            c[i][j] = best + w[i][j];
            r[i][j] = bk;
        }
    for (int len = 0; len <= n; len++) {
        printf("len %d:", len);
        for (int i = 0; i + len <= n; i++) printf("  [w=%d c=%d r=%d]", w[i][i + len], c[i][i + len], r[i][i + len]);
        printf("\n");
    }
    printf("COST %d ROOT %d\n", c[0][n], r[0][n]);
}
