// LAB 2: Job sequencing with deadlines (greedy: highest profit first, latest free slot <= deadline).
#include <bits/stdc++.h>
using namespace std;
struct Job { int id, deadline, profit; };

int solve(vector<Job> jobs, bool verbose) {
    sort(jobs.begin(), jobs.end(), [](const Job& a, const Job& b) { return a.profit > b.profit; });
    int maxD = 0;
    for (auto& j : jobs) maxD = max(maxD, j.deadline);
    vector<int> slot(maxD + 1, 0);       // slot[t] = job id run in time unit t (0 = free)
    int total = 0;
    for (auto& j : jobs) {
        for (int t = min(maxD, j.deadline); t >= 1; t--) {   // latest free slot first
            if (slot[t] == 0) {
                slot[t] = j.id; total += j.profit;
                if (verbose) printf("job %d (d=%d,p=%d) -> slot %d\n", j.id, j.deadline, j.profit, t);
                break;
            }
        }
    }
    if (verbose) {
        printf("schedule:");
        for (int t = 1; t <= maxD; t++) printf(" %d", slot[t]);
        printf("\n");
    }
    return total;
}

int main() {
    printf("Example A\n");
    int a = solve({{1, 2, 100}, {2, 1, 10}, {3, 2, 15}, {4, 1, 27}}, true);
    printf("PROFIT_A %d\n", a);
    printf("Example B\n");
    int b = solve({{1, 2, 20}, {2, 2, 15}, {3, 1, 10}, {4, 3, 5}, {5, 3, 1}}, true);
    printf("PROFIT_B %d\n", b);
    printf("Lab instance\n");
    int c = solve({{1, 4, 70}, {2, 1, 12}, {3, 1, 18}, {4, 3, 35}, {5, 4, 25}, {6, 2, 55}, {7, 3, 30}}, true);
    printf("PROFIT_LAB %d\n", c);
}
