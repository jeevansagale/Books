<div class="titleblock" markdown="1">
<div class="kicker">PCCOE · S.Y. B.Tech Computer Engineering · Sem IV · Regulation 2023</div>

<div class="doc-title">Design and Analysis of Algorithms</div>
<div class="subtitle">Exam-ready study and reference guide · Course BCE24PC07 · Units I–IV, 7 labs, self-study items</div>

| | |
|---|---|
| **Version** | 1.0 (December 19, 2026) |
| **Audience** | 2nd-year B.Tech; C++ intermediate, basic DSA known |
| **Exam style** | SA 30 marks (7-8 mark long answers) + TW 50 (7 labs) + FA 20 |
| **Tested on** | g++ 13.3.0 (`-std=c++17 -O2`), Python 3.12.3, networkx 3.7, SciPy 1.18.1; PDF by Chromium via Playwright 1.63.0 |
| **Verification** | 153 automated assertions; all 21 C++ programs compiled and executed (outputs shown are real) |
</div>

<div class="note" markdown="1">
**How to read this guide.** Every algorithm follows the same 7 steps: (1) idea + analogy, (2) paradigm and why, (3) pseudocode and code, (4) dry run, (5) time and space with derivation, (6) exam outline, (7) "why not the other paradigm?". Boxes: <span class="tag n">Note</span> <span class="tag t">Tip</span> <span class="tag e">Exam tip</span> <span class="tag m">Common mistake</span>. Printed outputs come from running the code; nothing is typed by hand.
</div>

[TOC]

# 1. Overview and course map

An **algorithm** is a finite, unambiguous sequence of steps that turns an input into the required output. This course asks four things about every algorithm: *is it correct, how fast, how much memory, and which design idea produced it?*

| CO | Outcome | Chapter |
|---|---|---|
| CO1 | Analyze efficiency with mathematical techniques | 4 |
| CO2 | Analyze Divide & Conquer and Greedy algorithms | 5 |
| CO3 | Apply Dynamic Programming and Branch & Bound | 6 |
| CO4 | Apply Backtracking to combinatorial problems | 7 |



<figure class="fig"><pre class="mermaid" style="width:100%;margin:0 auto">flowchart TD
 A["New problem"] --> B{"Subproblems independent<br/>and of the same type?"}
 B -->|yes| C["Divide and Conquer<br/>merge sort, quick sort"]
 B -->|no| D{"Overlapping subproblems<br/>and optimal substructure?"}
 D -->|yes| E{"Is a greedy choice<br/>provably safe?"}
 E -->|yes| F["Greedy<br/>Dijkstra, MST"]
 E -->|no| G["Dynamic Programming<br/>Floyd, knapsack"]
 D -->|no| H{"Optimise a value?"}
 H -->|yes| I["Branch and Bound<br/>TSP, knapsack"]
 H -->|no| J["Backtracking<br/>N-Queen, Hamiltonian"]</pre><figcaption><b>Figure 1.</b> Which paradigm fits? A decision guide used throughout the guide.</figcaption></figure>



# 2. Syllabus coverage map

Every syllabus item maps to a section. **SS** = self-study item.

| Unit | Syllabus item | Section | Lab |
|---|---|---|---|
| I | Asymptotic notations, lower/upper bound | 4.2, 4.3 | |
| I | Best / worst / average case | 4.3 | |
| I | Classification of time complexities, growth of functions | 4.4 | |
| I | Recurrences: formulation | 4.5 | |
| I | Solving with the Master theorem | 4.6 | |
| I | P, NP, NP-Hard, NP-Complete | 4.8 | |
| I | **SS** Substitution method | 4.7 | |
| II | D&C principle, control abstraction, time analysis | 5.1 | |
| II | Binary search | 5.2 | |
| II | Quick sort | 5.3 | |
| II | Integer multiplication | 5.4 | Lab 1 |
| II | **SS** Merge sort | 5.5 | |
| II | Greedy principle; Knapsack (fractional) | 5.6, 5.7 | |
| II | Job scheduling with deadlines | 5.8 | Lab 2 |
| II | Dijkstra (single-source shortest path) | 5.9 | Lab 3 |
| II | **SS** Minimum spanning tree (Prim, Kruskal) | 5.10 | |
| III | Dynamic programming principle | 6.1 | |
| III | Bellman-Ford | 6.2 | |
| III | Floyd-Warshall (all pairs) | 6.3 | Lab 4 |
| III | Binomial coefficients | 6.4 | |
| III | 0/1 knapsack (DP) | 6.5 | |
| III | **SS** Optimal Binary Search Tree | 6.6 | |
| III | Branch & Bound: FIFO, LIFO, LC | 6.7 | |
| III | 0/1 knapsack by B&B (FIFO, LIFO, LC) | 6.8 | Lab 5 |
| III | Travelling salesman problem (B&B) | 6.9 | |
| III | **SS** Sum of subset (B&B) | 6.10 | |
| IV | Backtracking: principle, control abstraction, time analysis | 7.1 | |
| IV | N-Queen | 7.2 | |
| IV | Graph colouring | 7.3 | |
| IV | Knapsack (backtracking) | 7.4 | |
| IV | Hamiltonian cycle | 7.5 | Lab 7 |
| IV | Sum of subset (backtracking) | 7.6 | |
| IV | **SS** Knight's tour | 7.7 | Lab 6 |

# 3. Setup

```bash
g++ -O2 -std=c++17 -o binsearch binsearch.cpp   # one command per program
./binsearch                                     # prints the output shown in this guide
```

| Problem | Likely cause | Fix |
|---|---|---|
| `bits/stdc++.h: No such file` | non-GCC compiler (e.g. Apple clang) | use g++, or include the headers one by one |
| `structured bindings` error | old standard | compile with `-std=c++17` |
| Output differs from the guide | random seed or platform `rand` | programs here use fixed seeds / no randomness |
| Stack overflow in deep recursion | recursion depth ~10⁵ | not an issue for the sizes used here; use an explicit stack otherwise |
| Karatsuba prints wrong digits | digit vector not trimmed | call `trim()` after every add/sub (as in the lab code) |

<div class="pb"></div>

# 4. Unit I: Problem solving and algorithmic analysis

## 4.1 What "analysis" means

We count **basic operations** as a function of input size n, ignoring machine speed. Cost is described by how it **grows** for large n.

| Resource | Symbol | Example |
|---|---|---|
| Time | T(n) | number of comparisons in a sort |
| Space | S(n) | extra array of size n in merge sort |

## 4.2 Asymptotic notations

| Notation | Meaning | Formal definition | Reads as |
|---|---|---|---|
| O(g) | upper bound | f(n) ≤ c·g(n) for all n ≥ n₀ | "at most" |
| Ω(g) | lower bound | f(n) ≥ c·g(n) for all n ≥ n₀ | "at least" |
| Θ(g) | tight bound | c₁·g(n) ≤ f(n) ≤ c₂·g(n) for all n ≥ n₀ | "exactly, up to constants" |
| o(g) | strict upper | f(n) < c·g(n) for every c > 0, n ≥ n₀(c) | "strictly smaller" |
| ω(g) | strict lower | f(n) > c·g(n) for every c > 0, n ≥ n₀(c) | "strictly larger" |

<div class="example" markdown="1">
**Worked example.** Show 3n² + 5n = Θ(n²). For n ≥ 1: 3n² ≤ 3n² + 5n ≤ 3n² + 5n² = 8n². So c₁ = 3, c₂ = 8, n₀ = 1 works. Hence Θ(n²), and also O(n²) and Ω(n²).
</div>

<div class="mistake" markdown="1">
**Common mistake.** Saying "O(n²) means the algorithm takes n² steps". O is only an *upper bound*: a linear algorithm is also O(n²). Use Θ when you mean "exactly this growth".
</div>

## 4.3 Lower and upper bounds, best / worst / average case

- **Upper bound of an algorithm**: a guarantee, e.g. "merge sort never needs more than n log n comparisons".
- **Lower bound of a problem**: no algorithm can beat it, e.g. any comparison sort needs Ω(n log n) comparisons. Reason: a decision tree that distinguishes n! orderings has at least n! leaves, so height ≥ ⌈log₂ n!⌉.
- **Best / worst / average case** describe the *input*, not the algorithm.



| Case | Linear search (n=100) | Formula | Class |
|---|---|---|---|
| Best | 1 | 1 | Θ(1) |
| Worst | 100 | n | Θ(n) |
| Average (key present, uniform) | 50.5 | (n+1)/2 | Θ(n) |




The table below compares the decision-tree lower bound with the measured worst case of merge sort (all n! permutations tried by the C++ program, n ≤ 8):



| n | n! leaves | lower bound ⌈log₂ n!⌉ | merge sort worst (measured) | n⌈lg n⌉ − 2^⌈lg n⌉ + 1 |
|---|---|---|---|---|
| 2 | 2 | 1 | 1 | 1 |
| 3 | 6 | 3 | 3 | 3 |
| 4 | 24 | 5 | 5 | 5 |
| 5 | 120 | 7 | 8 | 8 |
| 6 | 720 | 10 | 11 | 11 |
| 7 | 5040 | 13 | 14 | 14 |
| 8 | 40320 | 16 | 17 | 17 |




<div class="note" markdown="1">
The measured worst case of merge sort equals the closed form n⌈lg n⌉ − 2^⌈lg n⌉ + 1 for every n tested. It matches the information-theoretic bound exactly for n ≤ 4 and is one comparison above it for n = 5 … 8, so no comparison sort can be much better.
</div>

## 4.4 Classification of time complexities and growth of functions

| Class | Name | Typical algorithm |
|---|---|---|
| Θ(1) | constant | array access |
| Θ(log n) | logarithmic | binary search |
| Θ(n) | linear | linear search, one pass |
| Θ(n log n) | linearithmic | merge sort, heap sort |
| Θ(n²) | quadratic | bubble sort, Floyd on n=V |
| Θ(n³) | cubic | Floyd-Warshall |
| Θ(2ⁿ) | exponential | subset enumeration |
| Θ(n!) | factorial | brute-force TSP |

Order of growth: **1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n!**



