// N-Queens by backtracking: one queen per row, columns and diagonals tracked in arrays.
#include <bits/stdc++.h>
using namespace std;
int N;
vector<bool> col, d1, d2;
vector<int> pos;
long long solutions, nodes;
vector<vector<int>> firstSolutions;

void place(int r) {
    nodes++;
    if (r == N) {                                          // all rows filled
        solutions++;
        if (firstSolutions.size() < 2) firstSolutions.push_back(pos);
        return;
    }
    for (int c = 0; c < N; c++) {
        if (col[c] || d1[r + c] || d2[r - c + N - 1]) continue;   // attacked: prune this branch
        col[c] = d1[r + c] = d2[r - c + N - 1] = true;
        pos[r] = c;
        place(r + 1);
        col[c] = d1[r + c] = d2[r - c + N - 1] = false;           // undo (backtrack)
    }
}

int main() {
    printf("n solutions nodes_visited\n");
    for (N = 1; N <= 10; N++) {
        col.assign(N, false); d1.assign(2 * N, false); d2.assign(2 * N, false); pos.assign(N, 0);
        solutions = nodes = 0; firstSolutions.clear();
        place(0);
        printf("%d %lld %lld\n", N, solutions, nodes);
        if (N == 4) for (auto& s : firstSolutions) { printf("SOL4"); for (int c : s) printf(" %d", c + 1); printf("\n"); }
        if (N == 8) { printf("FIRST8"); for (int c : firstSolutions[0]) printf(" %d", c + 1); printf("\n"); }
    }
}
