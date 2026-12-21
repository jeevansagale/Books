#!/usr/bin/env python3
"""Independent Python checks for numeric examples and recurrence claims in the DAA guide."""
from functools import lru_cache
from math import comb, log2

# Exact operation-count recurrences for n = powers of two.
@lru_cache(None)
def merge_like(n: int) -> int:
    if n == 1:
        return 1
    return 2 * merge_like(n // 2) + n

@lru_cache(None)
def binary_like(n: int) -> int:
    if n == 1:
        return 1
    return binary_like(n // 2) + 1

@lru_cache(None)
def karatsuba_like(n: int) -> int:
    if n == 1:
        return 1
    return 3 * karatsuba_like(n // 2) + n

# Substitution example T(n) = T(n-1) + n, T(1)=1.
def sum_recurrence(n: int) -> int:
    t = 1
    for k in range(2, n + 1):
        t += k
    return t

# 0/1 knapsack dynamic programming; independent of the C++ implementation.
def knapsack01(weights, profits, capacity):
    dp = [[0] * (capacity + 1) for _ in range(len(weights) + 1)]
    for i, (w, p) in enumerate(zip(weights, profits), 1):
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], p + dp[i - 1][c - w])
    return dp[-1][-1], dp

# Exact brute-force check for a small fractional knapsack worked example.
def fractional_knapsack(items, capacity):
    items = sorted(items, key=lambda x: x[1] / x[0], reverse=True)
    value = 0.0
    taken = []
    for weight, profit, label in items:
        if capacity <= 0:
            break
        fraction = min(1.0, capacity / weight)
        value += fraction * profit
        capacity -= fraction * weight
        taken.append((label, fraction))
    return value, taken

# Small Floyd-Warshall worked example.
def floyd_warshall(d):
    n = len(d)
    out = [row[:] for row in d]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                out[i][j] = min(out[i][j], out[i][k] + out[k][j])
    return out

assert merge_like(16) == 80
assert merge_like(16) == 16 * int(log2(16)) + 16
assert binary_like(16) == 5
assert sum_recurrence(10) == 55
assert karatsuba_like(16) == 3**4 + sum(3**i * 16 // (2**i) for i in range(4))
assert comb(5, 2) == 10
assert knapsack01([2, 3, 4, 5], [3, 4, 5, 6], 5)[0] == 7
frac, _ = fractional_knapsack([(10, 60, "A"), (20, 100, "B"), (30, 120, "C")], 50)
assert abs(frac - 240.0) < 1e-9
INF = 10**9
fw = floyd_warshall([[0, 3, 10, INF], [INF, 0, 2, 8], [INF, INF, 0, 1], [INF, INF, INF, 0]])
assert fw[0][3] == 6 and fw[1][3] == 3
assert 10**15 * 10**15 == 10**30

# Dijkstra example, checked independently with a simple O(V^2) implementation.
rooms = 15
adj = [[] for _ in range(rooms)]
room_edges = [(0,1,4),(0,2,3),(1,3,5),(2,3,2),(2,4,7),(3,5,3),(4,5,1),
              (5,6,6),(6,7,2),(7,8,4),(8,9,2),(9,10,3),(10,11,1),(11,12,5),(12,13,2)]
for u, v, w in room_edges:
    adj[u].append((v,w)); adj[v].append((u,w))
dist = [float('inf')] * rooms; used = [False] * rooms; dist[0] = 0
for _ in range(rooms):
    candidates = [i for i in range(rooms) if not used[i]]
    u = min(candidates, key=lambda i: dist[i])
    if dist[u] == float('inf'):
        break
    used[u] = True
    for v, w in adj[u]:
        dist[v] = min(dist[v], dist[u] + w)
assert dist[:-1] == [0,4,3,5,9,8,14,16,20,22,25,26,31,33]
assert dist[14] == float('inf')

# Branch-and-bound knapsack optimum independently checked by exhaustive enumeration.
weights, profits, cap = [2,3,4,5], [40,50,65,70], 7
best = max(sum(profits[i] for i in range(4) if mask & (1 << i))
           for mask in range(1 << 4)
           if sum(weights[i] for i in range(4) if mask & (1 << i)) <= cap)
assert best == 115

# TSP example independently checked over every non-equivalent permutation.
costs = [[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]
from itertools import permutations
best_tour = min(costs[0][p[0]] + costs[p[0]][p[1]] + costs[p[1]][p[2]] + costs[p[2]][0]
                for p in permutations([1,2,3]))
assert best_tour == 80

# Generate the quicksort first-partition trace used in the text.
def first_partition(values):
    a = values[:]
    pivot = a[-1]
    boundary = 0
    for j in range(len(a) - 1):
        if a[j] <= pivot:
            a[boundary], a[j] = a[j], a[boundary]
            boundary += 1
    a[boundary], a[-1] = a[-1], a[boundary]
    return a, boundary
partitioned, pivot_index = first_partition([9,3,7,1,0,12,4])
assert partitioned == [3,1,0,4,7,12,9] and pivot_index == 3

# Construct the complete DP table printed in the worked 0/1-knapsack example.
knap_value, knap_table = knapsack01([2,3,4,5], [3,4,5,6], 5)

print("Independent Python verification: PASS")
print(f"T(n)=2T(n/2)+n, T(1)=1, n=16 -> {merge_like(16)}")
print(f"T(n)=T(n/2)+1, T(1)=1, n=16 -> {binary_like(16)}")
print(f"T(n)=T(n-1)+n, T(1)=1, n=10 -> {sum_recurrence(10)}")
print(f"T(n)=3T(n/2)+n, T(1)=1, n=16 -> {karatsuba_like(16)}")
print(f"C(5,2) -> {comb(5,2)}")
print(f"0/1 knapsack example -> {knapsack01([2,3,4,5],[3,4,5,6],5)[0]}")
print(f"Fractional knapsack example -> {frac:.0f}")
print(f"Floyd-Warshall distance 0->3 -> {fw[0][3]}")
print(f"Dijkstra 15-room distances -> {dist}")
print(f"0/1 knapsack DP rows -> {knap_table}")
print(f"Quicksort first partition -> {partitioned}; pivot index = {pivot_index}")
print(f"Branch-and-bound knapsack exhaustive optimum -> {best}")
print(f"TSP exhaustive optimum -> {best_tour}")
print("All independent assertions passed.")
