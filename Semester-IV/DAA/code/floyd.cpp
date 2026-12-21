// LAB 4: Floyd-Warshall all-pairs shortest paths (phone-line / city-to-city cost problem).
#include <bits/stdc++.h>
using namespace std;
const int INF = 1000000000;

void printMat(const vector<vector<int>>& d, const char* title) {
    printf("%s\n", title);
    for (auto& row : d) {
        for (int x : row) { if (x >= INF) printf("  inf"); else printf("%5d", x); }
        printf("\n");
    }
}

int main() {
    // ---- Part A: 4-city trace ----
    {
        int n = 4;
        vector<vector<int>> d(n, vector<int>(n, INF));
        for (int i = 0; i < n; i++) d[i][i] = 0;
        d[0][1] = 3; d[0][3] = 7; d[1][0] = 8; d[1][2] = 2; d[2][0] = 5; d[2][3] = 1; d[3][0] = 2;
        printMat(d, "D0");
        for (int k = 0; k < n; k++) {                     // allow city k as an intermediate stop
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (d[i][k] < INF && d[k][j] < INF && d[i][k] + d[k][j] < d[i][j])
                        d[i][j] = d[i][k] + d[k][j];
            char t[16]; sprintf(t, "D%d", k + 1);
            printMat(d, t);
        }
    }
    // ---- Part B: 6 cities, with path reconstruction ----
    {
        int n = 6;
        vector<vector<int>> d(n, vector<int>(n, INF)), nxt(n, vector<int>(n, -1));
        for (int i = 0; i < n; i++) { d[i][i] = 0; nxt[i][i] = i; }
        int E[][3] = {{0,1,10},{0,2,15},{1,3,12},{1,4,15},{2,4,10},{3,5,1},{3,4,2},{4,5,5},{5,0,3},{2,0,6}};
        for (auto& e : E) { d[e[0]][e[1]] = e[2]; nxt[e[0]][e[1]] = e[1]; }
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (d[i][k] < INF && d[k][j] < INF && d[i][k] + d[k][j] < d[i][j]) {
                        d[i][j] = d[i][k] + d[k][j];
                        nxt[i][j] = nxt[i][k];            // first hop of the better route
                    }
        printf("FINAL6\n");
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) printf("%d ", d[i][j] >= INF ? -1 : d[i][j]);
            printf("\n");
        }
        printf("PATH 0->5:");
        for (int v = 0; v != 5; v = nxt[v][5]) printf(" %d", v);
        printf(" 5\n");
    }
}
