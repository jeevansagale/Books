// Fractional knapsack (greedy by profit/weight ratio).
#include <bits/stdc++.h>
using namespace std;
struct Item { int id; double p, w; };

int main() {
    vector<Item> it = {{1, 25, 18}, {2, 24, 15}, {3, 15, 10}};
    double M = 20, profit = 0;
    sort(it.begin(), it.end(), [](const Item& x, const Item& y) { return x.p / x.w > y.p / y.w; });
    for (auto& x : it) printf("item %d ratio %.3f\n", x.id, x.p / x.w);
    for (auto& x : it) {
        if (M <= 0) break;
        double take = min(1.0, M / x.w);       // whole item, or the fraction that fits
        profit += take * x.p;
        M -= take * x.w;
        printf("take %.3f of item %d -> profit %.2f, capacity left %.2f\n", take, x.id, profit, M);
    }
    printf("MAX PROFIT %.2f\n", profit);
}