<figure class="fig"><svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 460.8 244.8" xmlns="http://www.w3.org/2000/svg" version="1.1"> <defs> <style type="text/css">*{stroke-linejoin: round; stroke-linecap: butt}</style> </defs> <g id="figure_1"> <g id="patch_1"> <path d="M 0 244.8 L 460.8 244.8 L 460.8 0 L 0 0 z " style="fill: #ffffff"/> </g> <g id="axes_1"> <g id="patch_2"> <path d="M 46.900859 206.077891 L 441.059062 206.077891 L 441.059062 27.83952 L 46.900859 27.83952 z " style="fill: #ffffff"/> </g> <g id="matplotlib.axis_1"> <g id="xtick_1"> <g id="line2d_1"> <path d="M 78.018612 206.077891 L 78.018612 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_2"> <defs> <path id="m505052a8d7" d="M 0 0 L 0 3.5 " style="stroke: #000000; stroke-width: 0.8"/> </defs> <g> <use xlink:href="#m505052a8d7" x="78.018612" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_1"> <!-- 2.5 --> <g transform="translate(70.862206 219.915781) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-15" d="M 1228 531 L 3431 531 L 3431 0 L 469 0 L 469 531 Q 828 903 1448 1529 Q 2069 2156 2228 2338 Q 2531 2678 2651 2914 Q 2772 3150 2772 3378 Q 2772 3750 2511 3984 Q 2250 4219 1831 4219 Q 1534 4219 1204 4116 Q 875 4013 500 3803 L 500 4441 Q 881 4594 1212 4672 Q 1544 4750 1819 4750 Q 2544 4750 2975 4387 Q 3406 4025 3406 3419 Q 3406 3131 3298 2873 Q 3191 2616 2906 2266 Q 2828 2175 2409 1742 Q 1991 1309 1228 531 z " transform="scale(0.015625)"/> <path id="DejaVuSans-11" d="M 684 794 L 1344 794 L 1344 0 L 684 0 L 684 794 z " transform="scale(0.015625)"/> <path id="DejaVuSans-18" d="M 691 4666 L 3169 4666 L 3169 4134 L 1269 4134 L 1269 2991 Q 1406 3038 1543 3061 Q 1681 3084 1819 3084 Q 2600 3084 3056 2656 Q 3513 2228 3513 1497 Q 3513 744 3044 326 Q 2575 -91 1722 -91 Q 1428 -91 1123 -41 Q 819 9 494 109 L 494 744 Q 775 591 1075 516 Q 1375 441 1709 441 Q 2250 441 2565 725 Q 2881 1009 2881 1497 Q 2881 1984 2565 2268 Q 2250 2553 1709 2553 Q 1456 2553 1204 2497 Q 953 2441 691 2322 L 691 4666 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-15"/> <use xlink:href="#DejaVuSans-11" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-18" transform="translate(95.40625 0)"/> </g> </g> </g> <g id="xtick_2"> <g id="line2d_3"> <path d="M 129.881534 206.077891 L 129.881534 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_4"> <g> <use xlink:href="#m505052a8d7" x="129.881534" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_2"> <!-- 5.0 --> <g transform="translate(122.725127 219.915781) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-13" d="M 2034 4250 Q 1547 4250 1301 3770 Q 1056 3291 1056 2328 Q 1056 1369 1301 889 Q 1547 409 2034 409 Q 2525 409 2770 889 Q 3016 1369 3016 2328 Q 3016 3291 2770 3770 Q 2525 4250 2034 4250 z M 2034 4750 Q 2819 4750 3233 4129 Q 3647 3509 3647 2328 Q 3647 1150 3233 529 Q 2819 -91 2034 -91 Q 1250 -91 836 529 Q 422 1150 422 2328 Q 422 3509 836 4129 Q 1250 4750 2034 4750 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-18"/> <use xlink:href="#DejaVuSans-11" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(95.40625 0)"/> </g> </g> </g> <g id="xtick_3"> <g id="line2d_5"> <path d="M 181.744455 206.077891 L 181.744455 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_6"> <g> <use xlink:href="#m505052a8d7" x="181.744455" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_3"> <!-- 7.5 --> <g transform="translate(174.588049 219.915781) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-1a" d="M 525 4666 L 3525 4666 L 3525 4397 L 1831 0 L 1172 0 L 2766 4134 L 525 4134 L 525 4666 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-1a"/> <use xlink:href="#DejaVuSans-11" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-18" transform="translate(95.40625 0)"/> </g> </g> </g> <g id="xtick_4"> <g id="line2d_7"> <path d="M 233.607377 206.077891 L 233.607377 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_8"> <g> <use xlink:href="#m505052a8d7" x="233.607377" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_4"> <!-- 10.0 --> <g transform="translate(223.587845 219.915781) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-14" d="M 794 531 L 1825 531 L 1825 4091 L 703 3866 L 703 4441 L 1819 4666 L 2450 4666 L 2450 531 L 3481 531 L 3481 0 L 794 0 L 794 531 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-14"/> <use xlink:href="#DejaVuSans-13" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-11" transform="translate(127.25 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(159.03125 0)"/> </g> </g> </g> <g id="xtick_5"> <g id="line2d_9"> <path d="M 285.470298 206.077891 L 285.470298 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_10"> <g> <use xlink:href="#m505052a8d7" x="285.470298" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_5"> <!-- 12.5 --> <g transform="translate(275.450767 219.915781) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-14"/> <use xlink:href="#DejaVuSans-15" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-11" transform="translate(127.25 0)"/> <use xlink:href="#DejaVuSans-18" transform="translate(159.03125 0)"/> </g> </g> </g> <g id="xtick_6"> <g id="line2d_11"> <path d="M 337.33322 206.077891 L 337.33322 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_12"> <g> <use xlink:href="#m505052a8d7" x="337.33322" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_6"> <!-- 15.0 --> <g transform="translate(327.313688 219.915781) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-14"/> <use xlink:href="#DejaVuSans-18" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-11" transform="translate(127.25 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(159.03125 0)"/> </g> </g> </g> <g id="xtick_7"> <g id="line2d_13"> <path d="M 389.196141 206.077891 L 389.196141 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_14"> <g> <use xlink:href="#m505052a8d7" x="389.196141" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_7"> <!-- 17.5 --> <g transform="translate(379.17661 219.915781) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-14"/> <use xlink:href="#DejaVuSans-1a" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-11" transform="translate(127.25 0)"/> <use xlink:href="#DejaVuSans-18" transform="translate(159.03125 0)"/> </g> </g> </g> <g id="xtick_8"> <g id="line2d_15"> <path d="M 441.059062 206.077891 L 441.059062 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_16"> <g> <use xlink:href="#m505052a8d7" x="441.059062" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_8"> <!-- 20.0 --> <g transform="translate(431.039531 219.915781) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-15"/> <use xlink:href="#DejaVuSans-13" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-11" transform="translate(127.25 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(159.03125 0)"/> </g> </g> </g> <g id="text_9"> <!-- input size n --> <g transform="translate(217.967852 232.916484) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-4c" d="M 603 3500 L 1178 3500 L 1178 0 L 603 0 L 603 3500 z M 603 4863 L 1178 4863 L 1178 4134 L 603 4134 L 603 4863 z " transform="scale(0.015625)"/> <path id="DejaVuSans-51" d="M 3513 2113 L 3513 0 L 2938 0 L 2938 2094 Q 2938 2591 2744 2837 Q 2550 3084 2163 3084 Q 1697 3084 1428 2787 Q 1159 2491 1159 1978 L 1159 0 L 581 0 L 581 3500 L 1159 3500 L 1159 2956 Q 1366 3272 1645 3428 Q 1925 3584 2291 3584 Q 2894 3584 3203 3211 Q 3513 2838 3513 2113 z " transform="scale(0.015625)"/> <path id="DejaVuSans-53" d="M 1159 525 L 1159 -1331 L 581 -1331 L 581 3500 L 1159 3500 L 1159 2969 Q 1341 3281 1617 3432 Q 1894 3584 2278 3584 Q 2916 3584 3314 3078 Q 3713 2572 3713 1747 Q 3713 922 3314 415 Q 2916 -91 2278 -91 Q 1894 -91 1617 61 Q 1341 213 1159 525 z M 3116 1747 Q 3116 2381 2855 2742 Q 2594 3103 2138 3103 Q 1681 3103 1420 2742 Q 1159 2381 1159 1747 Q 1159 1113 1420 752 Q 1681 391 2138 391 Q 2594 391 2855 752 Q 3116 1113 3116 1747 z " transform="scale(0.015625)"/> <path id="DejaVuSans-58" d="M 544 1381 L 544 3500 L 1119 3500 L 1119 1403 Q 1119 906 1312 657 Q 1506 409 1894 409 Q 2359 409 2629 706 Q 2900 1003 2900 1516 L 2900 3500 L 3475 3500 L 3475 0 L 2900 0 L 2900 538 Q 2691 219 2414 64 Q 2138 -91 1772 -91 Q 1169 -91 856 284 Q 544 659 544 1381 z M 1991 3584 L 1991 3584 z " transform="scale(0.015625)"/> <path id="DejaVuSans-57" d="M 1172 4494 L 1172 3500 L 2356 3500 L 2356 3053 L 1172 3053 L 1172 1153 Q 1172 725 1289 603 Q 1406 481 1766 481 L 2356 481 L 2356 0 L 1766 0 Q 1100 0 847 248 Q 594 497 594 1153 L 594 3053 L 172 3053 L 172 3500 L 594 3500 L 594 4494 L 1172 4494 z " transform="scale(0.015625)"/> <path id="DejaVuSans-3" transform="scale(0.015625)"/> <path id="DejaVuSans-56" d="M 2834 3397 L 2834 2853 Q 2591 2978 2328 3040 Q 2066 3103 1784 3103 Q 1356 3103 1142 2972 Q 928 2841 928 2578 Q 928 2378 1081 2264 Q 1234 2150 1697 2047 L 1894 2003 Q 2506 1872 2764 1633 Q 3022 1394 3022 966 Q 3022 478 2636 193 Q 2250 -91 1575 -91 Q 1294 -91 989 -36 Q 684 19 347 128 L 347 722 Q 666 556 975 473 Q 1284 391 1588 391 Q 1994 391 2212 530 Q 2431 669 2431 922 Q 2431 1156 2273 1281 Q 2116 1406 1581 1522 L 1381 1569 Q 847 1681 609 1914 Q 372 2147 372 2553 Q 372 3047 722 3315 Q 1072 3584 1716 3584 Q 2034 3584 2315 3537 Q 2597 3491 2834 3397 z " transform="scale(0.015625)"/> <path id="DejaVuSans-5d" d="M 353 3500 L 3084 3500 L 3084 2975 L 922 459 L 3084 459 L 3084 0 L 275 0 L 275 525 L 2438 3041 L 353 3041 L 353 3500 z " transform="scale(0.015625)"/> <path id="DejaVuSans-48" d="M 3597 1894 L 3597 1613 L 953 1613 Q 991 1019 1311 708 Q 1631 397 2203 397 Q 2534 397 2845 478 Q 3156 559 3463 722 L 3463 178 Q 3153 47 2828 -22 Q 2503 -91 2169 -91 Q 1331 -91 842 396 Q 353 884 353 1716 Q 353 2575 817 3079 Q 1281 3584 2069 3584 Q 2775 3584 3186 3129 Q 3597 2675 3597 1894 z M 3022 2063 Q 3016 2534 2758 2815 Q 2500 3097 2075 3097 Q 1594 3097 1305 2825 Q 1016 2553 972 2059 L 3022 2063 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-4c"/> <use xlink:href="#DejaVuSans-51" transform="translate(27.78125 0)"/> <use xlink:href="#DejaVuSans-53" transform="translate(91.15625 0)"/> <use xlink:href="#DejaVuSans-58" transform="translate(154.640625 0)"/> <use xlink:href="#DejaVuSans-57" transform="translate(218.015625 0)"/> <use xlink:href="#DejaVuSans-3" transform="translate(257.21875 0)"/> <use xlink:href="#DejaVuSans-56" transform="translate(289 0)"/> <use xlink:href="#DejaVuSans-4c" transform="translate(341.09375 0)"/> <use xlink:href="#DejaVuSans-5d" transform="translate(368.875 0)"/> <use xlink:href="#DejaVuSans-48" transform="translate(421.359375 0)"/> <use xlink:href="#DejaVuSans-3" transform="translate(482.890625 0)"/> <use xlink:href="#DejaVuSans-51" transform="translate(514.671875 0)"/> </g> </g> </g> <g id="matplotlib.axis_2"> <g id="ytick_1"> <g id="line2d_17"> <path d="M 46.900859 206.077891 L 441.059062 206.077891 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_18"> <defs> <path id="m68a03c10af" d="M 0 0 L -3.5 0 " style="stroke: #000000; stroke-width: 0.8"/> </defs> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="206.077891" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_10"> <!-- 0 --> <g transform="translate(34.174609 209.496836) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-13"/> </g> </g> </g> <g id="ytick_2"> <g id="line2d_19"> <path d="M 46.900859 183.798094 L 441.059062 183.798094 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_20"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="183.798094" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_11"> <!-- 50 --> <g transform="translate(28.448359 187.21704) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-18"/> <use xlink:href="#DejaVuSans-13" transform="translate(63.625 0)"/> </g> </g> </g> <g id="ytick_3"> <g id="line2d_21"> <path d="M 46.900859 161.518298 L 441.059062 161.518298 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_22"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="161.518298" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_12"> <!-- 100 --> <g transform="translate(22.722109 164.937243) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-14"/> <use xlink:href="#DejaVuSans-13" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(127.25 0)"/> </g> </g> </g> <g id="ytick_4"> <g id="line2d_23"> <path d="M 46.900859 139.238502 L 441.059062 139.238502 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_24"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="139.238502" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_13"> <!-- 150 --> <g transform="translate(22.722109 142.657447) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-14"/> <use xlink:href="#DejaVuSans-18" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(127.25 0)"/> </g> </g> </g> <g id="ytick_5"> <g id="line2d_25"> <path d="M 46.900859 116.958705 L 441.059062 116.958705 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_26"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="116.958705" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_14"> <!-- 200 --> <g transform="translate(22.722109 120.377651) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-15"/> <use xlink:href="#DejaVuSans-13" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(127.25 0)"/> </g> </g> </g> <g id="ytick_6"> <g id="line2d_27"> <path d="M 46.900859 94.678909 L 441.059062 94.678909 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_28"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="94.678909" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_15"> <!-- 250 --> <g transform="translate(22.722109 98.097854) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-15"/> <use xlink:href="#DejaVuSans-18" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(127.25 0)"/> </g> </g> </g> <g id="ytick_7"> <g id="line2d_29"> <path d="M 46.900859 72.399113 L 441.059062 72.399113 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_30"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="72.399113" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_16"> <!-- 300 --> <g transform="translate(22.722109 75.818058) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-16" d="M 2597 2516 Q 3050 2419 3304 2112 Q 3559 1806 3559 1356 Q 3559 666 3084 287 Q 2609 -91 1734 -91 Q 1441 -91 1130 -33 Q 819 25 488 141 L 488 750 Q 750 597 1062 519 Q 1375 441 1716 441 Q 2309 441 2620 675 Q 2931 909 2931 1356 Q 2931 1769 2642 2001 Q 2353 2234 1838 2234 L 1294 2234 L 1294 2753 L 1863 2753 Q 2328 2753 2575 2939 Q 2822 3125 2822 3475 Q 2822 3834 2567 4026 Q 2313 4219 1838 4219 Q 1578 4219 1281 4162 Q 984 4106 628 3988 L 628 4550 Q 988 4650 1302 4700 Q 1616 4750 1894 4750 Q 2613 4750 3031 4423 Q 3450 4097 3450 3541 Q 3450 3153 3228 2886 Q 3006 2619 2597 2516 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-16"/> <use xlink:href="#DejaVuSans-13" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(127.25 0)"/> </g> </g> </g> <g id="ytick_8"> <g id="line2d_31"> <path d="M 46.900859 50.119316 L 441.059062 50.119316 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_32"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="50.119316" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_17"> <!-- 350 --> <g transform="translate(22.722109 53.538262) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-16"/> <use xlink:href="#DejaVuSans-18" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(127.25 0)"/> </g> </g> </g> <g id="ytick_9"> <g id="line2d_33"> <path d="M 46.900859 27.83952 L 441.059062 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b0b0b0; stroke-opacity: 0.3; stroke-width: 0.8; stroke-linecap: square"/> </g> <g id="line2d_34"> <g> <use xlink:href="#m68a03c10af" x="46.900859" y="27.83952" style="stroke: #000000; stroke-width: 0.8"/> </g> </g> <g id="text_18"> <!-- 400 --> <g transform="translate(22.722109 31.258465) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-17" d="M 2419 4116 L 825 1625 L 2419 1625 L 2419 4116 z M 2253 4666 L 3047 4666 L 3047 1625 L 3713 1625 L 3713 1100 L 3047 1100 L 3047 0 L 2419 0 L 2419 1100 L 313 1100 L 313 1709 L 2253 4666 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-17"/> <use xlink:href="#DejaVuSans-13" transform="translate(63.625 0)"/> <use xlink:href="#DejaVuSans-13" transform="translate(127.25 0)"/> </g> </g> </g> <g id="text_19"> <!-- operations --> <g transform="translate(16.56 140.909252) rotate(-90) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-52" d="M 1959 3097 Q 1497 3097 1228 2736 Q 959 2375 959 1747 Q 959 1119 1226 758 Q 1494 397 1959 397 Q 2419 397 2687 759 Q 2956 1122 2956 1747 Q 2956 2369 2687 2733 Q 2419 3097 1959 3097 z M 1959 3584 Q 2709 3584 3137 3096 Q 3566 2609 3566 1747 Q 3566 888 3137 398 Q 2709 -91 1959 -91 Q 1206 -91 779 398 Q 353 888 353 1747 Q 353 2609 779 3096 Q 1206 3584 1959 3584 z " transform="scale(0.015625)"/> <path id="DejaVuSans-55" d="M 2631 2963 Q 2534 3019 2420 3045 Q 2306 3072 2169 3072 Q 1681 3072 1420 2755 Q 1159 2438 1159 1844 L 1159 0 L 581 0 L 581 3500 L 1159 3500 L 1159 2956 Q 1341 3275 1631 3429 Q 1922 3584 2338 3584 Q 2397 3584 2469 3576 Q 2541 3569 2628 3553 L 2631 2963 z " transform="scale(0.015625)"/> <path id="DejaVuSans-44" d="M 2194 1759 Q 1497 1759 1228 1600 Q 959 1441 959 1056 Q 959 750 1161 570 Q 1363 391 1709 391 Q 2188 391 2477 730 Q 2766 1069 2766 1631 L 2766 1759 L 2194 1759 z M 3341 1997 L 3341 0 L 2766 0 L 2766 531 Q 2569 213 2275 61 Q 1981 -91 1556 -91 Q 1019 -91 701 211 Q 384 513 384 1019 Q 384 1609 779 1909 Q 1175 2209 1959 2209 L 2766 2209 L 2766 2266 Q 2766 2663 2505 2880 Q 2244 3097 1772 3097 Q 1472 3097 1187 3025 Q 903 2953 641 2809 L 641 3341 Q 956 3463 1253 3523 Q 1550 3584 1831 3584 Q 2591 3584 2966 3190 Q 3341 2797 3341 1997 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-52"/> <use xlink:href="#DejaVuSans-53" transform="translate(61.1875 0)"/> <use xlink:href="#DejaVuSans-48" transform="translate(124.671875 0)"/> <use xlink:href="#DejaVuSans-55" transform="translate(186.203125 0)"/> <use xlink:href="#DejaVuSans-44" transform="translate(227.3125 0)"/> <use xlink:href="#DejaVuSans-57" transform="translate(288.59375 0)"/> <use xlink:href="#DejaVuSans-4c" transform="translate(327.796875 0)"/> <use xlink:href="#DejaVuSans-52" transform="translate(355.578125 0)"/> <use xlink:href="#DejaVuSans-51" transform="translate(416.765625 0)"/> <use xlink:href="#DejaVuSans-56" transform="translate(480.140625 0)"/> </g> </g> </g> <g id="line2d_35"> <path d="M 46.900859 206.077891 L 52.087152 205.934441 L 57.273444 205.817234 L 62.459736 205.718137 L 67.646028 205.632295 L 72.83232 205.556577 L 78.018612 205.488845 L 83.204904 205.427574 L 88.391197 205.371638 L 93.577489 205.320182 L 98.763781 205.272541 L 103.950073 205.228188 L 109.136365 205.186699 L 114.322657 205.147726 L 119.508949 205.110981 L 124.695242 205.076223 L 129.881534 205.043249 L 135.067826 205.011884 L 140.254118 204.981978 L 145.44041 204.953402 L 150.626702 204.926042 L 155.812994 204.899799 L 160.999287 204.874586 L 166.185579 204.850324 L 171.371871 204.826945 L 176.558163 204.804386 L 181.744455 204.782592 L 186.930747 204.761513 L 192.117039 204.741103 L 197.303332 204.721321 L 202.489624 204.70213 L 207.675916 204.683495 L 212.862208 204.665385 L 218.0485 204.647771 L 223.234792 204.630627 L 228.421084 204.613929 L 233.607377 204.597653 L 238.793669 204.581779 L 243.979961 204.566288 L 249.166253 204.551161 L 254.352545 204.536382 L 259.538837 204.521935 L 264.72513 204.507806 L 269.911422 204.49398 L 275.097714 204.480446 L 280.284006 204.467191 L 285.470298 204.454203 L 290.65659 204.441473 L 295.842882 204.42899 L 301.029175 204.416744 L 306.215467 204.404728 L 311.401759 204.392932 L 316.588051 204.381349 L 321.774343 204.36997 L 326.960635 204.35879 L 332.146927 204.347801 L 337.33322 204.336996 L 342.519512 204.32637 L 347.705804 204.315917 L 352.892096 204.305631 L 358.078388 204.295507 L 363.26468 204.28554 L 368.450972 204.275725 L 373.637265 204.266058 L 378.823557 204.256534 L 384.009849 204.247149 L 389.196141 204.237899 L 394.382433 204.22878 L 399.568725 204.219789 L 404.755017 204.210922 L 409.94131 204.202175 L 415.127602 204.193546 L 420.313894 204.185031 L 425.500186 204.176628 L 430.686478 204.168333 L 435.87277 204.160143 L 441.059062 204.152057 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #0e8a8a; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="line2d_36"> <path d="M 46.900859 205.632295 L 52.087152 205.520896 L 57.273444 205.409497 L 62.459736 205.298098 L 67.646028 205.186699 L 72.83232 205.0753 L 78.018612 204.963901 L 83.204904 204.852502 L 88.391197 204.741103 L 93.577489 204.629704 L 98.763781 204.518305 L 103.950073 204.406906 L 109.136365 204.295507 L 114.322657 204.184108 L 119.508949 204.072709 L 124.695242 203.96131 L 129.881534 203.849911 L 135.067826 203.738512 L 140.254118 203.627113 L 145.44041 203.515714 L 150.626702 203.404315 L 155.812994 203.292916 L 160.999287 203.181517 L 166.185579 203.070118 L 171.371871 202.958719 L 176.558163 202.84732 L 181.744455 202.735921 L 186.930747 202.624522 L 192.117039 202.513123 L 197.303332 202.401724 L 202.489624 202.290325 L 207.675916 202.178926 L 212.862208 202.067527 L 218.0485 201.956128 L 223.234792 201.844729 L 228.421084 201.73333 L 233.607377 201.621931 L 238.793669 201.510532 L 243.979961 201.399133 L 249.166253 201.287734 L 254.352545 201.176335 L 259.538837 201.064936 L 264.72513 200.953537 L 269.911422 200.842138 L 275.097714 200.73074 L 280.284006 200.619341 L 285.470298 200.507942 L 290.65659 200.396543 L 295.842882 200.285144 L 301.029175 200.173745 L 306.215467 200.062346 L 311.401759 199.950947 L 316.588051 199.839548 L 321.774343 199.728149 L 326.960635 199.61675 L 332.146927 199.505351 L 337.33322 199.393952 L 342.519512 199.282553 L 347.705804 199.171154 L 352.892096 199.059755 L 358.078388 198.948356 L 363.26468 198.836957 L 368.450972 198.725558 L 373.637265 198.614159 L 378.823557 198.50276 L 384.009849 198.391361 L 389.196141 198.279962 L 394.382433 198.168563 L 399.568725 198.057164 L 404.755017 197.945765 L 409.94131 197.834366 L 415.127602 197.722967 L 420.313894 197.611568 L 425.500186 197.500169 L 430.686478 197.38877 L 435.87277 197.277371 L 441.059062 197.165972 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #4a7bb5; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="line2d_37"> <path d="M 46.900859 206.077891 L 52.087152 205.898578 L 57.273444 205.686905 L 62.459736 205.448321 L 67.646028 205.186699 L 72.83232 204.904935 L 78.018612 204.605276 L 83.204904 204.289519 L 88.391197 203.959132 L 93.577489 203.615336 L 98.763781 203.259166 L 103.950073 202.891506 L 109.136365 202.513123 L 114.322657 202.12469 L 119.508949 201.726797 L 124.695242 201.319971 L 129.881534 200.904682 L 135.067826 200.481354 L 140.254118 200.050371 L 145.44041 199.612079 L 150.626702 199.166798 L 155.812994 198.714818 L 160.999287 198.256409 L 166.185579 197.791816 L 171.371871 197.321269 L 176.558163 196.844982 L 181.744455 196.363151 L 186.930747 195.875962 L 192.117039 195.383588 L 197.303332 194.886191 L 202.489624 194.383923 L 207.675916 193.876928 L 212.862208 193.36534 L 218.0485 192.849287 L 223.234792 192.32889 L 228.421084 191.804263 L 233.607377 191.275514 L 238.793669 190.742748 L 243.979961 190.206061 L 249.166253 189.665547 L 254.352545 189.121296 L 259.538837 188.573391 L 264.72513 188.021915 L 269.911422 187.466944 L 275.097714 186.908554 L 280.284006 186.346816 L 285.470298 185.781797 L 290.65659 185.213564 L 295.842882 184.642179 L 301.029175 184.067704 L 306.215467 183.490196 L 311.401759 182.909711 L 316.588051 182.326305 L 321.774343 181.740028 L 326.960635 181.150932 L 332.146927 180.559064 L 337.33322 179.964473 L 342.519512 179.367202 L 347.705804 178.767297 L 352.892096 178.1648 L 358.078388 177.559751 L 363.26468 176.952192 L 368.450972 176.342159 L 373.637265 175.729692 L 378.823557 175.114825 L 384.009849 174.497595 L 389.196141 173.878036 L 394.382433 173.256181 L 399.568725 172.632062 L 404.755017 172.005711 L 409.94131 171.377158 L 415.127602 170.746433 L 420.313894 170.113566 L 425.500186 169.478584 L 430.686478 168.841514 L 435.87277 168.202384 L 441.059062 167.56122 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #c77d02; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="line2d_38"> <path d="M 46.900859 205.632295 L 52.087152 205.381647 L 57.273444 205.0753 L 62.459736 204.713253 L 67.646028 204.295507 L 72.83232 203.822061 L 78.018612 203.292916 L 83.204904 202.708071 L 88.391197 202.067527 L 93.577489 201.371284 L 98.763781 200.619341 L 103.950073 199.811698 L 109.136365 198.948356 L 114.322657 198.029314 L 119.508949 197.054573 L 124.695242 196.024133 L 129.881534 194.937992 L 135.067826 193.796153 L 140.254118 192.598614 L 145.44041 191.345375 L 150.626702 190.036437 L 155.812994 188.6718 L 160.999287 187.251463 L 166.185579 185.775426 L 171.371871 184.24369 L 176.558163 182.656255 L 181.744455 181.01312 L 186.930747 179.314285 L 192.117039 177.559751 L 197.303332 175.749518 L 202.489624 173.883585 L 207.675916 171.961952 L 212.862208 169.984621 L 218.0485 167.951589 L 223.234792 165.862858 L 228.421084 163.718428 L 233.607377 161.518298 L 238.793669 159.262469 L 243.979961 156.95094 L 249.166253 154.583711 L 254.352545 152.160784 L 259.538837 149.682156 L 264.72513 147.147829 L 269.911422 144.557803 L 275.097714 141.912077 L 280.284006 139.210652 L 285.470298 136.453527 L 290.65659 133.640703 L 295.842882 130.772179 L 301.029175 127.847956 L 306.215467 124.868033 L 311.401759 121.832411 L 316.588051 118.741089 L 321.774343 115.594068 L 326.960635 112.391347 L 332.146927 109.132927 L 337.33322 105.818807 L 342.519512 102.448988 L 347.705804 99.023469 L 352.892096 95.542251 L 358.078388 92.005333 L 363.26468 88.412716 L 368.450972 84.7644 L 373.637265 81.060383 L 378.823557 77.300668 L 384.009849 73.485253 L 389.196141 69.614138 L 394.382433 65.687324 L 399.568725 61.70481 L 404.755017 57.666597 L 409.94131 53.572685 L 415.127602 49.423073 L 420.313894 45.217761 L 425.500186 40.95675 L 430.686478 36.64004 L 435.87277 32.26763 L 441.059062 27.83952 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #12355b; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="line2d_39"> <path d="M 46.900859 205.186699 L 52.087152 205.018079 L 57.273444 204.817555 L 62.459736 204.579091 L 67.646028 204.295507 L 72.83232 203.958267 L 78.018612 203.557219 L 83.204904 203.08029 L 88.391197 202.513123 L 93.577489 201.838644 L 98.763781 201.036548 L 103.950073 200.08269 L 109.136365 198.948356 L 114.322657 197.599397 L 119.508949 195.995206 L 124.695242 194.08749 L 129.881534 191.818821 L 135.067826 189.120904 L 140.254118 185.912521 L 145.44041 182.09709 L 150.626702 177.559751 L 155.812994 172.163916 L 160.999287 165.747151 L 166.185579 158.116288 L 171.371871 149.041612 L 176.558163 138.249942 L 181.744455 125.416412 L 186.930747 110.154686 L 192.117039 92.005333 L 197.303332 70.421994 L 202.489624 44.754933 L 207.675916 14.231482 L 209.852162 -1 " clip-path="url(#p3bdd7c317a)" style="fill: none; stroke: #b8322a; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="patch_3"> <path d="M 46.900859 206.077891 L 46.900859 27.83952 " style="fill: none; stroke: #000000; stroke-width: 0.8; stroke-linejoin: miter; stroke-linecap: square"/> </g> <g id="patch_4"> <path d="M 46.900859 206.077891 L 441.059062 206.077891 " style="fill: none; stroke: #000000; stroke-width: 0.8; stroke-linejoin: miter; stroke-linecap: square"/> </g> <g id="legend_1"> <g id="line2d_40"> <path d="M 106.249023 18.239509 L 115.249023 18.239509 L 124.249023 18.239509 " style="fill: none; stroke: #0e8a8a; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="text_20"> <!-- log n --> <g transform="translate(131.449023 21.389509) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-4f" d="M 603 4863 L 1178 4863 L 1178 0 L 603 0 L 603 4863 z " transform="scale(0.015625)"/> <path id="DejaVuSans-4a" d="M 2906 1791 Q 2906 2416 2648 2759 Q 2391 3103 1925 3103 Q 1463 3103 1205 2759 Q 947 2416 947 1791 Q 947 1169 1205 825 Q 1463 481 1925 481 Q 2391 481 2648 825 Q 2906 1169 2906 1791 z M 3481 434 Q 3481 -459 3084 -895 Q 2688 -1331 1869 -1331 Q 1566 -1331 1297 -1286 Q 1028 -1241 775 -1147 L 775 -588 Q 1028 -725 1275 -790 Q 1522 -856 1778 -856 Q 2344 -856 2625 -561 Q 2906 -266 2906 331 L 2906 616 Q 2728 306 2450 153 Q 2172 0 1784 0 Q 1141 0 747 490 Q 353 981 353 1791 Q 353 2603 747 3093 Q 1141 3584 1784 3584 Q 2172 3584 2450 3431 Q 2728 3278 2906 2969 L 2906 3500 L 3481 3500 L 3481 434 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-4f"/> <use xlink:href="#DejaVuSans-52" transform="translate(27.78125 0)"/> <use xlink:href="#DejaVuSans-4a" transform="translate(88.96875 0)"/> <use xlink:href="#DejaVuSans-3" transform="translate(152.453125 0)"/> <use xlink:href="#DejaVuSans-51" transform="translate(184.234375 0)"/> </g> </g> <g id="line2d_41"> <path d="M 171.733867 18.239509 L 180.733867 18.239509 L 189.733867 18.239509 " style="fill: none; stroke: #4a7bb5; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="text_21"> <!-- n --> <g transform="translate(196.933867 21.389509) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-51"/> </g> </g> <g id="line2d_42"> <path d="M 220.637617 18.239509 L 229.637617 18.239509 L 238.637617 18.239509 " style="fill: none; stroke: #c77d02; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="text_22"> <!-- n log n --> <g transform="translate(245.837617 21.389509) scale(0.09 -0.09)"> <use xlink:href="#DejaVuSans-51"/> <use xlink:href="#DejaVuSans-3" transform="translate(63.375 0)"/> <use xlink:href="#DejaVuSans-4f" transform="translate(95.15625 0)"/> <use xlink:href="#DejaVuSans-52" transform="translate(122.9375 0)"/> <use xlink:href="#DejaVuSans-4a" transform="translate(184.125 0)"/> <use xlink:href="#DejaVuSans-3" transform="translate(247.609375 0)"/> <use xlink:href="#DejaVuSans-51" transform="translate(279.390625 0)"/> </g> </g> <g id="line2d_43"> <path d="M 294.686523 18.239509 L 303.686523 18.239509 L 312.686523 18.239509 " style="fill: none; stroke: #12355b; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="text_23"> <!-- n² --> <g transform="translate(319.886523 21.389509) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-74" d="M 838 2444 L 2163 2444 L 2163 2088 L 294 2088 L 294 2431 Q 400 2528 597 2703 Q 1672 3656 1672 3950 Q 1672 4156 1509 4282 Q 1347 4409 1081 4409 Q 919 4409 728 4354 Q 538 4300 313 4191 L 313 4575 Q 553 4663 761 4706 Q 969 4750 1147 4750 Q 1600 4750 1872 4544 Q 2144 4338 2144 4000 Q 2144 3566 1109 2678 Q 934 2528 838 2444 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-51"/> <use xlink:href="#DejaVuSans-74" transform="translate(63.375 0)"/> </g> </g> <g id="line2d_44"> <path d="M 347.198711 18.239509 L 356.198711 18.239509 L 365.198711 18.239509 " style="fill: none; stroke: #b8322a; stroke-width: 1.5; stroke-linecap: square"/> </g> <g id="text_24"> <!-- 2ⁿ --> <g transform="translate(372.398711 21.389509) scale(0.09 -0.09)"> <defs> <path id="DejaVuSans-b5a" d="M 2213 3272 L 2213 2088 L 1850 2088 L 1850 3259 Q 1850 3538 1728 3677 Q 1606 3816 1363 3816 Q 1069 3816 900 3648 Q 731 3481 731 3194 L 731 2088 L 366 2088 L 366 4047 L 731 4047 L 731 3744 Q 859 3919 1036 4006 Q 1213 4094 1444 4094 Q 1822 4094 2017 3884 Q 2213 3675 2213 3272 z " transform="scale(0.015625)"/> </defs> <use xlink:href="#DejaVuSans-15"/> <use xlink:href="#DejaVuSans-b5a" transform="translate(63.625 0)"/> </g> </g> </g> </g> </g> <defs> <clipPath id="p3bdd7c317a"> <rect x="46.900859" y="27.83952" width="394.158203" height="178.238371"/> </clipPath> </defs> </svg><figcaption><b>Figure 2.</b> Growth of common functions for n ≤ 20. The exponential 2ⁿ leaves the chart at n ≈ 9.</figcaption></figure>





| n | log₂n | n | n log₂n | n² | n³ | 2ⁿ | n! |
|---|---|---|---|---|---|---|---|
| 10 | 3.32 | 10 | 33 | 100 | 1,000 | 1,024 | 3,628,800 |
| 20 | 4.32 | 20 | 86 | 400 | 8,000 | 1.05e+06 | 2.43e+18 |
| 50 | 5.64 | 50 | 282 | 2,500 | 125,000 | 1.13e+15 | 3.04e+64 |
| 100 | 6.64 | 100 | 664 | 10,000 | 1,000,000 | 1.27e+30 | 9.33e+157 |




How fast is "fast"? Assume 10⁹ simple operations per second:



| f(n) | n = 10³ | n = 10⁵ | n = 10⁶ |
|---|---|---|---|
| log n | 9.97e-06 ms | 1.66e-05 ms | 1.99e-05 ms |
| n | 0.001 ms | 0.1 ms | 1 ms |
| n log n | 0.00997 ms | 1.66 ms | 19.9 ms |
| n² | 1 ms | 10 s | 1e+03 s |
| n³ | 1 s | 278 h | 31.7 yr |
| 2ⁿ (n=60) | — | — | 36.6 years |




<div class="exam" markdown="1">
**Exam tip.** To compare two functions, take the limit f(n)/g(n): 0 ⇒ f = o(g); finite non-zero constant ⇒ f = Θ(g); ∞ ⇒ f = ω(g). Useful rules: log^a n = o(n^b) for any b > 0, and n^k = o(cⁿ) for any c > 1.
</div>

## 4.5 Recurrences: formulation

A recursive algorithm's running time satisfies a **recurrence**. Recipe: *(1) cost of dividing, (2) number and size of subproblems, (3) cost of combining.*

| Algorithm | Recurrence | Reason |
|---|---|---|
| Binary search | T(n) = T(n/2) + 1 | one half kept, one comparison |
| Merge sort | T(n) = 2T(n/2) + n | two halves, linear merge |
| Quick sort, best | T(n) = 2T(n/2) + n | balanced partition |
| Quick sort, worst | T(n) = T(n−1) + n | partition removes only the pivot |
| Karatsuba | T(n) = 3T(n/2) + n | three half-size products |
| Schoolbook multiplication | T(n) = 4T(n/2) + n | four half-size products |
| Strassen (for reference) | T(n) = 7T(n/2) + n² | seven half-size matrix products |

## 4.6 Master theorem

For T(n) = a·T(n/b) + f(n) with constants a ≥ 1, b > 1 and f positive, compare f(n) with **n^(log_b a)**:

| Case | Condition | Result |
|---|---|---|
| 1 | f(n) = O(n^(log_b a − ε)) for some ε > 0 | T(n) = Θ(n^(log_b a)) |
| 2 | f(n) = Θ(n^(log_b a) · log^k n), k ≥ 0 | T(n) = Θ(n^(log_b a) · log^(k+1) n) |
| 3 | f(n) = Ω(n^(log_b a + ε)) and a·f(n/b) ≤ c·f(n) for some c < 1 | T(n) = Θ(f(n)) |

<div class="note" markdown="1">
Most textbooks state Case 2 with k = 0 only (f = Θ(n^(log_b a)) gives Θ(n^(log_b a) log n)). The k ≥ 0 form is the generalisation used in CLRS 4th ed.; it covers recurrences such as 2T(n/2) + n log n, which the k = 0 form cannot solve. Use whichever your syllabus textbook states, but know both.
</div>



<figure class="fig"><pre class="mermaid" style="width:100%;margin:0 auto">flowchart TD
 R["Level 0: one problem, work f(n)"] --> L1["Level 1: a problems of size n/b, work a·f(n/b)"]
 L1 --> L2["Level 2: a² problems of size n/b², work a²·f(n/b²)"]
 L2 --> D["... down to depth log_b n"]
 D --> LV["Leaves: a^(log_b n) = n^(log_b a) problems"]
 LV --> C1["Case 1: leaves dominate, T = Θ(n^(log_b a))"]
 LV --> C2["Case 2: every level similar, T = Θ(n^(log_b a) · log n)"]
 LV --> C3["Case 3: root dominates, T = Θ(f(n))"]</pre><figcaption><b>Figure 3.</b> Recursion-tree view of the Master theorem: work per level decides which case applies.</figcaption></figure>



**Fifteen practice recurrences.** Each solution was computed by code *and* confirmed numerically by evaluating the recurrence for large n and checking that T(n) divided by the predicted Θ-bound stays bounded.



| # | Recurrence | n^(log_b a) | Case | Solution |
|---|---|---|---|---|
| 1 | T(n) = 2T(n/2) + n | 1.000 | 2 | Θ(n log n) |
| 2 | T(n) = 4T(n/2) + n | 2.000 | 1 | Θ(n²) |
| 3 | T(n) = 4T(n/2) + n² | 2.000 | 2 | Θ(n² log n) |
| 4 | T(n) = 4T(n/2) + n³ | 2.000 | 3 | Θ(n³) |
| 5 | T(n) = T(n/2) + 1 | 0.000 | 2 | Θ(log n) |
| 6 | T(n) = T(n/2) + n | 0.000 | 3 | Θ(n) |
| 7 | T(n) = 3T(n/2) + n | 1.585 | 1 | Θ(n^1.585) |
| 8 | T(n) = 8T(n/2) + n² | 3.000 | 1 | Θ(n³) |
| 9 | T(n) = 9T(n/3) + n | 2.000 | 1 | Θ(n²) |
| 10 | T(n) = 2T(n/4) + √n | 0.500 | 2 | Θ(√n log n) |
| 11 | T(n) = 3T(n/4) + n log n | 0.792 | 3 | Θ(n log n) |
| 12 | T(n) = 2T(n/2) + n log n | 1.000 | 2 | Θ(n log² n) |
| 13 | T(n) = 7T(n/2) + n² | 2.807 | 1 | Θ(n^2.807) |
| 14 | T(n) = 16T(n/4) + n | 2.000 | 1 | Θ(n²) |
| 15 | T(n) = 27T(n/3) + n³ | 3.000 | 2 | Θ(n³ log n) |




