// Quick sort with Lomuto partition (pivot = last element).
#include <bits/stdc++.h>
using namespace std;

long long cmpCount = 0;

int partitionLomuto(vector<int>& a, int lo, int hi, bool trace) {
    int pivot = a[hi];                 // choose last element as pivot
    int i = lo - 1;                    // boundary of the "<= pivot" region
    for (int j = lo; j < hi; j++) {
        cmpCount++;
        if (a[j] <= pivot) swap(a[++i], a[j]);   // grow the small region
        if (trace) {
            printf("  j=%d: ", j);
            for (int x : a) printf("%d ", x);
            printf("\n");
        }
    }
    swap(a[i + 1], a[hi]);             // put pivot in its final place
    return i + 1;
}

void quickSort(vector<int>& a, int lo, int hi, bool trace) {
    if (lo >= hi) return;              // 0 or 1 element: already sorted
    int p = partitionLomuto(a, lo, hi, trace);
    if (trace) { printf("pivot placed at %d:", p); for (int x : a) printf(" %d", x); printf("\n"); }
    quickSort(a, lo, p - 1, trace);    // sort left part
    quickSort(a, p + 1, hi, trace);    // sort right part
}

int main() {
    vector<int> a = {7, 2, 1, 8, 6, 3, 5, 4};
    printf("Trace of the first partition (pivot=4):\n");
    {
        vector<int> t = a;
        partitionLomuto(t, 0, (int)t.size() - 1, true);
        printf("after partition:");
        for (int x : t) printf(" %d", x);
        printf("\n");
    }
    cmpCount = 0;
    quickSort(a, 0, (int)a.size() - 1, false);
    printf("sorted:");
    for (int x : a) printf(" %d", x);
    printf("\n");

    printf("n sorted_input_comparisons n(n-1)/2 random_avg_comparisons\n");
    mt19937 rng(12345);
    for (int n : {100, 1000}) {
        vector<int> s(n);
        iota(s.begin(), s.end(), 0);
        cmpCount = 0;
        quickSort(s, 0, n - 1, false);
        long long worst = cmpCount;
        double total = 0;
        for (int t = 0; t < 200; t++) {
            vector<int> r(n);
            iota(r.begin(), r.end(), 0);
            shuffle(r.begin(), r.end(), rng);
            cmpCount = 0;
            quickSort(r, 0, n - 1, false);
            if (!is_sorted(r.begin(), r.end())) { printf("BUG\n"); return 1; }
            total += cmpCount;
        }
        printf("%d %lld %lld %.1f\n", n, worst, (long long)n * (n - 1) / 2, total / 200);
    }
}
