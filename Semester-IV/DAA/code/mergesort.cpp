// Merge sort with a comparison counter; worst case checked over all permutations of 8.
#include <bits/stdc++.h>
using namespace std;
long long cmpCount = 0;

void mergeParts(vector<int>& a, int lo, int mid, int hi) {
    vector<int> tmp;
    int i = lo, j = mid + 1;
    while (i <= mid && j <= hi) {      // both halves non-empty
        cmpCount++;
        if (a[i] <= a[j]) tmp.push_back(a[i++]);
        else              tmp.push_back(a[j++]);
    }
    while (i <= mid) tmp.push_back(a[i++]);   // copy leftovers
    while (j <= hi)  tmp.push_back(a[j++]);
    copy(tmp.begin(), tmp.end(), a.begin() + lo);
}

void mergeSort(vector<int>& a, int lo, int hi) {
    if (lo >= hi) return;
    int mid = lo + (hi - lo) / 2;
    mergeSort(a, lo, mid);             // divide: left half
    mergeSort(a, mid + 1, hi);         // divide: right half
    mergeParts(a, lo, mid, hi);        // combine
}

int main() {
    vector<int> a = {38, 27, 43, 3, 9, 82, 10};
    mergeSort(a, 0, (int)a.size() - 1);
    printf("sorted:");
    for (int x : a) printf(" %d", x);
    printf("\n");
    printf("n worst_comparisons_over_all_permutations\n");
    for (int n : {2, 3, 4, 5, 6, 7, 8}) {
        vector<int> p(n);
        iota(p.begin(), p.end(), 0);
        long long worst = 0;
        do {
            vector<int> q = p;
            cmpCount = 0;
            mergeSort(q, 0, n - 1);
            worst = max(worst, cmpCount);
        } while (next_permutation(p.begin(), p.end()));
        printf("%d %lld\n", n, worst);
    }
}