<div class="example" markdown="1">
**Worked example (Case 2).** T(n) = 2T(n/2) + n. Here a = 2, b = 2, so n^(log₂2) = n. f(n) = n = Θ(n¹ log⁰ n) ⇒ Case 2 with k = 0 ⇒ T(n) = Θ(n log n).

**Worked example (Case 3).** T(n) = 4T(n/2) + n³. n^(log₂4) = n². f = n³ = Ω(n^(2+1)). Regularity: 4·(n/2)³ = n³/2 ≤ ½·n³ ✓. So T(n) = Θ(n³).
</div>

<div class="mistake" markdown="1">
**When the Master theorem does NOT apply:** T(n) = T(n−1) + n (subproblem is not n/b); T(n) = 2ⁿT(n/2) (a is not a constant); T(n) = 0.5T(n/2) + n (a < 1); f(n) between cases, such as T(n) = 2T(n/2) + n/log n. Use iteration, a recursion tree or substitution instead.
</div>

## 4.7 Substitution method (self-study)

**Steps:** (1) guess the form, (2) assume it for smaller n (induction hypothesis), (3) prove it for n, (4) choose the constants.

<div class="example" markdown="1">
**Prove T(n) = 2T(n/2) + n has T(n) = O(n log n).** Guess T(n) ≤ c·n·log₂n. Assume it for n/2. Then
T(n) ≤ 2·c·(n/2)·log₂(n/2) + n = c·n·(log₂n − 1) + n = c·n·log₂n − c·n + n ≤ c·n·log₂n whenever c ≥ 1.
Base case n = 2: T(2) = 2T(1)+2 = 4 ≤ c·2·1 needs c ≥ 2, so take **c = 2**. ∎
</div>

Verified by code: for T(1) = 1 the exact solution on powers of two is T(n) = n log₂n + n, and T(n) ≤ 2n log₂n holds for n = 2 … 2²⁰. The iteration method for T(n) = T(n−1) + n gives n(n+1)/2 (checked for n = 1, 10, 100, 1000), and T(n) = T(n/2) + 1 gives log₂n + 1.

<div class="tip" markdown="1">
**Tip.** If the induction fails by a lower-order term (you get cn log n + 1), strengthen the hypothesis by subtracting a lower-order term, e.g. T(n) ≤ cn log n − d.
</div>

## 4.8 P, NP, NP-Hard, NP-Complete

| Class | Informal meaning |
|---|---|
| **P** | decision problems solvable in polynomial time |
| **NP** | decision problems whose "yes" answer can be **verified** in polynomial time given a certificate |
| **NP-Hard** | at least as hard as every problem in NP (every NP problem reduces to it); need not be in NP |
| **NP-Complete** | in NP **and** NP-Hard |



<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 250" font-family="Fira Sans, DejaVu Sans, sans-serif" role="img" aria-label="P, NP, NP-Hard, NP-Complete"> <ellipse cx="190" cy="125" rx="160" ry="105" fill="#e3f3f3" stroke="#0e8a8a" stroke-width="2"/> <ellipse cx="340" cy="125" rx="150" ry="105" fill="#fdf0d5" fill-opacity="0.75" stroke="#c77d02" stroke-width="2"/> <ellipse cx="105" cy="130" rx="62" ry="50" fill="#bfe3e3" stroke="#12355b" stroke-width="2"/> <text x="105" y="136" text-anchor="middle" font-size="18" font-weight="700" fill="#12355b">P</text> <text x="125" y="64" text-anchor="middle" font-size="15" font-weight="700" fill="#0e8a8a">NP</text> <text x="272" y="120" text-anchor="middle" font-size="13" font-weight="700" fill="#12355b">NP-Complete</text> <text x="272" y="138" text-anchor="middle" font-size="9" fill="#12355b">SAT, 3-colouring,</text><text x="272" y="150" text-anchor="middle" font-size="9" fill="#12355b">Hamiltonian cycle</text> <text x="425" y="120" text-anchor="middle" font-size="13" font-weight="700" fill="#8a5a00">NP-Hard</text> <text x="425" y="138" text-anchor="middle" font-size="9.5" fill="#8a5a00">(not necessarily in NP)</text> <text x="118" y="188" text-anchor="middle" font-size="9" fill="#12355b">sorting, shortest path</text> </svg><figcaption><b>Figure 4.</b> Complexity classes. The picture shown assumes P ≠ NP, which is unproven.</figcaption></figure>



**Verifying is easier than finding.** Subset sum with n = 20 numbers and target 103:



| Step | Work done |
|---|---|
| Find a subset summing to 103 (n=20, brute force) | 383 subsets tried (worst case 2²⁰ = 1,048,576) |
| Verify the answer {34, 4, 12, 5, 2, 27, 19} | 7 additions + 1 comparison |




**Facts to remember** (checked against the sources in References):

| Fact | Detail |
|---|---|
| First NP-complete problem | SAT, shown by Cook (1971) and independently by Levin; the Cook–Levin theorem |
| Karp's list | 21 NP-complete problems (1972), showing the phenomenon is widespread |
| Open problem | P versus NP is a Clay Mathematics Institute Millennium Prize problem (US$ 1,000,000) |
| Examples | NP-complete: SAT, 3-colouring, Hamiltonian cycle, subset sum, decision TSP, 0/1 knapsack (decision). In P: shortest path, MST, sorting |

<div class="exam" markdown="1">
**Exam outline (7–8 marks): "Explain P, NP, NP-Hard and NP-Complete".** (1) Define each with the verifier idea. (2) Draw the Venn diagram above. (3) Give one example per class. (4) State the reduction idea: if A ≤ₚ B and A is NP-hard then B is NP-hard. (5) State why P = NP would collapse the picture. (6) Mention that Hamiltonian cycle and 0/1 knapsack (Units III–IV) are the NP-complete problems met in this course, which is why we use B&B and backtracking instead of polynomial algorithms.
</div>


<div class="pb"></div>

# 5. Unit II: Divide and Conquer, Greedy

## 5.1 Divide and Conquer: principle, control abstraction, time analysis

**Principle.** *Divide* the problem into independent smaller instances of the same kind, *conquer* each recursively (solve directly when small), *combine* the answers.

**Analogy.** Sorting a huge pile of exam papers: split among friends, each sorts a sub-pile, then merge the sorted piles.

```text
Algorithm DAndC(P)                       // control abstraction
    if Small(P) then return S(P)         // solve directly
    else
        divide P into P1, P2, ..., Pk
        return Combine( DAndC(P1), DAndC(P2), ..., DAndC(Pk) )
```



<figure class="fig"><pre class="mermaid" style="width:62%;margin:0 auto">flowchart TD
 S(["DAndC(P)"]) --> Q{"Small(P)?"}
 Q -->|yes| A["Solve directly: S(P)"]
 Q -->|no| B["Divide P into P1 ... Pk"]
 B --> C["Call DAndC on each Pi"]
 C --> D["Combine the k answers"]
 A --> E(["Return"])
 D --> E</pre><figcaption><b>Figure 5.</b> Control flow of Divide and Conquer.</figcaption></figure>



**Time analysis of the control abstraction.** Let g(n) be the time for a small instance and f(n) the time to divide plus combine:

T(n) = g(n) if n is small; otherwise T(n₁) + T(n₂) + … + T(n_k) + f(n).

When the instance is split into **a** subproblems of size **n/b**: **T(n) = a·T(n/b) + f(n)**, solved with the Master theorem (section 4.6).

| Algorithm | a | b | f(n) | Master case | T(n) |
|---|---|---|---|---|---|
| Binary search | 1 | 2 | 1 | 2 (k=0) | Θ(log n) |
| Merge sort | 2 | 2 | n | 2 | Θ(n log n) |
| Quick sort (balanced) | 2 | 2 | n | 2 | Θ(n log n) |
| Karatsuba | 3 | 2 | n | 1 | Θ(n^1.585) |

<div class="exam" markdown="1">
**Why D&C fits.** Subproblems are *independent* (no overlap), so there is nothing to memoise (that would be DP), and no single greedy choice settles the answer.
</div>

## 5.2 Binary search

**Idea.** In a sorted array, compare the key with the middle element and discard the half that cannot contain it. **Analogy:** finding a word in a dictionary by opening near the middle.

**Paradigm and why.** D&C with a trivial combine step: one subproblem of half size, so it is also called *decrease and conquer*. The sorted order lets one comparison eliminate half the candidates.



```cpp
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
```



**Dry run** on a = {3, 8, 14, 21, 27, 35, 42, 56, 63, 71, 88}, key = 56 (real run in the program output, reproduced by Python):



| Step | lo | hi | mid | a[mid] | Action |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 35 | lo = mid+1 |
| 2 | 6 | 10 | 8 | 63 | hi = mid−1 |
| 3 | 6 | 7 | 6 | 42 | lo = mid+1 |
| 4 | 7 | 7 | 7 | 56 | found |






```text
Search 56:
step 1: lo=0 hi=10 mid=5 a[mid]=35
step 2: lo=6 hi=10 mid=8 a[mid]=63
step 3: lo=6 hi=7 mid=6 a[mid]=42
step 4: lo=7 hi=7 mid=7 a[mid]=56
-> index 7 in 4 steps
Search 50 (absent):
step 1: lo=0 hi=10 mid=5 a[mid]=35
step 2: lo=6 hi=10 mid=8 a[mid]=63
step 3: lo=6 hi=7 mid=6 a[mid]=42
step 4: lo=7 hi=7 mid=7 a[mid]=56
-> index -1 in 4 steps
```



**Complexity.** T(n) = T(n/2) + 1, T(1) = 1 ⇒ T(n) = ⌊log₂n⌋ + 1. Best case Θ(1) (key at the middle); worst and average Θ(log n). Space O(1) (iterative) or O(log n) (recursive stack). The program tried *every* present key and two absent keys for each size:



| n | worst steps (measured) | ⌊log₂ n⌋ + 1 |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 2 | 2 |
| 7 | 3 | 3 |
| 8 | 4 | 4 |
| 15 | 4 | 4 |
| 16 | 5 | 5 |
| 1,000 | 10 | 10 |
| 1,000,000 | 20 | 20 |




<div class="exam" markdown="1">
**Exam outline (7 marks).** Definition and precondition (sorted) → pseudocode → trace as above → recurrence T(n) = T(n/2) + 1 and its solution by Master theorem (a=1, b=2, f=1: Case 2) → best/worst/average → compare with linear search Θ(n).
</div>
<div class="mistake" markdown="1">
**Common mistakes.** Using `(lo+hi)/2` when lo+hi can overflow (use `lo+(hi-lo)/2`); forgetting the array must be sorted; writing `hi = mid` instead of `mid - 1` (infinite loop).
</div>
**Why not another paradigm?** *Greedy/DP* have no optimisation to perform. A linear scan ignores the order and costs Θ(n).

## 5.3 Quick sort

**Idea.** Pick a **pivot**, partition the array so smaller elements are left and larger are right, then sort both sides recursively. **Analogy:** sorting books by first choosing one book and splitting the shelf into "before it" and "after it".

**Paradigm and why.** D&C where the *divide* step does the work (partition) and *combine* is free, because after partitioning the pivot is already in its final position.



```cpp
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
```



**Dry run** of the first partition on {7, 2, 1, 8, 6, 3, 5, 4} with pivot 4 (the last element):



| j | array after step j (pivot 4 at the end) | i |
|---|---|---|
| 0 | 7 2 1 8 6 3 5 4 | — |
| 1 | 2 7 1 8 6 3 5 4 | — |
| 2 | 2 1 7 8 6 3 5 4 | — |
| 3 | 2 1 7 8 6 3 5 4 | — |
| 4 | 2 1 7 8 6 3 5 4 | — |
| 5 | 2 1 3 8 6 7 5 4 | — |
| 6 | 2 1 3 8 6 7 5 4 | — |




Result: {2, 1, 3, **4**, 6, 7, 5, 8}. Pivot 4 is at its final index 3; left part {2,1,3}, right part {6,7,5,8} are sorted recursively. Program output:



```text
Trace of the first partition (pivot=4):
  j=0: 7 2 1 8 6 3 5 4 
  j=1: 2 7 1 8 6 3 5 4 
  j=2: 2 1 7 8 6 3 5 4 
  j=3: 2 1 7 8 6 3 5 4 
  j=4: 2 1 7 8 6 3 5 4 
  j=5: 2 1 3 8 6 7 5 4 
  j=6: 2 1 3 8 6 7 5 4 
after partition: 2 1 3 4 6 7 5 8
sorted: 1 2 3 4 5 6 7 8
```



**Complexity derivation.**

| Case | Partition shape | Recurrence | Result |
|---|---|---|---|
| Best | halves | T(n) = 2T(n/2) + n | Θ(n log n) (Master Case 2) |
| Worst | 0 and n−1 (already sorted + last pivot) | T(n) = T(n−1) + n | n(n−1)/2 = Θ(n²) |
| Average | random | 2(n+1)Hₙ − 4n | ≈ 1.39 n log₂n = Θ(n log n) |

Measured (program output, comparisons counted):



```text
n sorted_input_comparisons n(n-1)/2 random_avg_comparisons
100 4950 4950 655.3
1000 499500 499500 11049.9
```



The sorted input costs exactly n(n−1)/2 (4,950 for n=100; 499,500 for n=1000). The random-input average for n=1000 is 11,050, matching the exact expectation 2(n+1)Hₙ − 4n ≈ 10,985 within 3% (checked by code). Space: O(log n) expected stack, O(n) worst. Quick sort is in-place and **not stable**. Hoare published it in 1962.

<div class="exam" markdown="1">
**Exam outline (8 marks).** Algorithm + partition pseudocode → trace → three recurrences with solutions → why worst case occurs (sorted input, fixed pivot) → remedies: random pivot, median-of-three → compare with merge sort (space, stability).
</div>
**Why not DP or greedy?** Subproblems (left and right parts) never overlap, so DP gains nothing; no greedy choice defines a sorted order faster than comparing elements.

## 5.4 Integer multiplication (Karatsuba) — Lab 1

**Idea.** Multiply two n-digit numbers with **three** half-size multiplications instead of four. Split A = a₁·10^m + a₀ and B = b₁·10^m + b₀ (m = n/2):

A·B = z₂·10^(2m) + (z₁ − z₂ − z₀)·10^m + z₀, with z₀ = a₀b₀, z₂ = a₁b₁, **z₁ = (a₀ + a₁)(b₀ + b₁)**.

The middle term a₀b₁ + a₁b₀ equals z₁ − z₂ − z₀, so one multiplication is saved. **Analogy:** a shortcut that trades one multiplication for a few cheap additions.

**Paradigm and why.** D&C: the big problem splits into independent smaller multiplications; combine is only shifts and additions, Θ(n).

**Worked example (by hand, verified by code).** 1234 × 5678: a₁=12, a₀=34, b₁=56, b₀=78.

| Quantity | Value |
|---|---|
| z₀ = 34 × 78 | 2,652 |
| z₂ = 12 × 56 | 672 |
| z₁ = (12+34)(56+78) = 46 × 134 | 6,164 |
| middle = z₁ − z₂ − z₀ | 2,840 |
| result = z₂·10⁴ + middle·10² + z₀ | **7,006,652** |



```cpp
Big karatsuba(Big a, Big b) {
    size_t n = max(a.size(), b.size());
    if (n == 1) {                      // base case: one digit times one digit
        digitMults++;
        int p = a[0] * b[0];
        return trim(Big{p % 10, p / 10});
    }
    a.resize(n, 0); b.resize(n, 0);
    size_t m = n / 2;                  // low part has m digits
    Big a0 = trim(Big(a.begin(), a.begin() + m)), a1 = trim(Big(a.begin() + m, a.end()));
    Big b0 = trim(Big(b.begin(), b.begin() + m)), b1 = trim(Big(b.begin() + m, b.end()));
    Big z0 = karatsuba(a0, b0);                          // low  x low
    Big z2 = karatsuba(a1, b1);                          // high x high
    Big z1 = karatsuba(add(a0, a1), add(b0, b1));        // (a0+a1)(b0+b1)
    Big mid = sub(sub(z1, z2), z0);                      // a0*b1 + a1*b0
    return add(add(z0, shiftBy(mid, (int)m)), shiftBy(z2, 2 * (int)m));
}
```



