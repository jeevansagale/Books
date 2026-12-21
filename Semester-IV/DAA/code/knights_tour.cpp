// LAB 6: Knight's tour on an N x N board by backtracking (optionally ordered by Warnsdorff's rule).
#include <bits/stdc++.h>
using namespace std;
int N;
vector<vector<int>> board;
long long nodes, limitNodes;
const int dx[8] = {2, 1, -1, -2, -2, -1, 1, 2};
const int dy[8] = {1, 2, 2, 1, -1, -2, -2, -1};

bool inside(int x, int y) { return x >= 0 && y >= 0 && x < N && y < N && board[x][y] == 0; }
int degree(int x, int y) { int c = 0; for (int k = 0; k < 8; k++) if (inside(x + dx[k], y + dy[k])) c++; return c; }

bool tour(int x, int y, int step, bool warnsdorff) {
    nodes++;
    if (nodes > limitNodes) return false;
    board[x][y] = step;                                   // place the knight, numbering the move
    if (step == N * N) return true;                       // every square visited exactly once
    vector<pair<int,int>> cand;                           // (degree, move index)
    for (int k = 0; k < 8; k++) {
        int nx = x + dx[k], ny = y + dy[k];
        if (inside(nx, ny)) cand.push_back({warnsdorff ? degree(nx, ny) : 0, k});
    }
    stable_sort(cand.begin(), cand.end());                // Warnsdorff: fewest onward moves first
    for (auto& c : cand)
        if (tour(x + dx[c.second], y + dy[c.second], step + 1, warnsdorff)) return true;
    board[x][y] = 0;                                      // dead end: undo
    return false;
}

void run(int n, bool w) {
    N = n; board.assign(N, vector<int>(N, 0)); nodes = 0; limitNodes = 50000000;
    bool ok = tour(0, 0, 1, w);
    printf("BOARD N=%d warnsdorff=%d found=%d nodes=%lld\n", N, (int)w, (int)ok, nodes);
    if (ok) for (auto& r : board) { for (int v : r) printf("%3d", v); printf("\n"); }
}

int main() {
    run(4, false);      // exhaustive: no tour exists from (0,0)
    run(5, false);
    run(6, true);
    run(8, true);
    run(8, false);      // plain backtracking on 8x8 (capped)
}
