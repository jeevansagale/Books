// Binary search (iterative) on a sorted array: returns index or -1.
#include <bits/stdc++.h>
using namespace std;

int binarySearch(const vector<int>& a, int key, int& steps, bool trace) {
    int lo = 0, hi = (int)a.size() - 1;
    steps = 0;
    while (lo <= hi) {                       // search space a[lo..hi] is non-empty
        int mid = lo + (hi - lo) / 2;        // safe midpoint (no overflow)
        steps++;
        if (trace) printf("step %d: lo=%d hi=%d mid=%d a[mid]=%d\n", steps, lo, hi, mid, a[mid]);
        if (a[mid] == key) return mid;       // found
        if (a[mid] < key) lo = mid + 1;      // discard left half
        else              hi = mid - 1;      // discard right half
    }
    return -1;                               // space became empty
}

int main() {
    vector<int> a = {3, 8, 14, 21, 27, 35, 42, 56, 63, 71, 88};
    int steps;
    printf("Search 56:\n");
    int r = binarySearch(a, 56, steps, true);
    printf("-> index %d in %d steps\n", r, steps);
    printf("Search 50 (absent):\n");
    r = binarySearch(a, 50, steps, true);
    printf("-> index %d in %d steps\n", r, steps);

    // Worst-case number of loop iterations over every present key and two absent keys
    printf("n worst_steps\n");
    for (int n : {1, 2, 3, 7, 8, 15, 16, 1000, 1000000}) {
        vector<int> b(n);
        iota(b.begin(), b.end(), 0);
        int worst = 0;
        for (int key = -1; key <= n; key++) {
            binarySearch(b, key, steps, false);
            worst = max(worst, steps);
        }
        printf("%d %d\n", n, worst);
    }
}