Real runs (the program multiplies decimal strings of any length; every product was compared with Python's big-integer product):



| a | b | digits | Karatsuba digit-mults | Schoolbook digit-mults |
|---|---|---|---|---|
| `1234` | `5678` | 4 | 17 | 16 |
| `123456789012345` | `987654321098765` | 15 | 145 | 225 |
| `123456789012345678` | `987654321098765432` | 18 | 179 | 324 |
| `99999999999999999999` | `99999999999999999999` | 20 | 323 | 400 |
| `1000000000000000` | `1000000000000000` | 16 | 31 | 256 |




<div class="note" markdown="1">
The recursion here goes down to single digits to expose the 3-way structure, so for tiny inputs (4 digits: 17 vs 16) it does *more* work than the schoolbook method. For 15–20 digit numbers it already wins (for 18 digits: 179 vs 324). Real libraries stop the recursion below a cutoff and use schoolbook there.
</div>

**Complexity.** T(n) = 3T(n/2) + n; a = 3, b = 2, n^(log₂3) ≈ n^1.585; f(n) = n = O(n^(1.585−ε)) ⇒ Master Case 1 ⇒ **Θ(n^1.585)**, versus Θ(n²) for the schoolbook method (T(n) = 4T(n/2) + n). Space O(n). The idea was found by Karatsuba in 1960 and published with Ofman in 1962.

<div class="exam" markdown="1">
**Exam outline (7 marks).** Split formula → three products z₀, z₁, z₂ → example (above) → recurrence T(n) = 3T(n/2) + n → Θ(n^log₂3) → compare to Θ(n²).
</div>
**Why not DP or greedy?** There are no overlapping subproblems and no choice to optimise.

## 5.5 Merge sort (self-study)

**Idea.** Split the array in halves, sort each half, then **merge** two sorted halves by repeatedly taking the smaller front element. **Analogy:** merging two sorted piles of cards.

**Paradigm and why.** D&C where *divide* is trivial (take the midpoint) and *combine* does the work. Guaranteed balanced halves ⇒ always Θ(n log n).



<figure class="fig"><pre class="mermaid" style="width:84%;margin:0 auto">flowchart TD
 A["8 items"] --> B["4"]
 A --> C["4"]
 B --> D["2"]
 B --> E["2"]
 C --> F["2"]
 C --> G["2"]
 D --> H["1"]
 D --> I["1"]
 E --> J["1"]
 E --> K["1"]
 F --> L["1"]
 F --> M["1"]
 G --> N["1"]
 G --> O["1"]</pre><figcaption><b>Figure 6.</b> Merge sort recursion tree for n = 8 (levels: log₂8 = 3 splits).</figcaption></figure>





```cpp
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
```



**Dry run** on {38, 27, 43, 3, 9, 82, 10}:



| Merge # | Left (sorted) | Right (sorted) | Merged |
|---|---|---|---|
| 1 | [27] | [43] | [27, 43] |
| 2 | [38] | [27, 43] | [27, 38, 43] |
| 3 | [3] | [9] | [3, 9] |
| 4 | [82] | [10] | [10, 82] |
| 5 | [3, 9] | [10, 82] | [3, 9, 10, 82] |
| 6 | [27, 38, 43] | [3, 9, 10, 82] | [3, 9, 10, 27, 38, 43, 82] |




**Complexity.** T(n) = 2T(n/2) + n ⇒ Θ(n log n) in best, average and worst cases; each of the log n levels does n work (see tree). Extra space O(n). **Stable.** The exact worst-case comparison count for n = 2..8 (all permutations tried) is in the table of section 4.3.

**Merge sort vs quick sort.**

| | Merge sort | Quick sort |
|---|---|---|
| Worst case | Θ(n log n) | Θ(n²) |
| Extra space | O(n) | O(log n) expected |
| Stable | yes | no |
| Cache behaviour | sequential, good | in-place, good |

## 5.6 Greedy method: principle

A **greedy** algorithm builds a solution step by step, always taking the choice that looks best *right now*, and never reconsiders. It is correct only when the problem has:

1. **Greedy-choice property**: some optimal solution contains the greedy first choice.
2. **Optimal substructure**: after the choice, the rest is a smaller instance of the same problem.

**Proof technique, exchange argument.** Take any optimal solution O. If it does not contain the greedy choice g, swap g in for an element of O; show the new solution is *no worse*. Hence an optimal solution containing g exists. Repeat by induction.

```text
Algorithm Greedy(A, n)               // control abstraction
    solution = empty
    for i = 1 to n
        x = Select(A)                // pick the most promising candidate
        if Feasible(solution, x) then solution = Union(solution, x)
    return solution
```

## 5.7 Fractional knapsack

**Problem.** n items with profit pᵢ and weight wᵢ; a bag of capacity M; items may be **split**. Maximise total profit.

**Idea.** Sort by profit/weight ratio (best value per kg first); take whole items until the bag is full, then a fraction of the next item. **Analogy:** filling a bag with the most expensive-per-kilogram goods first.

**Paradigm and why.** Greedy: the ratio order has the greedy-choice property. *Exchange argument:* if the optimal bag holds some of a lower-ratio item while a higher-ratio item is not fully taken, swapping equal weight of the two raises profit, a contradiction.



```cpp
// Fractional knapsack (greedy by profit/weight ratio).
#include <bits/stdc++.h>
using namespace std;
struct Item { int id; double p, w; };

int main() {
    vector<Item> it = {{1, 25, 18}, {2, 24, 15}, {3, 15, 10}};
    double M = 20, profit = 0;
    sort(it.begin(), it.end(), [](const Item& x, const Item& y) { return x.p / x.w > y.p / y.w; });
    for (auto& x : it) printf("item %d ratio %.3f\n", x.id, x.p / x.w);
    for (auto& x : it) {
        if (M <= 0) break;
        double take = min(1.0, M / x.w);       // whole item, or the fraction that fits
        profit += take * x.p;
        M -= take * x.w;
        printf("take %.3f of item %d -> profit %.2f, capacity left %.2f\n", take, x.id, profit, M);
    }
    printf("MAX PROFIT %.2f\n", profit);
}
```



Items (p, w): 1 = (25, 18), 2 = (24, 15), 3 = (15, 10); M = 20. Real output:



```text
item 2 ratio 1.600
item 3 ratio 1.500
item 1 ratio 1.389
take 1.000 of item 2 -> profit 24.00, capacity left 5.00
take 0.500 of item 3 -> profit 31.50, capacity left 0.00
MAX PROFIT 31.50
```



**Result** 24 + ½·15 = **31.5**, verified against an independent linear-programming solver. **Complexity:** sorting dominates, Θ(n log n); the scan is Θ(n); space O(1) extra.

<div class="exam" markdown="1">
**Exam outline.** Problem statement → ratio table → greedy steps (as above) → profit 31.5 → proof by exchange argument → complexity → note that the **0/1** version needs DP (section 6.5).
</div>
**Why not DP?** DP also works but is needless: greedy is O(n log n). **Why does greedy fail for 0/1?** Items cannot be split, so a good-ratio item may waste capacity (section 6.5 shows 160 vs 220).

## 5.8 Job sequencing with deadlines — Lab 2

**Problem.** n unit-time jobs, job i has deadline dᵢ and profit pᵢ (earned only if it finishes by dᵢ). One machine. Maximise total profit.

**Idea.** Consider jobs by decreasing profit; put each in the **latest free slot ≤ its deadline**; skip it if no such slot exists. **Analogy:** booking the most valuable meetings first, and pushing each as late as its deadline allows so earlier slots stay free.

**Paradigm and why.** Greedy by profit. A set of jobs is feasible iff, when sorted by deadline, the i-th job has deadline ≥ i; feasible sets form a *matroid*, which is exactly the structure for which "take the best feasible item" is optimal.



```cpp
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
```



Real output (Example A: p = (100,10,15,27), d = (2,1,2,1); Example B: p = (20,15,10,5,1), d = (2,2,1,3,3); Lab instance with 7 jobs):



```text
Example A
job 1 (d=2,p=100) -> slot 2
job 4 (d=1,p=27) -> slot 1
schedule: 4 1
PROFIT_A 127
Example B
job 1 (d=2,p=20) -> slot 2
job 2 (d=2,p=15) -> slot 1
job 4 (d=3,p=5) -> slot 3
schedule: 2 1 4
PROFIT_B 40
Lab instance
job 1 (d=4,p=70) -> slot 4
job 6 (d=2,p=55) -> slot 2
job 4 (d=3,p=35) -> slot 3
job 7 (d=3,p=30) -> slot 1
schedule: 7 6 4 1
PROFIT_LAB 190
```



Greedy profit equals the brute-force optimum over all subsets in all three cases (checked by code): A = 127, B = 40, Lab = 190.

**Complexity.** Sorting O(n log n); the slot search costs O(n) per job, so **O(n²)** worst case; with a disjoint-set (union-find) structure to find free slots it drops to O(n log n). Space O(n).

<div class="exam" markdown="1">
**Exam outline.** Statement → greedy rule → table of jobs sorted by profit with the chosen slot → schedule and profit → complexity O(n²) → feasibility test.
</div>
<div class="mistake" markdown="1">
**Common mistake.** Sorting by deadline instead of by profit, or placing a job in the *earliest* free slot (which can block a later job with a tight deadline).
</div>
**Why not DP?** DP works (over subsets) but is exponential; greedy is both simpler and optimal here.

## 5.9 Dijkstra's single-source shortest paths — Lab 3

**Idea.** Maintain a tentative distance for every vertex. Repeatedly **finalise the unfinalised vertex with the smallest distance**, then **relax** its outgoing edges (dist[v] = min(dist[v], dist[u] + w)). **Analogy:** an oil spill spreading from the source at equal speed along roads; the first time it reaches a town is that town's shortest distance.

**Paradigm and why.** Greedy: the closest unfinalised vertex cannot be improved later *because all weights are non-negative*, so any other route is at least as long. Optimal substructure: a prefix of a shortest path is a shortest path.



```cpp
vector<int> dijkstra(int n, const vector<vector<pii>>& g, int src, vector<int>& parent, bool trace) {
    const int INF = INT_MAX;
    vector<int> dist(n, INF);
    vector<bool> done(n, false);
    parent.assign(n, -1);
    priority_queue<pii, vector<pii>, greater<pii>> pq;   // min-heap
    dist[src] = 0;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (done[u]) continue;                           // stale heap entry
        done[u] = true;                                  // dist[u] is now final
        if (trace) printf("extract %d (dist %d)\n", u, d);
        for (auto [v, w] : g[u]) {                       // relax every edge u->v
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                parent[v] = u;
                pq.push({dist[v], v});
                if (trace) printf("   relax %d: dist=%d via %d\n", v, dist[v], u);
            }
        }
    }
    return dist;
}
```



**Dry run** on the 6-vertex graph below (source 0):



<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 260" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="Dijkstra shortest-path tree"><line x1="60.5" y1="120.7" x2="129.5" y2="59.3" stroke="#0e8a8a" stroke-width="3.2"/><text x="101.0" y="99.7" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">7</text><line x1="60.5" y1="139.3" x2="129.5" y2="200.7" stroke="#0e8a8a" stroke-width="3.2"/><text x="89.0" y="179.7" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">9</text><line x1="63.2" y1="134.8" x2="256.8" y2="205.2" stroke="#9aa5b1" stroke-width="1.3"/><text x="156.9" y="181.5" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">14</text><line x1="140.0" y1="64.0" x2="140.0" y2="196.0" stroke="#9aa5b1" stroke-width="1.3"/><text x="131.0" y="133.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">10</text><line x1="154.0" y1="50.0" x2="256.0" y2="50.0" stroke="#9aa5b1" stroke-width="1.3"/><text x="205.0" y="62.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">15</text><line x1="148.8" y1="199.1" x2="261.2" y2="60.9" stroke="#0e8a8a" stroke-width="3.2"/><text x="212.0" y="138.7" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">11</text><line x1="154.0" y1="210.0" x2="256.0" y2="210.0" stroke="#0e8a8a" stroke-width="3.2"/><text x="205.0" y="222.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><line x1="281.9" y1="57.3" x2="388.1" y2="122.7" stroke="#9aa5b1" stroke-width="1.3"/><text x="330.3" y="100.7" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">6</text><line x1="388.1" y1="137.3" x2="281.9" y2="202.7" stroke="#0e8a8a" stroke-width="3.2"/><text x="330.3" y="165.3" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">9</text><circle cx="50" cy="130" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="50" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">0</text><circle cx="140" cy="50" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="140" y="54" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">1</text><circle cx="140" cy="210" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="140" y="214" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">2</text><circle cx="270" cy="50" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="270" y="54" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">3</text><circle cx="400" cy="130" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="400" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">4</text><circle cx="270" cy="210" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="270" y="214" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">5</text></svg><figcaption><b>Figure 7.</b> Graph used for the trace. Bold teal edges are the shortest-path tree found by the run.</figcaption></figure>





| Extract order | Vertex | Final dist |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 7 |
| 3 | 2 | 9 |
| 4 | 5 | 11 |
| 5 | 3 | 20 |
| 6 | 4 | 20 |






```text
extract 0 (dist 0)
   relax 1: dist=7 via 0
   relax 2: dist=9 via 0
   relax 5: dist=14 via 0
extract 1 (dist 7)
   relax 3: dist=22 via 1
extract 2 (dist 9)
   relax 3: dist=20 via 2
   relax 5: dist=11 via 2
extract 5 (dist 11)
   relax 4: dist=20 via 5
extract 3 (dist 20)
extract 4 (dist 20)
SMALL_DIST 0 7 9 20 20 11
```



Final distances 0, 7, 9, 20, 20, 11 (these equal the textbook values for this classic graph and an independent Bellman-Ford run).

**Lab 3 dungeon (16 rooms, rooms 14 and 15 sealed off, unreachable = −1).** Output from the program and from an independent reference agree:



| Room | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dist | 0 | 3 | 2 | 8 | 10 | 14 | 13 | 15 | 20 | 17 | 22 | 23 | 24 | 28 | -1 | -1 |




Shortest route 0 → 13 (cost 28): `0 2 1 3 5 7 9 10 12 13`.

**Complexity.** With a binary heap: O((V + E) log V). With an array and linear minimum search: O(V²) (better for dense graphs). Space O(V + E).

<div class="mistake" markdown="1">
**Why negative edges break Dijkstra.** Graph s→a (2), s→b (3), b→a (−2). Dijkstra finalises a at distance 2 before it sees b; the true shortest distance to a is 3 − 2 = 1. Use Bellman-Ford (section 6.2). Edge weights here were checked by code: Dijkstra gives 2, Bellman-Ford gives 1.
</div>
<div class="exam" markdown="1">
**Exam outline (8 marks).** Problem + non-negative weights → pseudocode with Relax → trace table (as above) → shortest-path tree figure → complexity for array vs heap → proof idea (greedy invariant) → limitation. Dijkstra described the algorithm in 1959.
</div>
**Why not DP?** Bellman-Ford (DP) handles negative edges but costs O(VE). With non-negative weights greedy is faster.

## 5.10 Minimum spanning tree: Prim and Kruskal (self-study)

**Problem.** Connect all V vertices of a weighted undirected graph with V − 1 edges of minimum total weight.

**Cut property (why greedy works).** For any cut of the graph, the lightest edge crossing it belongs to some MST. Both algorithms repeatedly add a safe edge.

| | Kruskal | Prim |
|---|---|---|
| Idea | sort edges; add the cheapest edge that does not form a cycle (union-find) | grow one tree; add the cheapest edge leaving it (heap) |
| Analogy | joining the cheapest cables anywhere first | extending one network outward |
| Time | O(E log E) = O(E log V) | O(E log V) with heap; O(V²) with matrix |
| Better for | sparse graphs | dense graphs |



```cpp
// Minimum spanning tree: Kruskal (sort edges + union-find) and Prim (grow one tree with a heap).
#include <bits/stdc++.h>
using namespace std;
struct Edge { int u, v, w; };
vector<int> par;
int findSet(int x) { return par[x] == x ? x : par[x] = findSet(par[x]); }  // path compression

int main() {
    int n = 6;
    vector<Edge> E = {{0,1,4},{0,2,4},{1,2,2},{2,3,3},{2,5,2},{2,4,4},{3,4,3},{5,4,3}};
    // ---- Kruskal ----
    vector<Edge> s = E;
    sort(s.begin(), s.end(), [](const Edge& a, const Edge& b) { return a.w < b.w; });
    par.resize(n); iota(par.begin(), par.end(), 0);
    int kw = 0;
    for (auto& e : s) {
        int a = findSet(e.u), b = findSet(e.v);
        if (a != b) {                       // joins two components -> no cycle
            par[a] = b; kw += e.w;
            printf("Kruskal takes (%d,%d) w=%d\n", e.u, e.v, e.w);
        } else printf("Kruskal skips (%d,%d) w=%d (cycle)\n", e.u, e.v, e.w);
    }
    printf("KRUSKAL_WEIGHT %d\n", kw);
    // ---- Prim ----
    vector<vector<pair<int,int>>> g(n);
    for (auto& e : E) { g[e.u].push_back({e.v, e.w}); g[e.v].push_back({e.u, e.w}); }
    vector<bool> in(n, false);
    priority_queue<tuple<int,int,int>, vector<tuple<int,int,int>>, greater<>> pq;  // (w, to, from)
    pq.push({0, 0, -1});
    int pw = 0;
    while (!pq.empty()) {
        auto [w, v, from] = pq.top(); pq.pop();
        if (in[v]) continue;
        in[v] = true; pw += w;
        if (from >= 0) printf("Prim adds (%d,%d) w=%d\n", from, v, w);
        for (auto [x, c] : g[v]) if (!in[x]) pq.push({c, x, v});
    }
    printf("PRIM_WEIGHT %d\n", pw);
}
```





<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 265" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="Minimum spanning tree"><line x1="60.9" y1="121.3" x2="139.1" y2="58.7" stroke="#0e8a8a" stroke-width="3.2"/><text x="105.6" y="100.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">4</text><line x1="63.9" y1="132.0" x2="176.1" y2="148.0" stroke="#9aa5b1" stroke-width="1.3"/><text x="118.7" y="151.9" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">4</text><line x1="155.2" y1="63.0" x2="184.8" y2="137.0" stroke="#0e8a8a" stroke-width="3.2"/><text x="161.6" y="106.3" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><line x1="202.2" y1="143.1" x2="317.8" y2="76.9" stroke="#0e8a8a" stroke-width="3.2"/><text x="264.5" y="120.8" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><line x1="198.9" y1="160.8" x2="251.1" y2="224.2" stroke="#0e8a8a" stroke-width="3.2"/><text x="218.1" y="201.2" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><line x1="203.9" y1="151.3" x2="386.1" y2="168.7" stroke="#9aa5b1" stroke-width="1.3"/><text x="294.1" y="172.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">4</text><line x1="338.0" y1="81.5" x2="392.0" y2="158.5" stroke="#0e8a8a" stroke-width="3.2"/><text x="357.6" y="128.2" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><line x1="272.7" y1="229.1" x2="387.3" y2="175.9" stroke="#9aa5b1" stroke-width="1.3"/><text x="333.8" y="213.7" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><circle cx="50" cy="130" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="50" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">0</text><circle cx="150" cy="50" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="150" y="54" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">1</text><circle cx="190" cy="150" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="190" y="154" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">2</text><circle cx="330" cy="70" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="330" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">3</text><circle cx="400" cy="170" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="400" y="174" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">4</text><circle cx="260" cy="235" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="260" y="239" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">5</text></svg><figcaption><b>Figure 8.</b> MST of the 6-vertex example (bold edges), total weight 14.</figcaption></figure>



Real output:



```text
Kruskal takes (1,2) w=2
Kruskal takes (2,5) w=2
Kruskal takes (2,3) w=3
Kruskal takes (3,4) w=3
Kruskal skips (5,4) w=3 (cycle)
Kruskal takes (0,1) w=4
Kruskal skips (0,2) w=4 (cycle)
Kruskal skips (2,4) w=4 (cycle)
KRUSKAL_WEIGHT 14
Prim adds (0,1) w=4
Prim adds (1,2) w=2
Prim adds (2,5) w=2
Prim adds (2,3) w=3
Prim adds (3,4) w=3
PRIM_WEIGHT 14
```



Both algorithms give weight **14**; brute force over all spanning trees of this graph also gives 14. The tree itself can differ when equal weights exist, the weight cannot.

<div class="exam" markdown="1">
**Exam outline.** Define MST → cut property → Kruskal steps with cycle test (union-find) → Prim steps → trace on a graph → complexities → difference between Prim and Dijkstra (Prim's key is the *edge* weight, Dijkstra's key is the *total path* length). Kruskal published in 1956, Prim in 1957 (Jarník earlier, 1930).
</div>
**Why not DP or D&C?** The cut property makes a local choice safe, so no table or recursion is needed.


<div class="pb"></div>

# 6. Unit III: Dynamic Programming and Branch & Bound

## 6.1 Dynamic programming: principle

DP solves a problem by combining answers to **overlapping subproblems**, solving each subproblem **once** and storing it in a table.

| Requirement | Meaning |
|---|---|
| Optimal substructure | an optimal solution contains optimal solutions to its subproblems |
| Overlapping subproblems | the same subproblem is needed many times (otherwise plain D&C) |

| Style | How | Used in this chapter |
|---|---|---|
| Tabulation (bottom-up) | fill the table in dependency order | all algorithms below |
| Memoisation (top-down) | recursion + cache | same recurrences, same cost |

**Analogy.** Writing intermediate results of a long calculation in a notebook so you never recompute them.

## 6.2 Bellman-Ford

**Idea.** Relax **every edge**, V − 1 times. After pass k, every vertex whose shortest path uses ≤ k edges has its final distance. **Analogy:** news travelling one hop per round: after V − 1 rounds everyone reachable has heard it. A V-th pass that still improves something proves a **negative cycle**.

**Paradigm and why.** DP over the number of edges: dₖ(v) = min over edges (u,v) of dₖ₋₁(u) + w(u,v). A shortest path has at most V − 1 edges (no repeated vertex), so V − 1 rounds suffice. It handles negative weights, where greedy Dijkstra fails.



```cpp
bool bellmanFord(int n, const vector<Edge>& E, int src, vector<long long>& d, bool trace) {
    const long long INF = LLONG_MAX / 4;
    d.assign(n, INF);
    d[src] = 0;
    for (int pass = 1; pass <= n - 1; pass++) {          // shortest paths use at most n-1 edges
        for (auto& e : E)
            if (d[e.u] < INF && d[e.u] + e.w < d[e.v]) d[e.v] = d[e.u] + e.w;   // relax
        if (trace) {
            printf("after pass %d:", pass);
            for (int i = 0; i < n; i++) { if (d[i] >= INF) printf(" inf"); else printf(" %lld", d[i]); }
            printf("\n");
        }
    }
    for (auto& e : E)                                    // n-th pass: any improvement => negative cycle
        if (d[e.u] < INF && d[e.u] + e.w < d[e.v]) return false;
    return true;
}
```



**Dry run.** Graph with vertices s,t,x,y,z and edges s→t 6, s→y 7, t→x 5, t→y 8, t→z −4, x→t −2, y→x −3, y→z 9, z→s 2, z→x 7 (source s):



| Pass | s | t | x | y | z |
|---|---|---|---|---|---|
| init | 0 | ∞ | ∞ | ∞ | ∞ |
| pass 1 | 0 | 6 | 4 | 7 | 2 |
| pass 2 | 0 | 2 | 4 | 7 | 2 |
| pass 3 | 0 | 2 | 4 | 7 | -2 |
| pass 4 | 0 | 2 | 4 | 7 | -2 |






```text
NO_NEGATIVE_CYCLE 1
DIST 0 2 4 7 -2
SECOND_GRAPH_NO_NEGATIVE_CYCLE 0
```



Distances: s 0, t 2, x 4, y 7, z −2 (equal to a networkx reference). Changing the weight of t→x from 5 to 1 creates the cycle t→x→t of weight 1 + (−2) = −1, and the program correctly reports a negative cycle.

**Complexity.** V − 1 passes × E edges = **O(VE)**; space O(V). **Dijkstra vs Bellman-Ford:** Dijkstra O((V+E) log V) but needs non-negative weights; Bellman-Ford O(VE) allows negative edges and detects negative cycles.

<div class="exam" markdown="1">
**Exam outline.** Relaxation definition → algorithm → trace by passes → negative-cycle test → O(VE) → comparison with Dijkstra. Historical note: first proposed by Shimbel (1955), published by Ford (1956) and Bellman (1958); Moore published a variant in 1959.
</div>
**Why not greedy?** A negative edge can make an already-finalised vertex cheaper, which breaks the greedy invariant (see section 5.9).

## 6.3 Floyd-Warshall all-pairs shortest paths — Lab 4

**Idea.** Allow the vertices 1, 2, …, V one at a time as **intermediate stops**. After allowing vertex k, Dᵏ[i][j] is the shortest i→j distance using only intermediates from {1..k}.

**Recurrence.** **Dᵏ[i][j] = min( Dᵏ⁻¹[i][j] , Dᵏ⁻¹[i][k] + Dᵏ⁻¹[k][j] )**, with D⁰ the weight matrix. **Analogy:** a phone company asks "does routing the call through city k ever make i→j cheaper?" for k = 1, 2, 3, …

**Paradigm and why.** DP: the subproblem (i, j, k) has optimal substructure (the best path through k splits into two best sub-paths) and is reused by many larger subproblems.



<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 250" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="4-city directed graph"><defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#6b7785"/></marker><marker id="arh" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0e8a8a"/></marker></defs><line x1="74.0" y1="70.0" x2="182.0" y2="70.0" stroke="#9aa5b1" stroke-width="1.3" marker-end="url(#ar)"/><text x="130.0" y="82.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><line x1="60.0" y1="84.0" x2="60.0" y2="172.0" stroke="#9aa5b1" stroke-width="1.3" marker-end="url(#ar)"/><text x="51.0" y="133.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">7</text><line x1="186.0" y1="70.0" x2="78.0" y2="70.0" stroke="#9aa5b1" stroke-width="1.3" marker-end="url(#ar)"/><text x="130.0" y="62.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">8</text><line x1="200.0" y1="84.0" x2="200.0" y2="172.0" stroke="#9aa5b1" stroke-width="1.3" marker-end="url(#ar)"/><text x="191.0" y="133.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><line x1="189.4" y1="180.9" x2="73.7" y2="81.7" stroke="#9aa5b1" stroke-width="1.3" marker-end="url(#ar)"/><text x="135.9" y="126.2" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">5</text><line x1="186.0" y1="190.0" x2="78.0" y2="190.0" stroke="#9aa5b1" stroke-width="1.3" marker-end="url(#ar)"/><text x="130.0" y="184.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><line x1="60.0" y1="176.0" x2="60.0" y2="88.0" stroke="#9aa5b1" stroke-width="1.3" marker-end="url(#ar)"/><text x="69.0" y="133.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><circle cx="60" cy="70" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="60" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">0</text><circle cx="200" cy="70" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="200" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">1</text><circle cx="200" cy="190" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="200" y="194" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">2</text><circle cx="60" cy="190" r="14" fill="#e3f3f3" stroke="#12355b" stroke-width="1.6"/><text x="60" y="194" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">3</text></svg><figcaption><b>Figure 9.</b> The 4-city directed graph used for the dry run.</figcaption></figure>



Real matrices (D⁰ is the input; ∞ = no direct line):



<div class='mats' markdown='0'><div><b>D<sup>0</sup></b><br><code>0&ensp;3&ensp;∞&ensp;7<br>8&ensp;0&ensp;2&ensp;∞<br>5&ensp;∞&ensp;0&ensp;1<br>2&ensp;∞&ensp;∞&ensp;0</code></div><div><b>D<sup>1</sup></b><br><code>0&ensp;3&ensp;∞&ensp;7<br>8&ensp;0&ensp;2&ensp;15<br>5&ensp;8&ensp;0&ensp;1<br>2&ensp;5&ensp;∞&ensp;0</code></div><div><b>D<sup>2</sup></b><br><code>0&ensp;3&ensp;5&ensp;7<br>8&ensp;0&ensp;2&ensp;15<br>5&ensp;8&ensp;0&ensp;1<br>2&ensp;5&ensp;7&ensp;0</code></div><div><b>D<sup>3</sup></b><br><code>0&ensp;3&ensp;5&ensp;6<br>7&ensp;0&ensp;2&ensp;3<br>5&ensp;8&ensp;0&ensp;1<br>2&ensp;5&ensp;7&ensp;0</code></div><div><b>D<sup>4</sup></b><br><code>0&ensp;3&ensp;5&ensp;6<br>5&ensp;0&ensp;2&ensp;3<br>3&ensp;6&ensp;0&ensp;1<br>2&ensp;5&ensp;7&ensp;0</code></div></div>




Check one cell by hand: D¹[1][3] (city 1 → city 3 via city 0): 8 + 7 = 15 beats ∞. D⁴[1][0] = 5 (1→2→3→0 = 2 + 1 + 2 = 5), improving the direct 8.

**Complexity.** Three nested loops: **Θ(V³)** time, Θ(V²) space (the matrix is updated in place). Negative edges are allowed; a negative cycle shows as D[i][i] < 0. Floyd and Warshall published the algorithm in 1962 (Roy's earlier 1959 work gave the transitive-closure form). The complete program is listed in Lab 4 (section 8).

<div class="exam" markdown="1">
**Exam outline (8 marks).** Problem → recurrence with meaning of k → pseudocode (three loops, k outermost) → matrix trace D⁰…D⁴ → Θ(V³) → path reconstruction with a next-hop matrix → compare: V runs of Dijkstra cost O(V(E+V) log V), better for sparse graphs.
</div>
<div class="mistake" markdown="1">
**Common mistake.** Putting the k loop **inside** the i, j loops: the algorithm then gives wrong answers. k must be the outermost loop.
</div>
**Why not greedy or D&C?** Many paths share sub-paths (overlap), which D&C would recompute; a greedy choice has no obvious safe step across all pairs.

## 6.4 Binomial coefficients

**Idea.** C(n, k) = C(n−1, k−1) + C(n−1, k), with C(n, 0) = C(n, n) = 1 (Pascal's triangle). **Analogy:** each entry is the sum of the two entries above it.

**Paradigm and why.** DP: the naive recursion recomputes the same C(i, j) values; it makes exactly 2·C(n,k) − 1 calls (checked by code for three cases), which is exponential, e.g. about 3.1 × 10⁸ calls for C(30,15). The table makes each value once.



```cpp
long long binomial(int n, int k) {
    vector<long long> row(k + 1, 0);       // only one row is kept: O(k) space
    row[0] = 1;
    for (int i = 1; i <= n; i++)
        for (int j = min(i, k); j >= 1; j--)   // right-to-left so row[j-1] is still the old row
            row[j] += row[j - 1];              // C(i,j) = C(i-1,j) + C(i-1,j-1)
    return row[k];
}
```



Table for n ≤ 7, k ≤ 4 (computed, equals `math.comb` for every cell):



| n \ k | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | 1 |  |  |  |  |
| 1 | 1 | 1 |  |  |  |
| 2 | 1 | 2 | 1 |  |  |
| 3 | 1 | 3 | 3 | 1 |  |
| 4 | 1 | 4 | 6 | 4 | 1 |
| 5 | 1 | 5 | 10 | 10 | 5 |
| 6 | 1 | 6 | 15 | 20 | 15 |
| 7 | 1 | 7 | 21 | 35 | 35 |






```text
C(7,4)=35 C(30,15)=155117520 C(40,20)=137846528820
```



**Complexity.** Θ(n·k) time. Space Θ(n·k) with the full table, **Θ(k)** with the single-row version shown. For n = 40, C(40,20) = 137,846,528,820 needs only 800 additions.

<div class="exam" markdown="1">
**Exam outline.** Recurrence and base cases → table filled row by row (as above) → Θ(nk) → space optimisation → why recursion is exponential.
</div>
**Why not D&C?** The recursive splitting is the same, but D&C ignores that subproblems overlap and recomputes them.

## 6.5 0/1 knapsack by dynamic programming

**Problem.** n items with weight wᵢ and value vᵢ, capacity W; each item is **taken or left** (no fractions). Maximise value.

**Recurrence.** **K[i][c] = max( K[i−1][c] , K[i−1][c − wᵢ] + vᵢ )** (second option only if wᵢ ≤ c); K[0][c] = 0. **Analogy:** for each item ask "is the bag better with it or without it?" for every possible remaining capacity.

**Paradigm and why.** DP: optimal substructure (best value with first i items and capacity c depends on best values with i − 1 items) and heavy overlap. Greedy fails because items are indivisible.



```cpp
int knapDP(const vector<int>& w, const vector<int>& v, int W, bool show) {
    int n = w.size();
    vector<vector<int>> K(n + 1, vector<int>(W + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int c = 0; c <= W; c++) {
            K[i][c] = K[i - 1][c];                                           // skip item i
            if (w[i - 1] <= c) K[i][c] = max(K[i][c], K[i - 1][c - w[i - 1]] + v[i - 1]);  // take item i
        }
    if (show) {
        printf("TABLE\n");
        for (int i = 0; i <= n; i++) { for (int c = 0; c <= W; c++) printf("%3d", K[i][c]); printf("\n"); }
        printf("CHOSEN:");
        int c = W;
        for (int i = n; i >= 1; i--)                                         // trace back
            if (K[i][c] != K[i - 1][c]) { printf(" %d", i); c -= w[i - 1]; }
        printf("\n");
    }
    return K[n][W];
}
```



**Dry run.** Items 1..4 with (w, v) = (2,3), (3,4), (4,5), (5,6); W = 5:



| i \ capacity | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (w=2, v=3) | 0 | 0 | 3 | 3 | 3 | 3 |
| 2 (w=3, v=4) | 0 | 0 | 3 | 4 | 4 | 7 |
| 3 (w=4, v=5) | 0 | 0 | 3 | 4 | 5 | 7 |
| 4 (w=5, v=6) | 0 | 0 | 3 | 4 | 5 | 7 |




Answer **K[4][5] = 7**. Trace back: K[4][5] = K[3][5] (item 4 not taken), K[3][5] = K[2][5] (item 3 not taken), K[2][5] ≠ K[1][5] so item 2 is taken (c becomes 2), K[1][2] ≠ K[0][2] so item 1 is taken. Items {1, 2}: weight 5, value 7 (program output: `CHOSEN: 2 1`).

**Complexity.** Θ(nW) time and space (Θ(W) space if only the value is needed). This is **pseudo-polynomial**: it is polynomial in the *number* W, not in its bit length, consistent with 0/1 knapsack being NP-hard.

**One problem, three paradigms.** Items (w, v) = (10,60), (20,100), (30,120), W = 50:

| Paradigm | Result | Comment |
|---|---|---|
| Greedy by ratio | 160 (items 1, 2) | **fails**: wastes 20 units of capacity |
| DP | **220** (items 2, 3) | correct; Θ(nW) |
| Branch & bound / backtracking | 220 | prunes with an upper bound (sections 6.8, 7.4) |

(Greedy 160 and optimum 220 were produced by the program and confirmed by brute force.)

<div class="exam" markdown="1">
**Exam outline (8 marks).** Statement → recurrence → table → trace-back → Θ(nW) → greedy counter-example above → contrast with fractional knapsack (greedy optimal).
</div>

## 6.6 Optimal Binary Search Tree (self-study)

**Problem.** Keys a₁ < a₂ < … < aₙ are searched with probabilities (weights) pᵢ for success and qᵢ for the gaps between keys (failures). Build the BST with the least expected search cost. **Analogy:** put the most-used words nearest the top of a dictionary tree.

**Recurrence (Horowitz-Sahani form).** w(i,j) = w(i,j−1) + pⱼ + qⱼ; **c(i,j) = min over i < k ≤ j of { c(i, k−1) + c(k, j) } + w(i,j)**; r(i,j) = the k that gives the minimum (the root). c(i,i) = 0, w(i,i) = qᵢ.

**Paradigm and why.** DP: every subtree of an optimal tree is optimal for its key range, and the same ranges recur for many roots.



```cpp
// Optimal Binary Search Tree (Horowitz-Sahani formulation, with success p[i] and failure q[i] weights).
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n = 4;
    vector<int> p = {0, 3, 3, 1, 1};         // p[1..n]: successful search weights
    vector<int> q = {2, 3, 1, 1, 1};         // q[0..n]: unsuccessful search weights
    vector<vector<int>> w(n + 2, vector<int>(n + 2, 0)), c = w, r = w;
    for (int i = 0; i <= n; i++) { w[i][i] = q[i]; c[i][i] = 0; r[i][i] = 0; }
    for (int len = 1; len <= n; len++)
        for (int i = 0; i + len <= n; i++) {
            int j = i + len;
            w[i][j] = w[i][j - 1] + p[j] + q[j];          // total weight of keys i+1..j
            int best = INT_MAX, bk = -1;
            for (int k = i + 1; k <= j; k++) {            // try every key as the root
                int cost = c[i][k - 1] + c[k][j];
                if (cost < best) { best = cost; bk = k; }
            }
            c[i][j] = best + w[i][j];
            r[i][j] = bk;
        }
    for (int len = 0; len <= n; len++) {
        printf("len %d:", len);
        for (int i = 0; i + len <= n; i++) printf("  [w=%d c=%d r=%d]", w[i][i + len], c[i][i + len], r[i][i + len]);
        printf("\n");
    }
    printf("COST %d ROOT %d\n", c[0][n], r[0][n]);
}
```



**Instance.** n = 4, p = (3, 3, 1, 1), q = (2, 3, 1, 1, 1). Real output ("len ℓ" lists the ranges (i, i+ℓ)):



| j − i | i=0 | i=1 | i=2 | i=3 | i=4 |
|---|---|---|---|---|---|
| 0 | w=2 c=0 r=0 | w=3 c=0 r=0 | w=1 c=0 r=0 | w=1 c=0 r=0 | w=1 c=0 r=0 |
| 1 | w=8 c=8 r=1 | w=7 c=7 r=2 | w=3 c=3 r=3 | w=3 c=3 r=4 |  |
| 2 | w=12 c=19 r=1 | w=9 c=12 r=2 | w=5 c=8 r=3 |  |  |
| 3 | w=14 c=25 r=2 | w=11 c=19 r=2 |  |  |  |
| 4 | w=16 c=32 r=2 |  |  |  |  |






```text
COST 32 ROOT 2
```



Optimal cost **c(0,4) = 32** with root **a₂**. Reading r: r(0,4) = 2; left range (0,1) has root a₁; right range (2,4) has root r(2,4) = 3, whose right range (3,4) has root a₄:

```text
        a2
       /  \
     a1    a3
             \
              a4
```

Enumerating all 14 binary search trees on 4 keys by code (Catalan number C₄ = 14) confirms that 32 is the minimum. **Complexity:** O(n³) time, O(n²) space (Knuth's optimisation reaches O(n²)).

<div class="exam" markdown="1">
**Exam outline.** Define w, c, r → fill tables by increasing length → read the tree from r → cost → O(n³).
</div>
**Why not greedy?** Choosing the most probable key as root can be suboptimal because it unbalances the subtrees.

## 6.7 Branch and Bound: FIFO, LIFO and LC

**Idea.** Explore the **state-space tree** of partial solutions. For each node compute a **bound** on the best solution reachable below it; **prune** (kill) nodes whose bound cannot beat the best solution found so far. B&B is used for **optimisation** problems (knapsack, TSP). **Analogy:** exploring routes while ignoring any route whose optimistic estimate is already worse than a trip you have found.

| Term | Meaning |
|---|---|
| Live node | generated, children not yet generated |
| E-node | live node currently being expanded |
| Dead node | pruned, infeasible, or fully explored |
| Bounding function | estimate of the best value in the subtree |

**Node-selection strategies.**

| Strategy | Live-node list | Search order | Typical behaviour |
|---|---|---|---|
| **FIFO** | queue | breadth-first | explores level by level; many nodes |
| **LIFO** | stack | depth-first | reaches a first solution quickly, then prunes |
| **LC (least cost)** | priority queue by bound | best-first | usually fewest nodes expanded |



<figure class="fig"><pre class="mermaid" style="width:100%;margin:0 auto">flowchart TD
 S["Put the root in the live-node list"] --> Q{"List empty?"}
 Q -->|yes| Z(["Report the best solution"])
 Q -->|no| P["Take next E-node: FIFO queue, LIFO stack or LC best bound"]
 P --> K{"Bound better than best so far?"}
 K -->|no| X["Kill the node (prune)"]
 X --> Q
 K -->|yes| G["Generate children and update best from complete solutions"]
 G --> A["Add promising children to the list"]
 A --> Q</pre><figcaption><b>Figure 10.</b> Branch and bound: generic loop. The three strategies differ only in how the next live node is chosen.</figcaption></figure>



For a maximisation problem such as knapsack, "least cost" means *largest upper bound* (equivalently, least cost of −profit).

## 6.8 0/1 knapsack by Branch and Bound — Lab 5

**Bounding function.** After deciding items 1..level, the best conceivable profit is the profit so far plus the **fractional-knapsack** fill of the remaining items (a relaxation, so it is an upper bound). Items are sorted by ratio.



```cpp
// Upper bound: profit so far + fractional fill with the remaining items (relaxation).
double upperBound(int level, int profit, int weight) {
    double b = profit; int cap = W - weight;
    for (int i = level; i < (int)items.size() && cap > 0; i++) {
        if (items[i].w <= cap) { cap -= items[i].w; b += items[i].v; }
        else { b += (double)items[i].v * cap / items[i].w; cap = 0; }
    }
    return b;
}

Result solve(const string& mode, bool trace) {
    int n = items.size(), best = 0;
    long long generated = 1, expanded = 0;
    deque<Node> dq;                                           // used as queue (FIFO) or stack (LIFO)
    auto cmp = [](const Node& a, const Node& b) { return a.bound < b.bound; };
    priority_queue<Node, vector<Node>, decltype(cmp)> pq(cmp); // LC: largest bound first
    Node root = {0, 0, 0, upperBound(0, 0, 0)};
    if (mode == "LC") pq.push(root); else dq.push_back(root);
    auto empty = [&]() { return mode == "LC" ? pq.empty() : dq.empty(); };
    while (!empty()) {
        Node cur;
        if (mode == "FIFO") { cur = dq.front(); dq.pop_front(); }
        else if (mode == "LIFO") { cur = dq.back(); dq.pop_back(); }
        else { cur = pq.top(); pq.pop(); }
        if (cur.bound <= best || cur.level == n) continue;    // prune: cannot beat the best known
        expanded++;
        if (trace) printf("%s expand level=%d profit=%d weight=%d bound=%.2f\n", mode.c_str(), cur.level, cur.profit, cur.weight, cur.bound);
        Item it = items[cur.level];
        // child 1: exclude the item
        Node ex = {cur.level + 1, cur.profit, cur.weight, upperBound(cur.level + 1, cur.profit, cur.weight)};
        // child 2: include the item (only if it fits)
        bool canInc = cur.weight + it.w <= W;
        Node in = {cur.level + 1, cur.profit + it.v, cur.weight + it.w, 0};
        if (canInc) {
            in.bound = upperBound(in.level, in.profit, in.weight);
            best = max(best, in.profit);                      // every feasible node is a candidate answer
        }
        best = max(best, ex.profit);
        auto push = [&](const Node& x) {
            generated++;
            if (mode == "LC") pq.push(x); else dq.push_back(x);
        };
        if (mode == "LIFO") {                                  // push exclude first so include is explored first
            push(ex); if (canInc) push(in);
        } else {
            if (canInc) push(in);
            push(ex);
        }
    }
    return {best, generated, expanded};
}
```



**Instance 1.** (w, v) = (4,40), (7,42), (5,25), (3,12); W = 10; best profit 65 (items 1 and 3). Root bound = 40 + 6 × 6 = 76. Real output:



```text
INSTANCE1 W=10
ITEMS (4,40) (7,42) (5,25) (3,12)
ROOT_BOUND 76.00
FIFO best=65 generated=9 expanded=5
LIFO best=65 generated=7 expanded=4
LC best=65 generated=7 expanded=4
LC trace:
LC expand level=0 profit=0 weight=0 bound=76.00
LC expand level=1 profit=40 weight=4 bound=76.00
LC expand level=2 profit=40 weight=4 bound=69.00
LC expand level=3 profit=65 weight=9 bound=69.00
```





<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 360" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="Knapsack LC branch and bound tree"><line x1="105.0" y1="36" x2="45.0" y2="78" stroke="#6b7785" stroke-width="1"/><text x="79.0" y="60.0" font-size="8" fill="#0e8a8a">x1=0</text><line x1="105.0" y1="36" x2="165.0" y2="78" stroke="#6b7785" stroke-width="1"/><text x="139.0" y="60.0" font-size="8" fill="#0e8a8a">x1=1</text><line x1="165.0" y1="104" x2="165.0" y2="146" stroke="#6b7785" stroke-width="1"/><text x="169.0" y="128.0" font-size="8" fill="#0e8a8a">x2=0</text><line x1="165.0" y1="172" x2="125.0" y2="214" stroke="#6b7785" stroke-width="1"/><text x="149.0" y="196.0" font-size="8" fill="#0e8a8a">x3=0</text><line x1="165.0" y1="172" x2="205.0" y2="214" stroke="#6b7785" stroke-width="1"/><text x="189.0" y="196.0" font-size="8" fill="#0e8a8a">x3=1</text><line x1="205.0" y1="240" x2="205.0" y2="282" stroke="#6b7785" stroke-width="1"/><text x="209.0" y="264.0" font-size="8" fill="#0e8a8a">x4=0</text><rect x="70.0" y="10" width="70" height="26" rx="5" fill="#e3f3f3" stroke="#0e8a8a" stroke-width="1.2"/><text x="105.0" y="21.5" font-size="8.5" text-anchor="middle" fill="#1b2430">p=0 w=0</text><text x="105.0" y="30.5" font-size="8.5" text-anchor="middle" fill="#1b2430">ub=76</text><rect x="10.0" y="78" width="70" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="45.0" y="89.5" font-size="8.5" text-anchor="middle" fill="#1b2430">p=0 w=0</text><text x="45.0" y="98.5" font-size="8.5" text-anchor="middle" fill="#1b2430">ub=57</text><rect x="130.0" y="78" width="70" height="26" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="165.0" y="89.5" font-size="8.5" text-anchor="middle" fill="#1b2430">p=40 w=4</text><text x="165.0" y="98.5" font-size="8.5" text-anchor="middle" fill="#1b2430">ub=76</text><rect x="130.0" y="146" width="70" height="26" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="165.0" y="157.5" font-size="8.5" text-anchor="middle" fill="#1b2430">p=40 w=4</text><text x="165.0" y="166.5" font-size="8.5" text-anchor="middle" fill="#1b2430">ub=69</text><rect x="90.0" y="214" width="70" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="125.0" y="225.5" font-size="8.5" text-anchor="middle" fill="#1b2430">p=40 w=4</text><text x="125.0" y="234.5" font-size="8.5" text-anchor="middle" fill="#1b2430">ub=52</text><rect x="170.0" y="214" width="70" height="26" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="205.0" y="225.5" font-size="8.5" text-anchor="middle" fill="#1b2430">p=65 w=9</text><text x="205.0" y="234.5" font-size="8.5" text-anchor="middle" fill="#1b2430">ub=69</text><rect x="170.0" y="282" width="70" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="205.0" y="293.5" font-size="8.5" text-anchor="middle" fill="#1b2430">p=65 w=9</text><text x="205.0" y="302.5" font-size="8.5" text-anchor="middle" fill="#1b2430">ub=65</text></svg><figcaption><b>Figure 11.</b> State-space tree explored by LC branch and bound for instance 1 (7 nodes generated, 4 expanded). Each node: profit p, weight w, upper bound ub; edge label x_i = 1 takes item i. Light red = pruned.</figcaption></figure>



**Comparison of FIFO, LIFO and LC**, including a larger deterministic instance with 14 items (W = 40, best profit 96, full tree 32,767 nodes). Every optimum was checked against dynamic programming, and every count against an independent Python implementation:



| Instance | Strategy | Best profit | Nodes generated | Nodes expanded |
|---|---|---|---|---|
| Instance 1 (n=4, W=10) | FIFO | 65 | 9 | 5 |
| Instance 1 (n=4, W=10) | LIFO | 65 | 7 | 4 |
| Instance 1 (n=4, W=10) | LC | 65 | 7 | 4 |
| Instance 2 (n=14, W=40) | FIFO | 96 | 69 | 38 |
| Instance 2 (n=14, W=40) | LIFO | 96 | 21 | 14 |
| Instance 2 (n=14, W=40) | LC | 96 | 21 | 14 |

Full state-space tree for n=14 has 2¹⁵ − 1 = 32,767 nodes.




**Observations.** All three find the same optimum; they differ in nodes processed. LC and LIFO need far fewer than FIFO on the 14-item instance (21 vs 69 generated) and all are tiny compared with 32,767. Counts depend on the bound and tie-breaking; see the note in the troubleshooting table.

<div class="exam" markdown="1">
**Exam outline (8 marks).** Sort by ratio → bound formula → root bound → state-space tree with bounds (figure) → pruning rule (bound ≤ best) → the three strategies → answer 65. Worst case remains O(2ⁿ).
</div>
**Why not DP/greedy?** DP costs Θ(nW) (large W is a problem); greedy fails for 0/1; B&B has exponential worst case but prunes heavily in practice.

## 6.9 Travelling Salesman Problem by Branch and Bound

**Problem.** Visit each of n cities exactly once and return to the start with minimum total cost.

**Method (reduced cost matrix).** (1) *Reduce* the cost matrix: subtract each row's minimum from the row, then each column's minimum from the column; the total subtracted is a **lower bound** on any tour. (2) For a node that takes edge (i → j): set row i and column j to ∞, forbid the premature return j → start, reduce again; **cost(child) = cost(parent) + reduced[i][j] + new reduction**. (3) Always expand the live node with the smallest lower bound (LC).



```cpp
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
```



**Instance** (5 cities, ∞ on the diagonal):

| from \ to | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | ∞ | 20 | 30 | 10 | 11 |
| 2 | 15 | ∞ | 16 | 4 | 2 |
| 3 | 3 | 5 | ∞ | 2 | 4 |
| 4 | 19 | 6 | 18 | ∞ | 3 |
| 5 | 16 | 4 | 7 | 16 | ∞ |

Real output:



```text
ROOT_LOWER_BOUND 25
node: path 1 2  lower bound 35
node: path 1 3  lower bound 53
node: path 1 4  lower bound 25
node: path 1 5  lower bound 31
node: path 1 4 2  lower bound 28
node: path 1 4 3  lower bound 50
node: path 1 4 5  lower bound 36
node: path 1 4 2 3  lower bound 52
node: path 1 4 2 5  lower bound 28
node: path 1 4 2 5 3  lower bound 28
OPTIMAL_COST 28
TOUR 1 4 2 5 3 1
GENERATED 11 EXPANDED 5
```





<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 636 330" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="TSP branch and bound tree"><line x1="287.3" y1="36" x2="49.0" y2="72" stroke="#6b7785" stroke-width="1"/><line x1="287.3" y1="36" x2="137.0" y2="72" stroke="#6b7785" stroke-width="1"/><line x1="287.3" y1="36" x2="386.3" y2="72" stroke="#6b7785" stroke-width="1"/><line x1="287.3" y1="36" x2="577.0" y2="72" stroke="#6b7785" stroke-width="1"/><line x1="386.3" y1="98" x2="269.0" y2="134" stroke="#6b7785" stroke-width="1"/><line x1="386.3" y1="98" x2="401.0" y2="134" stroke="#6b7785" stroke-width="1"/><line x1="386.3" y1="98" x2="489.0" y2="134" stroke="#6b7785" stroke-width="1"/><line x1="269.0" y1="160" x2="225.0" y2="196" stroke="#6b7785" stroke-width="1"/><line x1="269.0" y1="160" x2="313.0" y2="196" stroke="#6b7785" stroke-width="1"/><line x1="313.0" y1="222" x2="313.0" y2="258" stroke="#6b7785" stroke-width="1"/><rect x="248.3" y="10" width="78" height="26" rx="5" fill="#e3f3f3" stroke="#0e8a8a" stroke-width="1.2"/><text x="287.3" y="21.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1</text><text x="287.3" y="30.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=25</text><rect x="10.0" y="72" width="78" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="49.0" y="83.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→2</text><text x="49.0" y="92.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=35</text><rect x="98.0" y="72" width="78" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="137.0" y="83.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→3</text><text x="137.0" y="92.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=53</text><rect x="347.3" y="72" width="78" height="26" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="386.3" y="83.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→4</text><text x="386.3" y="92.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=25</text><rect x="538.0" y="72" width="78" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="577.0" y="83.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→5</text><text x="577.0" y="92.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=31</text><rect x="230.0" y="134" width="78" height="26" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="269.0" y="145.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→4→2</text><text x="269.0" y="154.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=28</text><rect x="362.0" y="134" width="78" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="401.0" y="145.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→4→3</text><text x="401.0" y="154.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=50</text><rect x="450.0" y="134" width="78" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="489.0" y="145.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→4→5</text><text x="489.0" y="154.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=36</text><rect x="186.0" y="196" width="78" height="26" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="225.0" y="207.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→4→2→3</text><text x="225.0" y="216.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=52</text><rect x="274.0" y="196" width="78" height="26" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="313.0" y="207.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→4→2→5</text><text x="313.0" y="216.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=28</text><rect x="274.0" y="258" width="78" height="26" rx="5" fill="#dff2e6" stroke="#1f7a45" stroke-width="1.2"/><text x="313.0" y="269.5" font-size="8.5" text-anchor="middle" fill="#1b2430">1→4→2→5→3</text><text x="313.0" y="278.5" font-size="8.5" text-anchor="middle" fill="#1b2430">LB=28</text></svg><figcaption><b>Figure 12.</b> TSP state-space tree from the run. Expanded nodes are white, the optimal leaf is green, pruned nodes (bound above 28) are light red.</figcaption></figure>



The root lower bound is **25**; the optimal tour **1 → 4 → 2 → 5 → 3 → 1** costs **28** (edge costs 10 + 6 + 2 + 7 + 3). Brute force over all 24 tours confirms 28. The search generated 11 nodes and expanded 5, versus a full state-space tree of 1 + 4 + 12 + 24 + 24 = 65 nodes.

**Complexity.** Reduction costs O(n²) per node; worst case still O(n!·n²) nodes, but good bounds prune most of the tree. TSP (decision version) is NP-complete.

<div class="exam" markdown="1">
**Exam outline.** Reduce matrix and give lower bound → branching rule with the three steps above → table of nodes with bounds → pick LC node → optimal tour and cost.
</div>

## 6.10 Sum of subset by Branch and Bound (self-study)

**Problem.** Given positive weights w₁..wₙ and a target m, find subsets whose sum is exactly m. Weights are sorted ascending.

**Bounding.** A node (s, k, r) with s = sum chosen, r = sum of the remaining weights is **promising** if s + wₖ ≤ m (adding the next item does not overshoot) and s + r ≥ m (the target is still reachable). The B&B version keeps the live nodes in a **FIFO queue** (breadth-first), while backtracking (section 7.6) uses recursion (depth-first).

Using the same bound, both searches visit the *same set* of nodes: for w = (5, 10, 12, 13, 15, 18), m = 30 the full tree has 127 nodes and both visit **46**, finding the three solutions {5,10,15}, {5,12,13}, {12,18} (checked against brute force). The tree is drawn in section 7.6. The code and output are in section 7.6.


<div class="pb"></div>

# 7. Unit IV: Backtracking

## 7.1 Backtracking: principle, control abstraction, time analysis

**Principle.** Build a solution one component at a time (depth-first search of the state-space tree). After each step test a **bounding (feasibility) function**; if the partial solution cannot be completed, **abandon it and go back** (backtrack) to the previous choice. **Analogy:** solving a maze: at each junction pick a path; at a dead end return to the last junction and try another.



<figure class="fig"><pre class="mermaid" style="width:88%;margin:0 auto">flowchart TD
 S(["Start at level k"]) --> C["Choose next candidate x[k]"]
 C --> B{"Bounding function true?"}
 B -->|no| N{"More candidates?"}
 N -->|yes| C
 N -->|no| U(["Backtrack to level k-1"])
 B -->|yes| F{"Complete solution?"}
 F -->|yes| O["Output the solution"]
 O --> N
 F -->|no| R["Recurse to level k+1"]
 R --> C</pre><figcaption><b>Figure 13.</b> Backtracking: try, check, recurse, undo.</figcaption></figure>



```text
Algorithm Backtrack(k)                       // x[1..k-1] already chosen
    for each value x[k] that is a candidate at level k
        if Bk(x[1..k]) is true               // bounding function: can still succeed?
            if x[1..k] is a complete solution then output it
            if k < n then Backtrack(k + 1)
```

**Time analysis.** Running time = (number of nodes generated) × (time per node). The state-space tree decides the worst case; the bounding function decides the real cost.

| Problem | State-space tree size (no pruning) | Per-node test |
|---|---|---|
| Subset problems (sum of subset, knapsack) | 2ⁿ⁺¹ − 1 | O(1) |
| Permutation problems (n-queens, Hamiltonian) | up to n! leaves | O(n) or O(1) with arrays |
| m-colouring | mⁿ leaves | O(n) |

**Backtracking vs Branch & Bound.**

| | Backtracking | Branch & Bound |
|---|---|---|
| Search order | depth-first (recursion/stack) | any: FIFO, LIFO or best-first |
| Pruning rule | partial solution **infeasible** | bound **cannot beat** the best so far |
| Typical problems | n-queens, colouring, Hamiltonian, sum of subset (find solutions) | knapsack, TSP (optimise) |
| Needs a bound on cost | no | yes |

## 7.2 N-Queen

**Problem.** Place n queens on an n×n board so that no two attack each other (same row, column or diagonal).

**Idea.** Place one queen per row, row by row; for each row try every column, skipping columns and diagonals already attacked; if a row has no safe column, go back. **Analogy:** seating guests with rivalries, undoing a seat when a later guest has nowhere to sit.

**Paradigm and why.** Backtracking: the constraint "no attacks" can be tested on a *partial* placement, so whole subtrees are pruned early. Rows are implicit (one queen per row) which already removes n^n − n! placements.

**Fast test.** Column c is free; queens on the same "/" diagonal share r + c; on the same "\" diagonal share r − c. Three Boolean arrays give O(1) tests.



```cpp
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
```





<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 284 250" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="4-Queens backtracking tree"><line x1="140.0" y1="30" x2="52.0" y2="56" stroke="#6b7785" stroke-width="1"/><text x="100.0" y="46.0" font-size="8" fill="#0e8a8a">c1</text><line x1="52.0" y1="76" x2="30.0" y2="102" stroke="#6b7785" stroke-width="1"/><text x="45.0" y="92.0" font-size="8" fill="#0e8a8a">c3</text><line x1="52.0" y1="76" x2="74.0" y2="102" stroke="#6b7785" stroke-width="1"/><text x="67.0" y="92.0" font-size="8" fill="#0e8a8a">c4</text><line x1="74.0" y1="122" x2="74.0" y2="148" stroke="#6b7785" stroke-width="1"/><text x="78.0" y="138.0" font-size="8" fill="#0e8a8a">c2</text><line x1="140.0" y1="30" x2="118.0" y2="56" stroke="#6b7785" stroke-width="1"/><text x="133.0" y="46.0" font-size="8" fill="#0e8a8a">c2</text><line x1="118.0" y1="76" x2="118.0" y2="102" stroke="#6b7785" stroke-width="1"/><text x="122.0" y="92.0" font-size="8" fill="#0e8a8a">c4</text><line x1="118.0" y1="122" x2="118.0" y2="148" stroke="#6b7785" stroke-width="1"/><text x="122.0" y="138.0" font-size="8" fill="#0e8a8a">c1</text><line x1="118.0" y1="168" x2="118.0" y2="194" stroke="#6b7785" stroke-width="1"/><text x="122.0" y="184.0" font-size="8" fill="#0e8a8a">c3</text><line x1="140.0" y1="30" x2="162.0" y2="56" stroke="#6b7785" stroke-width="1"/><text x="155.0" y="46.0" font-size="8" fill="#0e8a8a">c3</text><line x1="162.0" y1="76" x2="162.0" y2="102" stroke="#6b7785" stroke-width="1"/><text x="166.0" y="92.0" font-size="8" fill="#0e8a8a">c1</text><line x1="162.0" y1="122" x2="162.0" y2="148" stroke="#6b7785" stroke-width="1"/><text x="166.0" y="138.0" font-size="8" fill="#0e8a8a">c4</text><line x1="162.0" y1="168" x2="162.0" y2="194" stroke="#6b7785" stroke-width="1"/><text x="166.0" y="184.0" font-size="8" fill="#0e8a8a">c2</text><line x1="140.0" y1="30" x2="228.0" y2="56" stroke="#6b7785" stroke-width="1"/><text x="188.0" y="46.0" font-size="8" fill="#0e8a8a">c4</text><line x1="228.0" y1="76" x2="206.0" y2="102" stroke="#6b7785" stroke-width="1"/><text x="221.0" y="92.0" font-size="8" fill="#0e8a8a">c1</text><line x1="206.0" y1="122" x2="206.0" y2="148" stroke="#6b7785" stroke-width="1"/><text x="210.0" y="138.0" font-size="8" fill="#0e8a8a">c3</text><line x1="228.0" y1="76" x2="250.0" y2="102" stroke="#6b7785" stroke-width="1"/><text x="243.0" y="92.0" font-size="8" fill="#0e8a8a">c2</text><rect x="120.0" y="10" width="40" height="20" rx="5" fill="#e3f3f3" stroke="#0e8a8a" stroke-width="1.2"/><text x="140.0" y="23.0" font-size="8.5" text-anchor="middle" fill="#1b2430">start</text><rect x="32.0" y="56" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="52.0" y="69.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[1]</text><rect x="10.0" y="102" width="40" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="30.0" y="115.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[1,3]</text><rect x="54.0" y="102" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="74.0" y="115.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[1,4]</text><rect x="54.0" y="148" width="40" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="74.0" y="161.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[1,4,2]</text><rect x="98.0" y="56" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="118.0" y="69.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[2]</text><rect x="98.0" y="102" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="118.0" y="115.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[2,4]</text><rect x="98.0" y="148" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="118.0" y="161.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[2,4,1]</text><rect x="98.0" y="194" width="40" height="20" rx="5" fill="#dff2e6" stroke="#1f7a45" stroke-width="1.2"/><text x="118.0" y="207.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[2,4,1,3]</text><rect x="142.0" y="56" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="162.0" y="69.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[3]</text><rect x="142.0" y="102" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="162.0" y="115.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[3,1]</text><rect x="142.0" y="148" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="162.0" y="161.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[3,1,4]</text><rect x="142.0" y="194" width="40" height="20" rx="5" fill="#dff2e6" stroke="#1f7a45" stroke-width="1.2"/><text x="162.0" y="207.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[3,1,4,2]</text><rect x="208.0" y="56" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="228.0" y="69.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[4]</text><rect x="186.0" y="102" width="40" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="206.0" y="115.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[4,1]</text><rect x="186.0" y="148" width="40" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="206.0" y="161.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[4,1,3]</text><rect x="230.0" y="102" width="40" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="250.0" y="115.0" font-size="8.5" text-anchor="middle" fill="#1b2430">[4,2]</text></svg><figcaption><b>Figure 14.</b> The complete 4-queens search tree (17 nodes). Each label lists chosen columns for rows 1…; red nodes are dead ends, green nodes are solutions.</figcaption></figure>



<div class="figrow">


<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 148" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="4-queens solution 1"><rect x="2" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><text x="56.0" y="27.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text><text x="128.0" y="63.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text><text x="20.0" y="99.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text><text x="92.0" y="135.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text></svg><figcaption><b>Figure 15.</b> 4-queens solution [2,4,1,3].</figcaption></figure>




<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 148" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="4-queens solution 2"><rect x="2" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><text x="92.0" y="27.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text><text x="20.0" y="63.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text><text x="128.0" y="99.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text><text x="56.0" y="135.2" font-size="22.32" text-anchor="middle" fill="#12355b">♛</text></svg><figcaption><b>Figure 16.</b> 4-queens solution [3,1,4,2].</figcaption></figure>




<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 244 244" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="8-queens solution"><rect x="2" y="2" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="2" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="2" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="2" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="2" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="2" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="2" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="2" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="32" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="32" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="32" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="32" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="32" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="32" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="32" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="32" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="62" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="62" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="62" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="62" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="62" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="62" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="62" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="62" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="92" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="92" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="92" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="92" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="92" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="92" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="92" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="92" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="122" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="122" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="122" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="122" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="122" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="122" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="122" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="122" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="152" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="152" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="152" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="152" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="152" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="152" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="152" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="152" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="182" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="182" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="182" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="182" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="182" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="182" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="182" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="182" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="212" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="32" y="212" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="62" y="212" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="92" y="212" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="212" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="152" y="212" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="212" width="30" height="30" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="212" y="212" width="30" height="30" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><text x="17.0" y="23.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text><text x="137.0" y="53.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text><text x="227.0" y="83.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text><text x="167.0" y="113.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text><text x="77.0" y="143.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text><text x="197.0" y="173.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text><text x="47.0" y="203.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text><text x="107.0" y="233.0" font-size="18.6" text-anchor="middle" fill="#12355b">♛</text></svg><figcaption><b>Figure 17.</b> One 8-queens solution [1,5,8,6,3,7,2,4].</figcaption></figure>


</div>

Real output (the program counts every call of `place`):



| n | solutions | nodes visited (backtracking) | n! (permutation search) |
|---|---|---|---|
| 1 | 1 | 2 | 1 |
| 2 | 0 | 3 | 2 |
| 3 | 0 | 6 | 6 |
| 4 | 2 | 17 | 24 |
| 5 | 10 | 54 | 120 |
| 6 | 4 | 153 | 720 |
| 7 | 40 | 552 | 5,040 |
| 8 | 92 | 2,057 | 40,320 |
| 9 | 352 | 8,394 | 362,880 |
| 10 | 724 | 35,539 | 3,628,800 |




The number of solutions (1, 0, 0, 2, 10, 4, 40, 92, 352, 724) agrees with the OEIS sequence A000170 and with an independent bit-mask solver; for n = 8 a brute force over all 40,320 permutations also finds 92. The 92 solutions fall into 12 distinct ones up to rotation and reflection. Backtracking visits **2,057 nodes for n = 8**, compared with 8⁸ = 16,777,216 placements without the row rule and 8! = 40,320 permutations.

**Complexity.** Worst case O(n!) nodes (table above shows growth); each node costs O(1) with the arrays. Space O(n).

<div class="exam" markdown="1">
**Exam outline (8 marks).** Problem and constraint → state-space tree for n = 4 (figure) → safe-position test (columns and diagonals) → pseudocode → trace to the two solutions → complexity.
</div>
<div class="mistake" markdown="1">
**Common mistake.** Forgetting to undo the column and diagonal marks after the recursive call returns (the backtrack step), which hides valid solutions.
</div>
**Why not DP or greedy?** No optimal substructure (we want *all* valid placements); a greedy first-fit placement gets stuck.

## 7.3 Graph colouring (m-colouring)

**Problem.** Colour the vertices with at most m colours so that adjacent vertices differ. The smallest such m is the **chromatic number** χ(G). Deciding whether m colours suffice is NP-complete for m ≥ 3.

**Idea.** Colour vertices 1, 2, …, n in order; try colours 1..m for each vertex and keep a colour only if no already-coloured neighbour has it; backtrack otherwise.



```cpp
bool ok(int v, int c) {                       // can vertex v take colour c?
    for (int u = 0; u < n; u++) if (adj[v][u] && color[u] == c) return false;
    return true;
}

void colorGraph(int v, bool print) {
    nodes++;
    if (v == n) {
        solutions++;
        if (print && solutions <= 3) { printf("COLORING"); for (int c : color) printf(" %d", c); printf("\n"); }
        return;
    }
    for (int c = 1; c <= m; c++)
        if (ok(v, c)) { color[v] = c; colorGraph(v + 1, print); color[v] = 0; }   // try, recurse, undo
}
```





<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 240" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="Graph for colouring"><line x1="69.9" y1="110.1" x2="130.1" y2="49.9" stroke="#9aa5b1" stroke-width="1.3"/><text x="106.4" y="89.4" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3"></text><line x1="74.0" y1="120.0" x2="206.0" y2="120.0" stroke="#9aa5b1" stroke-width="1.3"/><text x="140.0" y="132.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3"></text><line x1="69.9" y1="129.9" x2="130.1" y2="190.1" stroke="#9aa5b1" stroke-width="1.3"/><text x="93.6" y="169.4" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3"></text><line x1="149.9" y1="49.9" x2="210.1" y2="110.1" stroke="#9aa5b1" stroke-width="1.3"/><text x="173.6" y="89.4" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3"></text><line x1="210.1" y1="129.9" x2="149.9" y2="190.1" stroke="#9aa5b1" stroke-width="1.3"/><text x="173.6" y="156.6" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3"></text><line x1="154.0" y1="200.0" x2="246.0" y2="200.0" stroke="#9aa5b1" stroke-width="1.3"/><text x="200.0" y="212.0" font-size="11" font-weight="600" fill="#12355b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3"></text><circle cx="60" cy="120" r="14" fill="#ffd9d4" stroke="#12355b" stroke-width="1.6"/><text x="60" y="124" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">0</text><circle cx="140" cy="40" r="14" fill="#d6e6ff" stroke="#12355b" stroke-width="1.6"/><text x="140" y="44" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">1</text><circle cx="220" cy="120" r="14" fill="#d7f0d9" stroke="#12355b" stroke-width="1.6"/><text x="220" y="124" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">2</text><circle cx="140" cy="200" r="14" fill="#d6e6ff" stroke="#12355b" stroke-width="1.6"/><text x="140" y="204" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">3</text><circle cx="260" cy="200" r="14" fill="#ffd9d4" stroke="#12355b" stroke-width="1.6"/><text x="260" y="204" font-size="12" font-weight="700" text-anchor="middle" fill="#12355b">4</text></svg><figcaption><b>Figure 18.</b> Graph with 5 vertices and edges 0-1, 0-2, 0-3, 1-2, 2-3, 3-4, coloured with 3 colours (colouring [1,2,3,2,1]).</figcaption></figure>





```text
m=1 colourings=0 nodes=2
m=2 colourings=0 nodes=5
COLORING 1 2 3 2 1
COLORING 1 2 3 2 3
COLORING 1 3 2 3 1
m=3 colourings=12 nodes=34
m=4 colourings=144 nodes=233
```



The triangle 0-1-2 forces at least 3 colours, so m = 1 and m = 2 give 0 colourings, **χ(G) = 3**; there are 12 proper 3-colourings and 144 proper 4-colourings (each count confirmed by brute force over all mⁿ assignments). Search nodes: 5, 34 and 233 for m = 2, 3 and 4.

**Complexity.** Worst case O(n·mⁿ): mⁿ leaves, O(n) to test each assignment. The four colour theorem says every planar graph has χ ≤ 4.

<div class="exam" markdown="1">
**Exam outline.** Define m-colouring and χ → promising test → state-space tree (m-ary, depth n) → trace for a small graph → complexity O(n·mⁿ).
</div>
**Why not greedy?** First-fit colouring is fast but may use more than χ(G) colours; only exhaustive search with pruning guarantees the minimum.

## 7.4 Knapsack by backtracking

**Idea.** Depth-first search over include/exclude decisions. **Include** an item only if it fits; **exclude** it only if the fractional upper bound of the remainder can still beat the best profit found (a bounding function, same as section 6.8).



```cpp
void bt(int k, int p, int wt) {
    nodes++;
    best = max(best, p);
    if (k == (int)it.size()) return;
    if (wt + it[k].w <= W) bt(k + 1, p + it[k].v, wt + it[k].w);   // include (if feasible)
    if (bound(k + 1, p, wt) > best) bt(k + 1, p, wt);              // exclude only if it can still beat best
}
```





```text
INSTANCE1 best=65 nodes=4
INSTANCE2 best=96 nodes=14 full_tree=32767
```



The search finds the DP optima (65 and 96) after visiting **4 nodes** (out of 2⁵ − 1 = 31) and **14 nodes** (out of 32,767). It performs the same pruning as LIFO branch and bound; the two techniques differ in vocabulary and bookkeeping more than in power.

## 7.5 Hamiltonian cycle (and path) — Lab 7

**Problem.** A **Hamiltonian path** visits every vertex exactly once; a **Hamiltonian cycle** is such a path whose last vertex is adjacent to the first.

**Idea.** Fix a start (vertex 0 for a cycle, since a cycle can start anywhere). Extend the path with an unused vertex adjacent to the last one; when all n vertices are placed, a path is done and a cycle additionally needs an edge from the last vertex back to the first. Otherwise backtrack.



```cpp
bool extend(int k) {                          // path[0..k-1] is filled
    if (k == n) return wantCycle ? adj[path[n - 1]][path[0]] == 1 : true;   // cycle must close
    for (int v = 0; v < n; v++) {
        if (used[v] || !adj[path[k - 1]][v]) continue;   // must be new and adjacent to the last vertex
        used[v] = true; path[k] = v;
        if (extend(k + 1)) return true;
        used[v] = false;                                  // backtrack
    }
    return false;
}

bool search(bool cycle) {
    wantCycle = cycle;
    path.assign(n, -1);
    // For a cycle start at vertex 0 only; for a path try every start vertex.
    for (int s = 0; s < (cycle ? 1 : n); s++) {
        used.assign(n, false);
        used[s] = true; path[0] = s;
        if (extend(1)) return true;
    }
    return false;
}
```



Test graphs (all edges undirected) and real output:

| Graph | Edges | Expected (from theory) |
|---|---|---|
| G1 | 0-1, 1-2, 2-3, 3-4, 4-0, 0-2 | the 5-cycle gives both |
| G2 | 0-1, 1-2, 2-3, 3-4, 1-3 | path only (vertex 4 is a leaf) |
| G3 | star K₁,₃ | neither |
| G4 | K₄ | both |
| G5 | two triangles joined by bridge 2-3 | path only (the bridge is a cut edge) |



```text
G1(5-cycle+chord) path=1 [0 1 2 3 4 ] cycle=1 [0 1 2 3 4 0]
G2(path with branch) path=1 [0 1 2 3 4 ] cycle=0
G3(star K1,3) path=0 cycle=0
G4(K4) path=1 [0 1 2 3 ] cycle=1 [0 1 2 3 0]
G5(two triangles joined by a bridge) path=1 [0 1 2 3 4 5 ] cycle=0
```




All five results equal an exhaustive check of every vertex permutation. **Complexity:** O(n!) worst case (O((n−1)!) for a cycle since the start is fixed); no polynomial algorithm is known because Hamiltonian cycle is **NP-complete**.

<div class="exam" markdown="1">
**Exam outline.** Definitions → algorithm `NextVertex` (must be new, adjacent to previous, and for the last vertex adjacent to the first) → trace → complexity → NP-completeness.
</div>
**Why not DP?** A DP over subsets (Held-Karp) exists with O(2ⁿ·n²) time, better than n! but still exponential; backtracking is the syllabus method and needs only O(n) memory.

## 7.6 Sum of subset

**Problem.** Find all subsets of {w₁..wₙ} (positive, sorted ascending) with sum m. Solution vector x ∈ {0,1}ⁿ.

**Bounding function.** At node (s, k, r) (s = sum so far, r = sum of wₖ..wₙ): include wₖ only if **s + wₖ ≤ m**; exclude wₖ only if **s + r − wₖ ≥ m** (target still reachable).



```cpp
// s = sum chosen so far, k = next item index, r = sum of weights w[k..n-1]
void sumOfSub(int s, int k, int r, vector<int>& x) {
    nodesBT++;
    int n = w.size();
    if (s == m) {                                         // solution found
        printf("SOLUTION");
        for (int i = 0; i < k; i++) if (x[i]) printf(" %d", w[i]);
        printf("\n");
        return;
    }
    if (k == n) return;
    if (s + w[k] <= m) {                                  // bound 1: including item k does not overshoot
        x[k] = 1;
        sumOfSub(s + w[k], k + 1, r - w[k], x);
    }
    if (s + r - w[k] >= m) {                              // bound 2: without item k, target is still reachable
        x[k] = 0;
        sumOfSub(s, k + 1, r - w[k], x);
    }
}
```



For w = (5, 10, 12, 13, 15, 18), m = 30, real output:



```text
SOLUTION 5 10 15
SOLUTION 5 12 13
SOLUTION 12 18
BACKTRACK_NODES 46 FULL_TREE_NODES 127
BNB_FIFO_NODES 46 SOLUTIONS 3
```





<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 853 370" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="Sum of subsets state-space tree"><line x1="382.7" y1="30" x2="188.2" y2="60" stroke="#6b7785" stroke-width="1"/><text x="289.4" y="48.0" font-size="8" fill="#0e8a8a">+5</text><line x1="188.2" y1="80" x2="74.9" y2="110" stroke="#6b7785" stroke-width="1"/><text x="135.5" y="98.0" font-size="8" fill="#0e8a8a">+10</text><line x1="74.9" y1="130" x2="32.0" y2="160" stroke="#6b7785" stroke-width="1"/><text x="57.4" y="148.0" font-size="8" fill="#0e8a8a">+12</text><line x1="32.0" y1="180" x2="32.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="36.0" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="32.0" y1="230" x2="32.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="36.0" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="74.9" y1="130" x2="117.8" y2="160" stroke="#6b7785" stroke-width="1"/><text x="100.3" y="148.0" font-size="8" fill="#0e8a8a">skip</text><line x1="117.8" y1="180" x2="81.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="103.4" y="198.0" font-size="8" fill="#0e8a8a">+13</text><line x1="81.0" y1="230" x2="81.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="85.0" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="117.8" y1="180" x2="154.5" y2="210" stroke="#6b7785" stroke-width="1"/><text x="140.1" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="154.5" y1="230" x2="130.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="146.2" y="248.0" font-size="8" fill="#0e8a8a">+15</text><line x1="154.5" y1="230" x2="179.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="170.8" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="188.2" y1="80" x2="301.5" y2="110" stroke="#6b7785" stroke-width="1"/><text x="248.8" y="98.0" font-size="8" fill="#0e8a8a">skip</text><line x1="301.5" y1="130" x2="252.5" y2="160" stroke="#6b7785" stroke-width="1"/><text x="281.0" y="148.0" font-size="8" fill="#0e8a8a">+12</text><line x1="252.5" y1="180" x2="228.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="244.2" y="198.0" font-size="8" fill="#0e8a8a">+13</text><line x1="252.5" y1="180" x2="277.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="268.8" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="277.0" y1="230" x2="277.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="281.0" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="301.5" y1="130" x2="350.5" y2="160" stroke="#6b7785" stroke-width="1"/><text x="330.0" y="148.0" font-size="8" fill="#0e8a8a">skip</text><line x1="350.5" y1="180" x2="326.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="342.2" y="198.0" font-size="8" fill="#0e8a8a">+13</text><line x1="326.0" y1="230" x2="326.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="330.0" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="350.5" y1="180" x2="375.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="366.8" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="375.0" y1="230" x2="375.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="379.0" y="248.0" font-size="8" fill="#0e8a8a">+15</text><line x1="382.7" y1="30" x2="577.1" y2="60" stroke="#6b7785" stroke-width="1"/><text x="483.9" y="48.0" font-size="8" fill="#0e8a8a">skip</text><line x1="577.1" y1="80" x2="460.8" y2="110" stroke="#6b7785" stroke-width="1"/><text x="522.9" y="98.0" font-size="8" fill="#0e8a8a">+10</text><line x1="460.8" y1="130" x2="424.0" y2="160" stroke="#6b7785" stroke-width="1"/><text x="446.4" y="148.0" font-size="8" fill="#0e8a8a">+12</text><line x1="424.0" y1="180" x2="424.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="428.0" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="424.0" y1="230" x2="424.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="428.0" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="460.8" y1="130" x2="497.5" y2="160" stroke="#6b7785" stroke-width="1"/><text x="483.1" y="148.0" font-size="8" fill="#0e8a8a">skip</text><line x1="497.5" y1="180" x2="473.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="489.2" y="198.0" font-size="8" fill="#0e8a8a">+13</text><line x1="473.0" y1="230" x2="473.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="477.0" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="497.5" y1="180" x2="522.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="513.8" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="522.0" y1="230" x2="522.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="526.0" y="248.0" font-size="8" fill="#0e8a8a">+15</text><line x1="577.1" y1="80" x2="693.5" y2="110" stroke="#6b7785" stroke-width="1"/><text x="639.3" y="98.0" font-size="8" fill="#0e8a8a">skip</text><line x1="693.5" y1="130" x2="607.8" y2="160" stroke="#6b7785" stroke-width="1"/><text x="654.6" y="148.0" font-size="8" fill="#0e8a8a">+12</text><line x1="607.8" y1="180" x2="571.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="593.4" y="198.0" font-size="8" fill="#0e8a8a">+13</text><line x1="571.0" y1="230" x2="571.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="575.0" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="607.8" y1="180" x2="644.5" y2="210" stroke="#6b7785" stroke-width="1"/><text x="630.1" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="644.5" y1="230" x2="620.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="636.2" y="248.0" font-size="8" fill="#0e8a8a">+15</text><line x1="644.5" y1="230" x2="669.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="660.8" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="669.0" y1="280" x2="669.0" y2="310" stroke="#6b7785" stroke-width="1"/><text x="673.0" y="298.0" font-size="8" fill="#0e8a8a">+18</text><line x1="693.5" y1="130" x2="779.2" y2="160" stroke="#6b7785" stroke-width="1"/><text x="740.4" y="148.0" font-size="8" fill="#0e8a8a">skip</text><line x1="779.2" y1="180" x2="742.5" y2="210" stroke="#6b7785" stroke-width="1"/><text x="764.9" y="198.0" font-size="8" fill="#0e8a8a">+13</text><line x1="742.5" y1="230" x2="718.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="734.2" y="248.0" font-size="8" fill="#0e8a8a">+15</text><line x1="742.5" y1="230" x2="767.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="758.8" y="248.0" font-size="8" fill="#0e8a8a">skip</text><line x1="779.2" y1="180" x2="816.0" y2="210" stroke="#6b7785" stroke-width="1"/><text x="801.6" y="198.0" font-size="8" fill="#0e8a8a">skip</text><line x1="816.0" y1="230" x2="816.0" y2="260" stroke="#6b7785" stroke-width="1"/><text x="820.0" y="248.0" font-size="8" fill="#0e8a8a">+15</text><rect x="360.7" y="10" width="44" height="20" rx="5" fill="#e3f3f3" stroke="#0e8a8a" stroke-width="1.2"/><text x="382.7" y="23.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=0</text><rect x="166.2" y="60" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="188.2" y="73.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=5</text><rect x="52.9" y="110" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="74.9" y="123.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=15</text><rect x="10.0" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="32.0" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=27</text><rect x="10.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="32.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=27</text><rect x="10.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="32.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=27</text><rect x="95.8" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="117.8" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=15</text><rect x="59.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="81.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=28</text><rect x="59.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="81.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=28</text><rect x="132.5" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="154.5" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=15</text><rect x="108.0" y="260" width="44" height="20" rx="5" fill="#dff2e6" stroke="#1f7a45" stroke-width="1.2"/><text x="130.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=30</text><rect x="157.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="179.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=15</text><rect x="279.5" y="110" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="301.5" y="123.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=5</text><rect x="230.5" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="252.5" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=17</text><rect x="206.0" y="210" width="44" height="20" rx="5" fill="#dff2e6" stroke="#1f7a45" stroke-width="1.2"/><text x="228.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=30</text><rect x="255.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="277.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=17</text><rect x="255.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="277.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=17</text><rect x="328.5" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="350.5" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=5</text><rect x="304.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="326.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=18</text><rect x="304.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="326.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=18</text><rect x="353.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="375.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=5</text><rect x="353.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="375.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=20</text><rect x="555.1" y="60" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="577.1" y="73.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=0</text><rect x="438.8" y="110" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="460.8" y="123.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=10</text><rect x="402.0" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="424.0" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=22</text><rect x="402.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="424.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=22</text><rect x="402.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="424.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=22</text><rect x="475.5" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="497.5" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=10</text><rect x="451.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="473.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=23</text><rect x="451.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="473.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=23</text><rect x="500.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="522.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=10</text><rect x="500.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="522.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=25</text><rect x="671.5" y="110" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="693.5" y="123.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=0</text><rect x="585.8" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="607.8" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=12</text><rect x="549.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="571.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=25</text><rect x="549.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="571.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=25</text><rect x="622.5" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="644.5" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=12</text><rect x="598.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="620.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=27</text><rect x="647.0" y="260" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="669.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=12</text><rect x="647.0" y="310" width="44" height="20" rx="5" fill="#dff2e6" stroke="#1f7a45" stroke-width="1.2"/><text x="669.0" y="323.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=30</text><rect x="757.2" y="160" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="779.2" y="173.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=0</text><rect x="720.5" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="742.5" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=13</text><rect x="696.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="718.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=28</text><rect x="745.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="767.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=13</text><rect x="794.0" y="210" width="44" height="20" rx="5" fill="#ffffff" stroke="#12355b" stroke-width="1.2"/><text x="816.0" y="223.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=0</text><rect x="794.0" y="260" width="44" height="20" rx="5" fill="#fbe4e1" stroke="#b8322a" stroke-width="1.2"/><text x="816.0" y="273.0" font-size="8.5" text-anchor="middle" fill="#1b2430">s=15</text></svg><figcaption><b>Figure 19.</b> State-space tree of the sum-of-subset search (46 nodes). Edge &quot;+w&quot; includes weight w, &quot;skip&quot; excludes it; green nodes have s = 30, red nodes are dead ends.</figcaption></figure>



Solutions: {5,10,15}, {5,12,13}, {12,18} (equal to brute force). Only **46 of 127** nodes are generated. **Complexity:** O(2ⁿ) worst case, with bounding the work is usually far smaller.

<div class="exam" markdown="1">
**Exam outline.** Solution vector → bounding function (both inequalities, why r matters) → state-space tree → solutions → 2ⁿ worst case.
</div>

## 7.7 Knight's tour (self-study) — Lab 6

**Problem.** A knight must visit every square of an N×N board exactly once. A *closed* tour also returns to the start by one more knight move.

**Idea.** From the current square try each of the ≤ 8 knight moves; mark the square with the move number; if the knight gets stuck before N² moves, undo the last move and try the next one.

**Warnsdorff's rule (1823).** Order the candidate moves by the number of onward moves the target square has, fewest first. As a *move-ordering heuristic* it makes the first branch almost always succeed, but it is still backtracking: the search can undo moves if it ever fails.



```cpp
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
```



Real results (start at the corner (0,0); "fixed move order" tries the 8 moves in a constant order):



| Board | Ordering | Tour found | Nodes visited |
|---|---|---|---|
| 4×4 | fixed move order | no | 2,223 |
| 5×5 | fixed move order | yes | 8,840 |
| 6×6 | Warnsdorff | yes | 36 |
| 8×8 | Warnsdorff | yes | 64 |
| 8×8 | fixed move order | yes | 8,250,733 |

The 8×8 Warnsdorff tour is open (last square is NOT a knight move from the first) — checked by code.




<div class="figrow">


<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 204 204" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="5x5 knight tour"><rect x="2" y="2" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="42" y="2" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="82" y="2" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="2" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="162" y="2" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="42" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="42" y="42" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="82" y="42" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="42" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="162" y="42" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="82" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="42" y="82" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="82" y="82" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="82" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="162" y="82" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="122" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="42" y="122" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="82" y="122" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="122" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="162" y="122" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="162" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="42" y="162" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="82" y="162" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="122" y="162" width="40" height="40" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="162" y="162" width="40" height="40" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><polyline points="22.0,22.0 62.0,102.0 102.0,182.0 182.0,142.0 142.0,62.0 62.0,22.0 102.0,102.0 22.0,142.0 62.0,62.0 142.0,22.0 182.0,102.0 142.0,182.0 62.0,142.0 22.0,62.0 102.0,22.0 182.0,62.0 142.0,142.0 62.0,182.0 22.0,102.0 102.0,62.0 182.0,22.0 142.0,102.0 182.0,182.0 102.0,142.0 22.0,182.0" fill="none" stroke="#0e8a8a" stroke-width="1.4" opacity="0.8"/><circle cx="22.0" cy="22.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="22.0" y="26.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">1</text><circle cx="62.0" cy="22.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="62.0" y="26.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">6</text><circle cx="102.0" cy="22.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="102.0" y="26.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">15</text><circle cx="142.0" cy="22.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="142.0" y="26.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">10</text><circle cx="182.0" cy="22.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="182.0" y="26.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">21</text><circle cx="22.0" cy="62.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="22.0" y="66.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">14</text><circle cx="62.0" cy="62.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="62.0" y="66.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">9</text><circle cx="102.0" cy="62.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="102.0" y="66.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">20</text><circle cx="142.0" cy="62.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="142.0" y="66.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">5</text><circle cx="182.0" cy="62.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="182.0" y="66.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">16</text><circle cx="22.0" cy="102.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="22.0" y="106.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">19</text><circle cx="62.0" cy="102.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="62.0" y="106.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">2</text><circle cx="102.0" cy="102.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="102.0" y="106.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">7</text><circle cx="142.0" cy="102.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="142.0" y="106.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">22</text><circle cx="182.0" cy="102.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="182.0" y="106.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">11</text><circle cx="22.0" cy="142.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="22.0" y="146.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">8</text><circle cx="62.0" cy="142.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="62.0" y="146.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">13</text><circle cx="102.0" cy="142.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="102.0" y="146.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">24</text><circle cx="142.0" cy="142.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="142.0" y="146.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">17</text><circle cx="182.0" cy="142.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="182.0" y="146.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">4</text><circle cx="22.0" cy="182.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="22.0" y="186.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">25</text><circle cx="62.0" cy="182.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="62.0" y="186.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">18</text><circle cx="102.0" cy="182.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="102.0" y="186.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">3</text><circle cx="142.0" cy="182.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="142.0" y="186.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">12</text><circle cx="182.0" cy="182.0" r="10.8" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="182.0" y="186.0" font-size="12.0" text-anchor="middle" fill="#12355b" font-weight="600">23</text></svg><figcaption><b>Figure 20.</b> 5×5 tour from plain backtracking.</figcaption></figure>




<figure class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 292 292" font-family="Fira Sans, Inter, sans-serif" role="img" aria-label="8x8 knight tour"><rect x="2" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="2" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="2" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="38" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="38" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="74" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="74" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="110" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="110" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="146" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="146" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="146" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="146" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="146" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="146" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="146" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="146" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="182" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="182" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="182" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="182" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="182" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="182" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="182" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="182" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="218" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="218" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="218" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="218" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="218" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="218" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="218" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="218" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="2" y="254" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="38" y="254" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="74" y="254" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="110" y="254" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="146" y="254" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="182" y="254" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><rect x="218" y="254" width="36" height="36" fill="#ffffff" stroke="#b9c3cd" stroke-width="0.8"/><rect x="254" y="254" width="36" height="36" fill="#e9eef3" stroke="#b9c3cd" stroke-width="0.8"/><polyline points="20.0,20.0 56.0,92.0 92.0,20.0 20.0,56.0 56.0,128.0 20.0,200.0 56.0,272.0 128.0,236.0 200.0,272.0 272.0,236.0 236.0,164.0 272.0,92.0 236.0,20.0 164.0,56.0 236.0,92.0 272.0,20.0 200.0,56.0 128.0,20.0 56.0,56.0 20.0,128.0 56.0,200.0 20.0,272.0 92.0,236.0 164.0,272.0 236.0,236.0 272.0,164.0 200.0,200.0 236.0,272.0 272.0,200.0 236.0,128.0 272.0,56.0 200.0,20.0 128.0,56.0 56.0,20.0 92.0,92.0 164.0,128.0 92.0,164.0 164.0,200.0 128.0,272.0 56.0,236.0 20.0,164.0 92.0,200.0 20.0,236.0 92.0,272.0 164.0,236.0 128.0,164.0 200.0,128.0 128.0,92.0 164.0,20.0 236.0,56.0 272.0,128.0 200.0,92.0 128.0,128.0 200.0,164.0 164.0,92.0 92.0,56.0 20.0,92.0 56.0,164.0 128.0,200.0 92.0,128.0 164.0,164.0 200.0,236.0 272.0,272.0 236.0,200.0" fill="none" stroke="#0e8a8a" stroke-width="1.4" opacity="0.8"/><circle cx="20.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">1</text><circle cx="56.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">34</text><circle cx="92.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">3</text><circle cx="128.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">18</text><circle cx="164.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">49</text><circle cx="200.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">32</text><circle cx="236.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">13</text><circle cx="272.0" cy="20.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="23.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">16</text><circle cx="20.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">4</text><circle cx="56.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">19</text><circle cx="92.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">56</text><circle cx="128.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">33</text><circle cx="164.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">14</text><circle cx="200.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">17</text><circle cx="236.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">50</text><circle cx="272.0" cy="56.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="59.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">31</text><circle cx="20.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">57</text><circle cx="56.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">2</text><circle cx="92.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">35</text><circle cx="128.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">48</text><circle cx="164.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">55</text><circle cx="200.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">52</text><circle cx="236.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">15</text><circle cx="272.0" cy="92.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="95.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">12</text><circle cx="20.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">20</text><circle cx="56.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">5</text><circle cx="92.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">60</text><circle cx="128.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">53</text><circle cx="164.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">36</text><circle cx="200.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">47</text><circle cx="236.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">30</text><circle cx="272.0" cy="128.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="131.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">51</text><circle cx="20.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">41</text><circle cx="56.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">58</text><circle cx="92.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">37</text><circle cx="128.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">46</text><circle cx="164.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">61</text><circle cx="200.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">54</text><circle cx="236.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">11</text><circle cx="272.0" cy="164.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="167.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">26</text><circle cx="20.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">6</text><circle cx="56.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">21</text><circle cx="92.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">42</text><circle cx="128.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">59</text><circle cx="164.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">38</text><circle cx="200.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">27</text><circle cx="236.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">64</text><circle cx="272.0" cy="200.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="203.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">29</text><circle cx="20.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">43</text><circle cx="56.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">40</text><circle cx="92.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">23</text><circle cx="128.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">8</text><circle cx="164.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">45</text><circle cx="200.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">62</text><circle cx="236.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">25</text><circle cx="272.0" cy="236.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="239.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">10</text><circle cx="20.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="20.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">22</text><circle cx="56.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="56.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">7</text><circle cx="92.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="92.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">44</text><circle cx="128.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="128.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">39</text><circle cx="164.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="164.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">24</text><circle cx="200.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="200.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">9</text><circle cx="236.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="236.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">28</text><circle cx="272.0" cy="272.0" r="9.7" fill="#fff" stroke="#12355b" stroke-width="0.9"/><text x="272.0" y="275.6" font-size="10.8" text-anchor="middle" fill="#12355b" font-weight="600">63</text></svg><figcaption><b>Figure 21.</b> 8×8 tour from Warnsdorff-ordered backtracking (path drawn from move 1 to 64).</figcaption></figure>


</div>

The 4×4 board has **no** tour (exhaustive search: 2,223 nodes, nothing found). On 8×8, Warnsdorff ordering needs only the 64 placements, while the fixed order needs **8,250,733** nodes. Each printed board was checked by code: every number 1…N² appears once and consecutive numbers are a knight move apart.

<div class="note" markdown="1">
Board facts (Knight's tour article): an N×N board has an open tour for N = 1 and N ≥ 5; a closed tour exists only for even N ≥ 6. The square colouring argument explains why odd boards have no closed tour.
</div>

**Complexity.** Worst case O(8^(N²)); with Warnsdorff ordering the observed work is close to N². Space O(N²).


<div class="pb"></div>

# 8. Lab guide: seven assignments

Each lab lists the aim, the input/output specification, the approach (section where it is explained), test cases from the real runs, and viva questions.

## Lab 1: Multiply two 15+ digit numbers (Karatsuba)

| Item | Detail |
|---|---|
| Input | two non-negative decimal integers as strings (15+ digits each) |
| Output | their exact product as a string |
| Approach | section 5.4; digits stored in a vector, helper functions `add`, `sub`, `shiftBy`, `trim` |
| Edge cases | different lengths; carries making a sum one digit longer; all 9s; powers of ten; single digit |

Test cases (program output, each compared with Python's exact integer product):



| a | b | digits | Karatsuba digit-mults | Schoolbook digit-mults |
|---|---|---|---|---|
| `1234` | `5678` | 4 | 17 | 16 |
| `123456789012345` | `987654321098765` | 15 | 145 | 225 |
| `123456789012345678` | `987654321098765432` | 18 | 179 | 324 |
| `99999999999999999999` | `99999999999999999999` | 20 | 323 | 400 |
| `1000000000000000` | `1000000000000000` | 16 | 31 | 256 |




**Viva.** (1) Why does Karatsuba need only 3 multiplications? (2) Write and solve its recurrence. (3) Why can (a₀+a₁) have one more digit than the halves? (4) When is schoolbook faster? (5) What is the space complexity?



```cpp
// LAB 1: multiply large integers with Karatsuba (decimal digits, little-endian vectors).
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> Big;               // digit i = coefficient of 10^i
long long digitMults = 0;              // counts single-digit multiplications

Big trim(Big a) { while (a.size() > 1 && a.back() == 0) a.pop_back(); return a; }
Big fromString(const string& s) { Big r; for (int i = (int)s.size() - 1; i >= 0; i--) r.push_back(s[i] - '0'); return trim(r); }
string toString(const Big& a) { string s; for (int i = (int)a.size() - 1; i >= 0; i--) s += char('0' + a[i]); return s; }

Big add(const Big& a, const Big& b) {
    Big r; int c = 0;
    for (size_t i = 0; i < max(a.size(), b.size()) || c; i++) {
        int s = c + (i < a.size() ? a[i] : 0) + (i < b.size() ? b[i] : 0);
        r.push_back(s % 10); c = s / 10;
    }
    return trim(r);
}
Big sub(const Big& a, const Big& b) {  // requires a >= b
    Big r = a; int br = 0;
    for (size_t i = 0; i < r.size(); i++) {
        int d = r[i] - br - (i < b.size() ? b[i] : 0);
        if (d < 0) { d += 10; br = 1; } else br = 0;
        r[i] = d;
    }
    return trim(r);
}
Big shiftBy(const Big& a, int k) {     // multiply by 10^k
    if (a.size() == 1 && a[0] == 0) return a;
    Big r(k, 0); r.insert(r.end(), a.begin(), a.end()); return r;
}

Big karatsuba(Big a, Big b) {
    size_t n = max(a.size(), b.size());
    if (n == 1) {                      // base case: one digit times one digit
        digitMults++;
        int p = a[0] * b[0];
        return trim(Big{p % 10, p / 10});
    }
    a.resize(n, 0); b.resize(n, 0);
    size_t m = n / 2;                  // low part has m digits
    Big a0 = trim(Big(a.begin(), a.begin() + m)), a1 = trim(Big(a.begin() + m, a.end()));
    Big b0 = trim(Big(b.begin(), b.begin() + m)), b1 = trim(Big(b.begin() + m, b.end()));
    Big z0 = karatsuba(a0, b0);                          // low  x low
    Big z2 = karatsuba(a1, b1);                          // high x high
    Big z1 = karatsuba(add(a0, a1), add(b0, b1));        // (a0+a1)(b0+b1)
    Big mid = sub(sub(z1, z2), z0);                      // a0*b1 + a1*b0
    return add(add(z0, shiftBy(mid, (int)m)), shiftBy(z2, 2 * (int)m));
}

int main() {
    vector<pair<string, string>> tests = {
        {"1234", "5678"},
        {"123456789012345", "987654321098765"},
        {"123456789012345678", "987654321098765432"},
        {"99999999999999999999", "99999999999999999999"},
        {"1000000000000000", "1000000000000000"}};
    for (auto& t : tests) {
        digitMults = 0;
        Big r = karatsuba(fromString(t.first), fromString(t.second));
        long long school = (long long)t.first.size() * t.second.size();
        printf("%s x %s = %s | digit_mults=%lld schoolbook=%lld\n", t.first.c_str(), t.second.c_str(),
               toString(r).c_str(), digitMults, school);
    }
}
```



## Lab 2: Job sequencing with deadlines

| Item | Detail |
|---|---|
| Input | n jobs (id, deadline, profit) |
| Output | scheduled jobs, slot of each, total profit |
| Approach | section 5.8 |
| Test cases | Examples A, B and the 7-job lab instance: profits **127, 40, 190** (each equals brute force) |

**Viva.** (1) Why sort by profit? (2) Why choose the *latest* free slot? (3) Time complexity and how to improve it? (4) What if jobs have different durations? (5) Is the greedy solution unique?

## Lab 3: Dijkstra on a dungeon graph

| Item | Detail |
|---|---|
| Input | 16 rooms, 20 corridors with positive costs, source room 0 |
| Output | shortest cost to each room, −1 if unreachable; the path to a chosen room |
| Approach | section 5.9 |

Corridors (room–room: cost): 0-1:4, 0-2:2, 1-2:1, 1-3:5, 2-4:8, 3-4:2, 3-5:6, 4-6:3, 5-7:1, 6-7:4, 6-8:7, 7-9:2, 8-10:3, 9-10:5, 9-11:6, 10-12:2, 11-12:1, 12-13:4, 11-13:9, 14-15:3. Expected output (from the run, confirmed by Bellman-Ford):



| Room | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dist | 0 | 3 | 2 | 8 | 10 | 14 | 13 | 15 | 20 | 17 | 22 | 23 | 24 | 28 | -1 | -1 |




**Viva.** (1) Why does Dijkstra fail with negative weights? (2) Heap vs array implementation? (3) How do you recover the path? (4) Why are rooms 14 and 15 reported −1? (5) What changes for a directed graph?

## Lab 4: Floyd-Warshall (phone lines between cities)

| Item | Detail |
|---|---|
| Input | n cities and the cost of each direct line (∞ if none) |
| Output | cheapest cost between every ordered pair; a route for any pair |
| Approach | section 6.3 |

6-city instance: 0→1:10, 0→2:15, 1→3:12, 1→4:15, 2→4:10, 3→5:1, 3→4:2, 4→5:5, 5→0:3, 2→0:6. All-pairs result (equals networkx Dijkstra from every source); route 0→5 = 0, 1, 3, 5 (cost 23):



| from \ to | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 10 | 15 | 22 | 24 | 23 |
| 1 | 16 | 0 | 31 | 12 | 14 | 13 |
| 2 | 6 | 16 | 0 | 28 | 10 | 15 |
| 3 | 4 | 14 | 19 | 0 | 2 | 1 |
| 4 | 8 | 18 | 23 | 30 | 0 | 5 |
| 5 | 3 | 13 | 18 | 25 | 27 | 0 |




**Viva.** (1) State the recurrence. (2) Why must k be the outer loop? (3) How to detect a negative cycle? (4) How to print the actual path? (5) Θ(V³) vs V Dijkstra runs?



```cpp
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
```



## Lab 5: 0/1 knapsack by Branch and Bound (compare strategies)

| Item | Detail |
|---|---|
| Input | n, capacity, weights, profits |
| Output | best profit and the number of nodes generated/expanded by each strategy (assignment asks for any two; the program does FIFO, LIFO and LC) |
| Approach | section 6.8 |
| Test cases | instance 1 (n=4, W=10 → 65), instance 2 (n=14, W=40 → 96) |



| Instance | Strategy | Best profit | Nodes generated | Nodes expanded |
|---|---|---|---|---|
| Instance 1 (n=4, W=10) | FIFO | 65 | 9 | 5 |
| Instance 1 (n=4, W=10) | LIFO | 65 | 7 | 4 |
| Instance 1 (n=4, W=10) | LC | 65 | 7 | 4 |
| Instance 2 (n=14, W=40) | FIFO | 96 | 69 | 38 |
| Instance 2 (n=14, W=40) | LIFO | 96 | 21 | 14 |
| Instance 2 (n=14, W=40) | LC | 96 | 21 | 14 |

Full state-space tree for n=14 has 2¹⁵ − 1 = 32,767 nodes.




**Viva.** (1) What is the bounding function and why is it valid? (2) Why sort by ratio? (3) Why does LC usually expand fewer nodes? (4) What is the worst-case complexity? (5) How does B&B differ from backtracking?

## Lab 6: Knight's tour

| Item | Detail |
|---|---|
| Input | board size N (start corner) |
| Output | the board with move numbers, or "no tour" |
| Approach | section 7.7 |
| Test cases | N=4 → no tour; N=5 → tour; N=6, 8 → tour with Warnsdorff ordering |



| Board | Ordering | Tour found | Nodes visited |
|---|---|---|---|
| 4×4 | fixed move order | no | 2,223 |
| 5×5 | fixed move order | yes | 8,840 |
| 6×6 | Warnsdorff | yes | 36 |
| 8×8 | Warnsdorff | yes | 64 |
| 8×8 | fixed move order | yes | 8,250,733 |

The 8×8 Warnsdorff tour is open (last square is NOT a knight move from the first) — checked by code.




**Viva.** (1) What is the state-space tree? (2) What does Warnsdorff's rule do and is it exact? (3) Why does the 4×4 board fail? (4) Open vs closed tour? (5) Why can odd boards have no closed tour?

## Lab 7: Hamiltonian path and cycle detection

| Item | Detail |
|---|---|
| Input | undirected graph (n vertices, edge list) |
| Output | a Hamiltonian path if one exists; whether a Hamiltonian cycle exists, and the cycle |
| Approach | section 7.5 |
| Test cases | graphs G1-G5 of section 7.5 (results verified by exhaustive permutation check) |

**Viva.** (1) Difference between path and cycle? (2) Why fix vertex 0 as the start for a cycle? (3) Why is the problem NP-complete? (4) Complexity? (5) How would you speed it up (Held-Karp, degree pruning)?

<div class="pb"></div>

# 9. Revision

## 9.1 Summary table

| Algorithm | Paradigm | Time | Space | When to use |
|---|---|---|---|---|
| Binary search | D&C | Θ(log n) | O(1) | search a sorted array |
| Quick sort | D&C | avg Θ(n log n), worst Θ(n²) | O(log n) | fast in-memory sort |
| Merge sort | D&C | Θ(n log n) | O(n) | stable sort, linked lists |
| Karatsuba | D&C | Θ(n^1.585) | O(n) | very large integers |
| Fractional knapsack | Greedy | Θ(n log n) | O(1) | divisible items |
| Job sequencing | Greedy | O(n²) (O(n log n) with union-find) | O(n) | unit jobs with deadlines |
| Dijkstra | Greedy | O((V+E) log V) | O(V) | single source, non-negative weights |
| Prim / Kruskal | Greedy | O(E log V) | O(V) | minimum spanning tree |
| Bellman-Ford | DP | O(VE) | O(V) | negative edges, cycle detection |
| Floyd-Warshall | DP | Θ(V³) | Θ(V²) | all pairs, dense graphs |
| Binomial coefficient | DP | Θ(nk) | Θ(k) | counting combinations |
| 0/1 knapsack | DP | Θ(nW) | Θ(nW) or Θ(W) | integer weights, moderate W |
| OBST | DP | O(n³) | O(n²) | static search structure |
| Knapsack, TSP | Branch & Bound | O(2ⁿ), O(n!·n²) worst | live-node list | optimisation with a good bound |
| N-Queen | Backtracking | O(n!) | O(n) | constraint placement |
| Graph colouring | Backtracking | O(n·mⁿ) | O(n) | scheduling/register allocation |
| Hamiltonian cycle | Backtracking | O(n!) | O(n) | existence of a tour |
| Sum of subset | Backtracking / B&B | O(2ⁿ) | O(n) | subset with exact sum |
| Knight's tour | Backtracking | O(8^(N²)) worst | O(N²) | path covering a board |

## 9.2 D&C vs Greedy vs DP vs B&B vs Backtracking

| | D&C | Greedy | DP | Branch & Bound | Backtracking |
|---|---|---|---|---|---|
| Subproblems | independent | one remaining | overlapping | partial solutions | partial solutions |
| Key requirement | combine step | greedy-choice property | optimal substructure + overlap | a bound on the best value | a feasibility test |
| Reuses results | no | no | **yes** (table) | no | no |
| Reconsiders choices | n/a | **never** | all | yes, with pruning | yes, by undoing |
| Finds | answer | answer | answer | optimum | any/all solutions |
| Typical example | merge sort | Dijkstra | Floyd-Warshall | TSP | N-Queen |
| Main risk | wrong split | greedy is wrong | table too large | weak bound ⇒ exponential | no pruning ⇒ exponential |

**Knapsack under three paradigms:** greedy 160 ✗, DP 220 ✓ Θ(nW), B&B 220 ✓ with pruning (section 6.5).

## 9.3 Model answers (definition → diagram → example → conclusion)

<div class="model" markdown="1">

**Q. Explain Dijkstra's algorithm with an example. (8 marks)**

**Definition.** Dijkstra's algorithm finds shortest paths from one source to all vertices of a graph with non-negative edge weights, using the greedy rule "finalise the closest unfinalised vertex, then relax its edges".

**Algorithm.** dist[src] = 0, others ∞; repeat: extract unfinalised u with minimum dist; for every edge (u, v, w): if dist[u] + w < dist[v] update dist[v] and parent[v].

**Example.** The 6-vertex graph (figure in 5.9): extraction order 0 (0), 1 (7), 2 (9), 5 (11), 3 (20), 4 (20); final distances 0, 7, 9, 20, 20, 11.

**Complexity.** O(V²) with an array, O((V+E) log V) with a binary heap.

**Conclusion.** Optimal because a finalised distance cannot be improved when all weights ≥ 0; for negative edges use Bellman-Ford.
</div>

<div class="model" markdown="1">

**Q. Explain the N-Queen problem using backtracking; draw the state-space tree for n = 4. (8 marks)**

**Definition.** Place n queens on an n×n board with no two in the same row, column or diagonal.

**Approach.** One queen per row; try each column; a position (r, c) is safe if its column and both diagonals (r + c, r − c) are free; on failure, go back to the previous row.

**Diagram.** The 17-node 4-queens tree (figure in 7.2): the root has 4 children, most branches die at depth 2 or 3, two paths reach depth 4.

**Example.** Solutions [2,4,1,3] and [3,1,4,2].

**Complexity.** Worst case O(n!); for n = 8 only 2,057 nodes are visited and 92 solutions exist.

**Conclusion.** Early pruning with the bounding function is what makes the search practical.
</div>

<div class="model" markdown="1">

**Q. Differentiate backtracking and branch and bound. (6 marks)** Use the table of section 7.1: depth-first versus any order; feasibility pruning versus bound-based pruning; solution-finding versus optimisation. Example for each: N-Queen versus 0/1 knapsack. Conclude with the three B&B strategies FIFO, LIFO, LC.
</div>

<div class="model" markdown="1">

**Q. Solve T(n) = 4T(n/2) + n² and T(n) = 7T(n/2) + n² by the Master theorem. (4 marks)** First: a = 4, b = 2, n^(log₂4) = n² = f(n) ⇒ Case 2 (k = 0) ⇒ Θ(n² log n). Second: n^(log₂7) ≈ n^2.807 and f(n) = n² = O(n^(2.807−ε)) ⇒ Case 1 ⇒ Θ(n^2.807) (Strassen's multiplication). Both appear in the verified table of section 4.6.
</div>

## 9.4 Frequently asked questions by unit

| Unit | Question | Marks | Section |
|---|---|---|---|
| I | Asymptotic notations with graphs and examples | 4 | 4.2 |
| I | Solve recurrences by Master theorem / substitution | 4-6 | 4.6, 4.7 |
| I | P, NP, NP-Hard, NP-Complete | 7 | 4.8 |
| I | Best/worst/average case of linear search or quick sort | 4 | 4.3, 5.3 |
| II | Control abstraction of D&C and its time analysis | 6 | 5.1 |
| II | Quick sort with trace and complexity | 8 | 5.3 |
| II | Karatsuba integer multiplication | 7 | 5.4 |
| II | Job sequencing with deadlines (example) | 7 | 5.8 |
| II | Dijkstra with example | 8 | 5.9 |
| II | Fractional knapsack | 6 | 5.7 |
| II | Prim vs Kruskal | 6 | 5.10 |
| III | Floyd-Warshall with matrices | 8 | 6.3 |
| III | Bellman-Ford and negative cycles | 6 | 6.2 |
| III | 0/1 knapsack by DP (table) | 8 | 6.5 |
| III | FIFO, LIFO, LC branch and bound | 6 | 6.7 |
| III | 0/1 knapsack by B&B | 8 | 6.8 |
| III | TSP by B&B | 8 | 6.9 |
| III | OBST | 8 | 6.6 |
| IV | Backtracking control abstraction and analysis | 6 | 7.1 |
| IV | N-Queen with tree | 8 | 7.2 |
| IV | Graph colouring | 7 | 7.3 |
| IV | Hamiltonian cycle | 7 | 7.5 |
| IV | Sum of subset | 7 | 7.6 |
| IV | Knight's tour | 6 | 7.7 |

## 9.5 Common mistakes

| Topic | Mistake | Correct |
|---|---|---|
| Notation | O means exact growth | O is an upper bound; Θ is tight |
| Master theorem | applying it to T(n−1)+n | not of the form T(n/b); use iteration |
| Quick sort | claiming Θ(n log n) always | worst case Θ(n²) |
| Greedy | assuming greedy solves 0/1 knapsack | counter-example 160 vs 220 |
| Dijkstra | using it with negative edges | use Bellman-Ford |
| Floyd-Warshall | k loop inside i, j | k is outermost |
| DP table | wrong base row/column | K[0][c] = 0 and K[i][0] = 0 |
| B&B | pruning when bound ≥ best in a maximisation | prune when bound ≤ best |
| Backtracking | forgetting to undo state | restore arrays after the recursive call |
| Hamiltonian cycle | not checking the closing edge | last vertex must be adjacent to the first |

## 9.6 Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| B&B node counts differ from the guide | different tie-breaking among equal bounds or a different bound | counts depend on the bound and tie rule; the **optimum** must always be the same |
| Wrong DP answer | table index off by one (item i uses w[i-1]) | use 1-based table, 0-based arrays |
| Floyd overflows | adding ∞ + ∞ | guard with `d[i][k] < INF && d[k][j] < INF` |
| Knight's tour never finishes | no move ordering | add Warnsdorff's rule or cap the node count |
| Karatsuba leading zeros | untrimmed digit vectors | trim after every operation |

## 9.7 One-page cheat sheet

| Topic | Remember |
|---|---|
| Order of growth | 1 < log n < n < n log n < n² < n³ < 2ⁿ < n! |
| Master theorem | compare f(n) with n^(log_b a): smaller ⇒ n^(log_b a); equal ⇒ × log n; larger (+regularity) ⇒ f(n) |
| Standard recurrences | binary search Θ(log n); merge sort Θ(n log n); T(n−1)+n = Θ(n²); Karatsuba Θ(n^1.585); Strassen Θ(n^2.807) |
| Sorting lower bound | ⌈log₂ n!⌉ = Ω(n log n) comparisons |
| Greedy proof | exchange argument |
| Dijkstra / Bellman-Ford / Floyd | O((V+E) log V) / O(VE) / Θ(V³) |
| Knapsack | fractional: greedy O(n log n); 0/1: DP Θ(nW) |
| DP recurrences | knapsack K[i][c] = max(K[i−1][c], K[i−1][c−wᵢ]+vᵢ); Floyd Dᵏ[i][j] = min(Dᵏ⁻¹[i][j], Dᵏ⁻¹[i][k]+Dᵏ⁻¹[k][j]); binomial C(n,k) = C(n−1,k−1)+C(n−1,k) |
| B&B | bound, prune, FIFO / LIFO / LC; TSP root bound from the reduced matrix (25 here) |
| Backtracking | try, check bounding function, recurse, undo; N-Queen counts 2, 10, 4, 40, 92 for n = 4…8 |
| Complexity classes | P ⊆ NP; NP-complete = NP ∩ NP-hard |

# 10. Verification summary

| Area | How it was verified |
|---|---|
| All 21 C++ programs | compiled with `g++ -O2 -std=c++17` and executed; outputs in this guide are the real outputs |
| Numeric answers | recomputed in Python and compared with the C++ output by assertions (153 in total, listed in Appendix A) |
| Optimisation results | compared with brute force (job sequencing, MST, knapsack, TSP, OBST, Hamiltonian, colouring, N-Queens ≤ 8) or an independent library (SciPy `linprog`, networkx) |
| Recurrences | solved by code and confirmed numerically for large n (15 recurrences) |
| Historical and factual claims | web sources listed in References |
| Diagrams | generated from the verified data where possible (trees, boards, graphs); each page rendered to an image and inspected |

**Not executed / limits.** The Master theorem table and the model answers describe classical results; they are not "executed" beyond the numeric checks above. B&B node counts depend on the chosen bound and tie rule. Timing in the guide is expressed as operation counts, not wall-clock measurements. `g++ -Wall -Wextra` prints one `-Warray-bounds` warning for `karatsuba.cpp` (a known GCC 13 false positive inside `vector::insert`); the program runs clean under AddressSanitizer and UBSan. The textbooks in the syllabus were not re-read for this build; algorithms follow the standard formulations and every number was recomputed.

# 11. Changelog

| Version | Change |
|---|---|
| 1.0 | First complete build. Source file re-read: the DAA mentor prompt (syllabus, labs, books) was used as the syllabus source; no errors were found in it. |
| 1.0 | **Correction found by testing:** an early assumption that Karatsuba on n = 2ᵏ digits does exactly 3ᵏ digit multiplications is false when the sums a₀+a₁ carry; the guide reports the *measured* counts and explains the overhead on small inputs. |
| 1.0 | **Correction found by testing:** the 8×8 Warnsdorff tour from the program is *open* (the last square is not a knight move from the first); the guide states this instead of assuming a closed tour. |
| 1.0 | Spot-check after the build: Bellman-Ford and Dijkstra dates re-verified against independent sources (Shimbel 1955, Ford 1956, Bellman 1958, Moore 1959, Dijkstra 1959). |
| 1.0 | Master theorem Case 2 stated with the k ≥ 0 generalisation and the textbook k = 0 form, after checking the sources. |
| 1.0 | Merge-sort commentary corrected: measured worst case equals n⌈lg n⌉ − 2^⌈lg n⌉ + 1 and is within one comparison of the ⌈log₂ n!⌉ lower bound for n ≤ 8. |

# 12. References

Sources consulted during the build (dates, names and statements were checked against these; text is paraphrased):

1. Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 4th ed. (MIT Press, 2022): Master method (ch. 4), shortest paths, dynamic programming, NP-completeness. Master-theorem statement cross-checked with the Wikipedia article "Master theorem (analysis of algorithms)" and university lecture notes (University of Virginia CS 4102; University of Virginia CS 3100; Stanford CS 161).
2. Wikipedia, "Karatsuba algorithm" and "Anatoly Karatsuba": discovery in 1960, publication with Ofman in 1962.
3. Wikipedia, "Cook–Levin theorem" and "Karp's 21 NP-complete problems"; Simons Foundation, "Science Lives: Computer Scientist Richard Karp"; ACM A.M. Turing Award page for Stephen Cook; Clay Mathematics Institute Millennium Prize problem P versus NP.
4. Wikipedia, "Floyd–Warshall algorithm" and "Bellman–Ford algorithm"; Wolfram MathWorld, "Floyd-Warshall Algorithm"; Wikipedia, "Shortest path problem" (dates of Dijkstra, Bellman, Ford, Floyd, Warshall); A. Schrijver, "On the history of the shortest path problem", Documenta Mathematica, Extra Volume ISMP (2012) 155-167; D. Eppstein, UC Irvine CS 163 lecture 3b (Ford 1956, Bellman 1958, Moore 1959, Dijkstra 1959, Numerische Mathematik 1(1):269-271).
5. Wikipedia, "Prim's algorithm", "Robert C. Prim", "Timeline of algorithms"; Graham and Hell, "On the history of the minimum spanning tree problem" (Prim, Kruskal, Jarník dates).
6. OEIS A000170, "Number of ways of placing n nonattacking queens on an n×n board"; Wikipedia, "Eight queens puzzle" (92 solutions, 12 fundamental).
7. Wikipedia, "Knight's tour" (Warnsdorff's rule 1823, existence of open and closed tours).
8. Syllabus texts (not re-read for this build): Horowitz and Sahani, *Fundamentals of Computer Algorithms*; Brassard and Bratley, *Fundamentals of Algorithmics*; Goodrich and Tamassia; NPTEL noc19_cs47.

Tools: g++ 13.3 (C++17), Python 3.12, networkx, SciPy, matplotlib, Markdown, Pygments, Mermaid 10.9.3, Playwright/Chromium.

<div class="pb"></div>

# Appendix A: assertion log

Each line below is an assertion that passed during the build.



<div class="log"><ol><li>Master theorem: T(n)=2T(n/2) + n -&gt; Θ(n log n) (case 2); solver gave n log n</li><li>Numeric check of 2T(n/2) + n: T(n)/Θ-prediction ratio 1.050 -&gt; 1.042 (bounded)</li><li>Master theorem: T(n)=4T(n/2) + n -&gt; Θ(n²) (case 1); solver gave n²</li><li>Numeric check of 4T(n/2) + n: T(n)/Θ-prediction ratio 2.000 -&gt; 2.000 (bounded)</li><li>Master theorem: T(n)=4T(n/2) + n² -&gt; Θ(n² log n) (case 2); solver gave n² log n</li><li>Numeric check of 4T(n/2) + n²: T(n)/Θ-prediction ratio 1.050 -&gt; 1.042 (bounded)</li><li>Master theorem: T(n)=4T(n/2) + n³ -&gt; Θ(n³) (case 3); solver gave n³</li><li>Numeric check of 4T(n/2) + n³: T(n)/Θ-prediction ratio 2.000 -&gt; 2.000 (bounded)</li><li>Master theorem: T(n)=T(n/2) + 1 -&gt; Θ(log n) (case 2); solver gave log n</li><li>Numeric check of T(n/2) + 1: T(n)/Θ-prediction ratio 1.050 -&gt; 1.042 (bounded)</li><li>Master theorem: T(n)=T(n/2) + n -&gt; Θ(n) (case 3); solver gave n</li><li>Numeric check of T(n/2) + n: T(n)/Θ-prediction ratio 2.000 -&gt; 2.000 (bounded)</li><li>Master theorem: T(n)=3T(n/2) + n -&gt; Θ(n^1.585) (case 1); solver gave n^1.585</li><li>Numeric check of 3T(n/2) + n: T(n)/Θ-prediction ratio 2.999 -&gt; 3.000 (bounded)</li><li>Master theorem: T(n)=8T(n/2) + n² -&gt; Θ(n³) (case 1); solver gave n³</li><li>Numeric check of 8T(n/2) + n²: T(n)/Θ-prediction ratio 2.000 -&gt; 2.000 (bounded)</li><li>Master theorem: T(n)=9T(n/3) + n -&gt; Θ(n²) (case 1); solver gave n²</li><li>Numeric check of 9T(n/3) + n: T(n)/Θ-prediction ratio 1.500 -&gt; 1.500 (bounded)</li><li>Master theorem: T(n)=2T(n/4) + √n -&gt; Θ(√n log n) (case 2); solver gave √n log n</li><li>Numeric check of 2T(n/4) + √n: T(n)/Θ-prediction ratio 0.562 -&gt; 0.542 (bounded)</li><li>Master theorem: T(n)=3T(n/4) + n log n -&gt; Θ(n log n) (case 3); solver gave n log n</li><li>Numeric check of 3T(n/4) + n log n: T(n)/Θ-prediction ratio 2.656 -&gt; 3.033 (bounded)</li><li>Master theorem: T(n)=2T(n/2) + n log n -&gt; Θ(n log² n) (case 2); solver gave n log² n</li><li>Numeric check of 2T(n/2) + n log n: T(n)/Θ-prediction ratio 0.527 -&gt; 0.523 (bounded)</li><li>Master theorem: T(n)=7T(n/2) + n² -&gt; Θ(n^2.807) (case 1); solver gave n^2.807</li><li>Numeric check of 7T(n/2) + n²: T(n)/Θ-prediction ratio 2.333 -&gt; 2.333 (bounded)</li><li>Master theorem: T(n)=16T(n/4) + n -&gt; Θ(n²) (case 1); solver gave n²</li><li>Numeric check of 16T(n/4) + n: T(n)/Θ-prediction ratio 1.333 -&gt; 1.333 (bounded)</li><li>Master theorem: T(n)=27T(n/3) + n³ -&gt; Θ(n³ log n) (case 2); solver gave n³ log n</li><li>Numeric check of 27T(n/3) + n³: T(n)/Θ-prediction ratio 0.688 -&gt; 0.673 (bounded)</li><li>growth table exact values (10!, 2^20)</li><li>2^100 ≈ 1.27e30</li><li>100! ≈ 9.33e157</li><li>2^60 operations at 1e9/s ≈ 36.6 years</li><li>linear search: best=1, worst=n, average (successful)=(n+1)/2</li><li>decision-tree lower bound ⌈log2 2!⌉=1 ≤ merge-sort worst 1 (C++ exhaustive)</li><li>merge-sort worst-case formula n⌈lg n⌉−2^⌈lg n⌉+1 = 1 equals C++ exhaustive worst for n=2</li><li>decision-tree lower bound ⌈log2 3!⌉=3 ≤ merge-sort worst 3 (C++ exhaustive)</li><li>merge-sort worst-case formula n⌈lg n⌉−2^⌈lg n⌉+1 = 3 equals C++ exhaustive worst for n=3</li><li>decision-tree lower bound ⌈log2 4!⌉=5 ≤ merge-sort worst 5 (C++ exhaustive)</li><li>merge-sort worst-case formula n⌈lg n⌉−2^⌈lg n⌉+1 = 5 equals C++ exhaustive worst for n=4</li><li>decision-tree lower bound ⌈log2 5!⌉=7 ≤ merge-sort worst 8 (C++ exhaustive)</li><li>merge-sort worst-case formula n⌈lg n⌉−2^⌈lg n⌉+1 = 8 equals C++ exhaustive worst for n=5</li><li>decision-tree lower bound ⌈log2 6!⌉=10 ≤ merge-sort worst 11 (C++ exhaustive)</li><li>merge-sort worst-case formula n⌈lg n⌉−2^⌈lg n⌉+1 = 11 equals C++ exhaustive worst for n=6</li><li>decision-tree lower bound ⌈log2 7!⌉=13 ≤ merge-sort worst 14 (C++ exhaustive)</li><li>merge-sort worst-case formula n⌈lg n⌉−2^⌈lg n⌉+1 = 14 equals C++ exhaustive worst for n=7</li><li>decision-tree lower bound ⌈log2 8!⌉=16 ≤ merge-sort worst 17 (C++ exhaustive)</li><li>merge-sort worst-case formula n⌈lg n⌉−2^⌈lg n⌉+1 = 17 equals C++ exhaustive worst for n=8</li><li>T(2^0) = n log n + n for T(n)=2T(n/2)+n, T(1)=1</li><li>T(2^5) = n log n + n for T(n)=2T(n/2)+n, T(1)=1</li><li>T(2^20) = n log n + n for T(n)=2T(n/2)+n, T(1)=1</li><li>T(n)=T(n−1)+n gives n(n+1)/2 for n=1,10,100,1000 (iteration method)</li><li>T(n)=T(n/2)+1, T(1)=1 gives log2 n + 1 (k=0..24)</li><li>substitution guess T(n) ≤ 2 n log2 n holds for n=2..2^20</li><li>subset-sum certificate verified by 7 additions; search tried 383 subsets</li><li>binary search worst steps for n=1 equals ⌊log2 n⌋+1 = 1</li><li>binary search worst steps for n=2 equals ⌊log2 n⌋+1 = 2</li><li>binary search worst steps for n=3 equals ⌊log2 n⌋+1 = 2</li><li>binary search worst steps for n=7 equals ⌊log2 n⌋+1 = 3</li><li>binary search worst steps for n=8 equals ⌊log2 n⌋+1 = 4</li><li>binary search worst steps for n=15 equals ⌊log2 n⌋+1 = 4</li><li>binary search worst steps for n=16 equals ⌊log2 n⌋+1 = 5</li><li>binary search worst steps for n=1000 equals ⌊log2 n⌋+1 = 10</li><li>binary search worst steps for n=1000000 equals ⌊log2 n⌋+1 = 20</li><li>binary search trace for key 56 matches C++ (4 steps, index 7)</li><li>quick sort worst case (sorted input) = n(n-1)/2 comparisons</li><li>quick sort measured average 11050 is within 3% of the exact expectation 2(n+1)H_n − 4n = 10986</li><li>quick sort average comparisons 11050 is close to 2 n ln n ≈ 13816</li><li>Lomuto partition result [2,1,3,4,6,7,5,8] matches C++</li><li>Karatsuba 1234 × 5678 equals Python big-int product</li><li>Karatsuba 123456789012345 × 987654321098765 equals Python big-int product</li><li>Karatsuba 123456789012345678 × 987654321098765432 equals Python big-int product</li><li>Karatsuba 99999999999999999999 × 99999999999999999999 equals Python big-int product</li><li>Karatsuba 1000000000000000 × 1000000000000000 equals Python big-int product</li><li>fractional knapsack 31.5 equals LP optimum (scipy linprog)</li><li>job sequencing example A: greedy profit 127 equals brute-force optimum 127</li><li>job sequencing example B: greedy profit 40 equals brute-force optimum 40</li><li>job sequencing example LAB: greedy profit 190 equals brute-force optimum 190</li><li>Dijkstra small example distances [0,7,9,20,20,11] match C++ and the textbook values</li><li>Dijkstra small example equals Bellman-Ford reference</li><li>Dijkstra dungeon (16 rooms): C++ distances equal Python Dijkstra and Bellman-Ford; rooms 14,15 unreachable = -1</li><li>Dijkstra shortest-path tree edges drawn in the figure equal parent pointers from the run</li><li>MST weight 14: Kruskal = Prim = brute force over all spanning trees</li><li>Bellman-Ford distances [0,2,4,7,-2] equal networkx reference</li><li>first graph has no negative cycle (C++), networkx agrees: True</li><li>second graph (t→x = 1) has a negative cycle: C++ and networkx agree</li><li>Floyd-Warshall D0..D4 matrices for the 4-city example equal an independent Python run</li><li>Floyd-Warshall 6-city all-pairs matrix equals networkx Dijkstra from every source</li><li>Floyd path reconstruction 0→1→3→5 equals networkx shortest path</li><li>Pascal DP table for C(n,k), n≤7, k≤4 equals math.comb</li><li>C(7,4)=35, C(30,15)=155,117,520, C(40,20)=137,846,528,820 equal math.comb</li><li>0/1 knapsack DP table and optimum 7 (items 1,2) equal Python DP and brute force</li><li>greedy-by-ratio gives 160 but optimum is 220 (brute force confirms) — greedy fails for 0/1 knapsack</li><li>OBST: 14 possible trees (Catalan C4); minimum cost 32 with root a2 equals DP</li><li>knapsack B&amp;B instances: DP optimum 65 (instance 1) and 96 (instance 2)</li><li>Instance 1 (n=4, W=10) FIFO: C++ best profit equals DP optimum</li><li>Instance 1 (n=4, W=10) FIFO: C++ (best, generated, expanded)=(65, 9, 5) equals independent Python replica (65, 9, 5)</li><li>Instance 1 (n=4, W=10) LIFO: C++ best profit equals DP optimum</li><li>Instance 1 (n=4, W=10) LIFO: C++ (best, generated, expanded)=(65, 7, 4) equals independent Python replica (65, 7, 4)</li><li>Instance 1 (n=4, W=10) LC: C++ best profit equals DP optimum</li><li>Instance 1 (n=4, W=10) LC: C++ (best, generated, expanded)=(65, 7, 4) equals independent Python replica (65, 7, 4)</li><li>Instance 2 (n=14, W=40) FIFO: C++ best profit equals DP optimum</li><li>Instance 2 (n=14, W=40) FIFO: C++ (best, generated, expanded)=(96, 69, 38) equals independent Python replica (96, 69, 38)</li><li>Instance 2 (n=14, W=40) LIFO: C++ best profit equals DP optimum</li><li>Instance 2 (n=14, W=40) LIFO: C++ (best, generated, expanded)=(96, 21, 14) equals independent Python replica (96, 21, 14)</li><li>Instance 2 (n=14, W=40) LC: C++ best profit equals DP optimum</li><li>Instance 2 (n=14, W=40) LC: C++ (best, generated, expanded)=(96, 21, 14) equals independent Python replica (96, 21, 14)</li><li>Python replica of LC search on instance 1 reproduces C++ counts generated=7, expanded=4 (used to draw the tree)</li><li>Python replica of FIFO search on instance 1 reproduces C++ counts</li><li>Python replica of LIFO search on instance 1 reproduces C++ counts</li><li>TSP: initial reduced-matrix lower bound 25 equals independent Python reduction</li><li>TSP: B&amp;B optimum 28 (tour 1→4→2→5→3→1) equals brute force over all 24 tours</li><li>TSP tour cost recomputed edge by edge = 28</li><li>TSP tree drawn from the C++ run has 11 nodes (matches GENERATED 11)</li><li>sum of subsets: 3 solutions {5,10,15}, {5,12,13}, {12,18} equal brute force</li><li>sum of subsets: Python replica visits 46 nodes (C++ backtracking 46, FIFO B&amp;B 46) out of 127 in the full tree</li><li>8-queens: brute force over 40,320 permutations finds 92 solutions</li><li>N-Queens n=1: 1 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=2: 0 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=3: 0 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=4: 2 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=5: 10 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=6: 4 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=7: 40 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=8: 92 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=9: 352 solutions equals OEIS A000170 and an independent bitmask solver</li><li>N-Queens n=10: 724 solutions equals OEIS A000170 and an independent bitmask solver</li><li>4-queens search tree drawn by Python has 17 nodes, equal to the C++ node count</li><li>4-queens solutions [2,4,1,3] and [3,1,4,2] (columns per row)</li><li>first 8-queens solution printed by C++ is non-attacking</li><li>graph colouring: 0 proper colourings with 1 colours (brute force 0, C++ agrees)</li><li>graph colouring: 0 proper colourings with 2 colours (brute force 0, C++ agrees)</li><li>graph colouring: 12 proper colourings with 3 colours (brute force 12, C++ agrees)</li><li>graph colouring: 144 proper colourings with 4 colours (brute force 144, C++ agrees)</li><li>(networkx greedy colouring runs — used only as a sanity check)</li><li>knapsack backtracking finds DP optima 65 and 96 visiting 4 and 14 nodes (vs 32,767)</li><li>Hamiltonian: G1(5-cycle+chord) path=1 cycle=1 equals brute force over all permutations</li><li>Hamiltonian: G2(path with branch) path=1 cycle=0 equals brute force over all permutations</li><li>Hamiltonian: G3(star K1,3) path=0 cycle=0 equals brute force over all permutations</li><li>Hamiltonian: G4(K4) path=1 cycle=1 equals brute force over all permutations</li><li>Hamiltonian: G5(two triangles joined by a bridge) path=1 cycle=0 equals brute force over all permutations</li><li>knight&#x27;s tour 5×5 (Warnsdorff=0): board visits every square once with legal knight moves</li><li>knight&#x27;s tour 6×6 (Warnsdorff=1): board visits every square once with legal knight moves</li><li>knight&#x27;s tour 8×8 (Warnsdorff=1): board visits every square once with legal knight moves</li><li>knight&#x27;s tour 8×8 (Warnsdorff=0): board visits every square once with legal knight moves</li><li>4×4 board: exhaustive backtracking from (0,0) finds no tour (2,223 nodes)</li><li>Karatsuba hand example 1234×5678: z0=2652, z2=672, z1=6164, middle=2840, result 7,006,652 equals C++ and direct multiplication</li><li>merge sort trace result [3,9,10,27,38,43,82] equals C++ output</li><li>negative-edge counter-example: Dijkstra finalises a at 2, true shortest distance is 1 (Bellman-Ford)</li><li>naive recursive C(7,4) makes exactly 2·C(7,4) − 1 = 69 calls</li><li>naive recursive C(10,5) makes exactly 2·C(10,5) − 1 = 503 calls</li><li>naive recursive C(16,8) makes exactly 2·C(16,8) − 1 = 25739 calls</li></ol></div>


