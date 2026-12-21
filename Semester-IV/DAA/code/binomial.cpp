// Binomial coefficient C(n,k) by dynamic programming (Pascal's triangle).
#include <bits/stdc++.h>
using namespace std;

long long binomial(int n, int k) {
    vector<long long> row(k + 1, 0);       // only one row is kept: O(k) space
    row[0] = 1;
    for (int i = 1; i <= n; i++)
        for (int j = min(i, k); j >= 1; j--)   // right-to-left so row[j-1] is still the old row
            row[j] += row[j - 1];              // C(i,j) = C(i-1,j) + C(i-1,j-1)
    return row[k];
}

int main() {
    int n = 7, k = 4;
    vector<vector<long long>> C(n + 1, vector<long long>(k + 1, 0));
    for (int i = 0; i <= n; i++)
        for (int j = 0; j <= min(i, k); j++)
            C[i][j] = (j == 0 || j == i) ? 1 : C[i - 1][j] + C[i - 1][j - 1];
    printf("TABLE\n");
    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= k; j++) printf("%lld ", C[i][j]);
        printf("\n");
    }
    printf("C(7,4)=%lld C(30,15)=%lld C(40,20)=%lld\n", binomial(7, 4), binomial(30, 15), binomial(40, 20));
}
