#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>

using boost::multiprecision::cpp_int;
using namespace std;

int binary_search_index(const vector<int>& a, int key) {
    int lo = 0, hi = static_cast<int>(a.size()) - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2; // avoids (lo + hi) overflow
        if (a[mid] == key) return mid;
        if (a[mid] < key) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}

int partition_last_pivot(vector<int>& a, int low, int high) {
    int pivot = a[high];
    int boundary = low;
    for (int j = low; j < high; ++j) {
        if (a[j] <= pivot) {
            swap(a[boundary], a[j]);
            ++boundary;
        }
    }
    swap(a[boundary], a[high]);
    return boundary;
}

void quick_sort(vector<int>& a, int low, int high) {
    if (low >= high) return;
    int p = partition_last_pivot(a, low, high);
    quick_sort(a, low, p - 1);
    quick_sort(a, p + 1, high);
}

void merge_ranges(vector<int>& a, int left, int mid, int right) {
    vector<int> merged;
    merged.reserve(right - left + 1);
    int i = left, j = mid + 1;
    while (i <= mid && j <= right) {
        if (a[i] <= a[j]) merged.push_back(a[i++]);
        else merged.push_back(a[j++]);
    }
    while (i <= mid) merged.push_back(a[i++]);
    while (j <= right) merged.push_back(a[j++]);
    copy(merged.begin(), merged.end(), a.begin() + left);
}

void merge_sort(vector<int>& a, int left, int right) {
    if (left >= right) return;
    int mid = left + (right - left) / 2;
    merge_sort(a, left, mid);
    merge_sort(a, mid + 1, right);
    merge_ranges(a, left, mid, right);
}

cpp_int karatsuba(cpp_int x, cpp_int y) {
    if (x < 0 || y < 0) throw invalid_argument("This demonstration accepts non-negative integers.");
    if (x < 10 || y < 10) return x * y;
    string sx = x.convert_to<string>(), sy = y.convert_to<string>();
    size_t n = max(sx.size(), sy.size());
    size_t m = n / 2;
    cpp_int base = 1;
    for (size_t i = 0; i < m; ++i) base *= 10;
    cpp_int a = x / base, b = x % base;
    cpp_int c = y / base, d = y % base;
    cpp_int z0 = karatsuba(b, d);
    cpp_int z2 = karatsuba(a, c);
    cpp_int z1 = karatsuba(a + b, c + d) - z2 - z0;
    return z2 * base * base + z1 * base + z0;
}

int main() {
    vector<int> sorted{2, 5, 8, 12, 16, 23, 38};
    assert(binary_search_index(sorted, 16) == 4);
    assert(binary_search_index(sorted, 7) == -1);

    vector<int> q{9, -3, 7, 1, 0, 12, 4};
    quick_sort(q, 0, static_cast<int>(q.size()) - 1);
    assert(is_sorted(q.begin(), q.end()));

    vector<int> m{9, -3, 7, 1, 0, 12, 4};
    merge_sort(m, 0, static_cast<int>(m.size()) - 1);
    assert(is_sorted(m.begin(), m.end()));
    assert(q == m);

    // Deterministic randomized differential tests against the standard library.
    mt19937 rng(42);
    uniform_int_distribution<int> value_dist(-100, 100);
    for (int trial = 0; trial < 100; ++trial) {
        vector<int> sample(trial % 53);
        for (int& v : sample) v = value_dist(rng);
        vector<int> expected_sample = sample;
        sort(expected_sample.begin(), expected_sample.end());
        vector<int> quick_sample = sample, merge_sample = sample;
        quick_sort(quick_sample, 0, static_cast<int>(quick_sample.size()) - 1);
        merge_sort(merge_sample, 0, static_cast<int>(merge_sample.size()) - 1);
        assert(quick_sample == expected_sample && merge_sample == expected_sample);
    }

    cpp_int x("123456789012345"), y("987654321098765");
    cpp_int product = karatsuba(x, y);
    cpp_int expected("121932631137021071359549253925");
    assert(product == expected);

    cout << "binary_search(16) index = 4; missing key = -1\n";
    cout << "quick_sort = "; for (int v : q) cout << v << ' '; cout << '\n';
    cout << "merge_sort matches quick_sort = true (100 deterministic random cases)\n";
    cout << "Karatsuba product = " << product << '\n';
    cout << "All divide-and-conquer assertions passed.\n";
}
