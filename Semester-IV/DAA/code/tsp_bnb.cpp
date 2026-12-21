// Travelling Salesman by Branch and Bound using reduced cost matrices (least-cost / best-first search).
#include <bits/stdc++.h>
using namespace std;
const int INF = 1000000;
typedef vector<vector<int>> Mat;
int N;

// Subtract row minima then column minima; return the total amount subtracted (the lower-bound increase).
int reduceMatrix(Mat& m) {
    int total = 0;
    for (int i = 0; i < N; i++) {
        int mn = INF;
        for (int j = 0; j < N; j++) mn = min(mn, m[i][j]);
        if (mn > 0 && mn < INF) { for (int j = 0; j < N; j++) if (m[i][j] < INF) m[i][j] -= mn; total += mn; }
    }
    for (int j = 0; j < N; j++) {
        int mn = INF;
        for (int i = 0; i < N; i++) mn = min(mn, m[i][j]);
        if (mn > 0 && mn < INF) { for (int i = 0; i < N; i++) if (m[i][j] < INF) m[i][j] -= mn; total += mn; }
    }
    return total;
}

struct Node { Mat m; int cost; int city; int level; vector<int> path; };
struct Cmp { bool operator()(const Node& a, const Node& b) const { return a.cost > b.cost; } };  // smallest cost first

int main() {
    Mat c = {{INF,20,30,10,11},{15,INF,16,4,2},{3,5,INF,2,4},{19,6,18,INF,3},{16,4,7,16,INF}};
    N = c.size();
    Mat root = c;
    int rootCost = reduceMatrix(root);
    printf("ROOT_LOWER_BOUND %d\n", rootCost);
    priority_queue<Node, vector<Node>, Cmp> pq;
    pq.push({root, rootCost, 0, 0, {0}});
    int generated = 1, expanded = 0;
    while (!pq.empty()) {
        Node cur = pq.top(); pq.pop();
        expanded++;
        if (cur.level == N - 1) {                       // all cities visited: close the tour
            printf("OPTIMAL_COST %d\nTOUR", cur.cost);
            for (int x : cur.path) printf(" %d", x + 1);
            printf(" 1\nGENERATED %d EXPANDED %d\n", generated, expanded);
            return 0;
        }
        for (int j = 0; j < N; j++) {
            if (cur.m[cur.city][j] >= INF) continue;     // edge forbidden or city already used
            Node ch = cur;
            ch.cost = cur.cost + cur.m[cur.city][j];     // cost of edge (city -> j) in the reduced matrix
            for (int k = 0; k < N; k++) { ch.m[cur.city][k] = INF; ch.m[k][j] = INF; }  // leave city / enter j used
            ch.m[j][0] = INF;                            // forbid returning to start too early
            ch.cost += reduceMatrix(ch.m);
            ch.city = j; ch.level = cur.level + 1; ch.path.push_back(j);
            generated++;
            printf("node: path");
            for (int x : ch.path) printf(" %d", x + 1);
            printf("  lower bound %d\n", ch.cost);
            pq.push(ch);
        }
    }
}
