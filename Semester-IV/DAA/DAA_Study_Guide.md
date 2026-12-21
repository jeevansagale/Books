::: {.cover}
# Design & Analysis of Algorithms
## Exam-ready study and practical reference guide

**Course:** BCE24PC07  
**Programme:** S.Y. B.Tech Computer Engineering  
**Institution context:** PCCOE · Regulation 2023 · Semester IV  
**Syllabus basis:** Supplied Semester IV syllabus summary + `1_DAA_prompt.md` (source transcription; original university PDF not supplied)  
**Guide version:** 2.0 · **Date:** 21 December 2026  
**Code standard:** C++17 · **Compiler tested:** g++ 14.2.0  
**Build tested:** Pandoc 3.1.11.1 · WeasyPrint 68.0 · PyMuPDF 1.26.7

**Focus:** mathematical analysis, algorithm design, correctness reasoning, practical implementation and written-exam preparation.
:::

# How to use this guide

This is a reference guide, not a replacement for practice. Read the idea and invariant first, trace the worked example, then run the matching source file. For a written answer, use the model-answer structure near the end: definition → method/diagram → worked example → complexity → conclusion.

The running examples use arrays, jobs, weighted graphs, a knapsack and small constraint graphs. Full executable examples are in `examples/`; the guide contains the core logic and selected code fragments.

::: {.callout .warning}
**Source limitation.** The original PCCOE syllabus PDF was not uploaded. Coverage is mapped against the supplied transcription in `Context_1.md` and the full course prompt in `1_DAA_prompt.md`. Verify the transcription against the official syllabus before treating this as a formal university-issued document.
:::

## Course and assessment snapshot

| Item | Supplied course information |
|---|---|
| Course | Design & Analysis of Algorithms (DAA) |
| Course code | BCE24PC07 |
| Semester | IV |
| Credits | 3 |
| Teaching hours | 30 lecture hours; L=3, P=2 |
| Assessment | FA1 10 + FA2 10 + SA 30 + TW 50 = 100 |
| Course outcomes | Analyze algorithm efficiency; apply Divide & Conquer and Greedy; apply DP and Branch & Bound; apply Backtracking |
| Prerequisites | Arrays, linked lists, stacks, queues, trees, graphs and heaps |

## Syllabus coverage map

| Unit / requirement | Hours | Guide section(s) | Status |
|---|---:|---|---|
| I: asymptotic notation; upper/lower bounds; best/worst/average case; growth classes | 8 | 1–2 | Covered |
| I: recurrence formulation and Master Theorem | 8 | 3 | Covered |
| I: P, NP, NP-Hard, NP-Complete | 8 | 4 | Covered |
| I self-study: substitution method | — | 3.4 | Covered |
| II: Divide & Conquer principle, control abstraction and time analysis | 7 | 5 | Covered |
| II: binary search, quicksort, integer multiplication | 7 | 6–8 | Covered |
| II: Greedy knapsack, job sequencing, Dijkstra | 7 | 9–11 | Covered |
| II self-study: merge sort and MST | — | 8, 12 | Covered |
| III: DP, Bellman-Ford, Floyd-Warshall, binomial coefficients, 0/1 knapsack | 8 | 13–17 | Covered |
| III: Branch & Bound; FIFO, LIFO, LC; 0/1 knapsack and TSP | 8 | 18–20 | Covered |
| III self-study: OBST and sum of subsets using B&B | — | 17, 20 | Covered |
| IV: Backtracking principle, control abstraction and time analysis | 7 | 21 | Covered |
| IV: N-Queen, graph coloring, knapsack, Hamiltonian cycle, sum of subsets | 7 | 22–26 | Covered |
| IV self-study: Knight's Tour | — | 27 | Covered |
| Lab 1: multiply two 15+ digit numbers | — | Lab 1 | Covered + executed |
| Lab 2: job sequencing with deadlines | — | Lab 2 | Covered + executed |
| Lab 3: Dijkstra on a 15+ room dungeon; unreachable = -1 | — | Lab 3 | Covered + executed |
| Lab 4: Floyd-Warshall phone-line / all-pairs problem | — | Lab 4 | Covered + executed |
| Lab 5: Branch & Bound 0/1 knapsack; compare any two strategies | — | Lab 5 | Covered + executed (all three) |
| Lab 6: Knight's Tour | — | Lab 6 | Covered + executed (5×5 test) |
| Lab 7: Hamiltonian path and cycle | — | Lab 7 | Covered + executed |

## Contents

| Part | Jump to |
|---|---|
| Unit I — Algorithm analysis | [Open Unit I](#unit-i) |
| Unit II — Divide & Conquer and Greedy | [Open Unit II](#unit-ii) |
| Unit III — Dynamic Programming and Branch & Bound | [Open Unit III](#unit-iii) |
| Unit IV — Backtracking | [Open Unit IV](#unit-iv) |
| Seven practical labs | [Open practical workbook](#practical-workbook) |
| Model answers and revision | [Open exam preparation](#exam-preparation) |
| Verification and references | [Open verification](#verification) |

# UNIT I — Algorithm analysis and computational complexity {#unit-i}

## 1. What algorithm analysis measures

An **algorithm** is a finite, unambiguous sequence of steps that transforms valid input into the required output. An algorithm analysis estimates the resources used as input size grows. The two most common resources are:

- **Time:** number of primitive operations or a comparable machine-independent count.
- **Space:** memory used, separating input storage from auxiliary storage when that distinction matters.

The analysis describes a function of input size `n`; it is not a stopwatch measurement. Actual execution time also depends on hardware, compiler, implementation, memory hierarchy and input distribution.

### 1.1 Input size and cases

The input-size parameter must represent the actual amount of data. For a graph, use `V` vertices and `E` edges; for a matrix, use row and column counts; for an integer, use its bit length rather than its numeric value when measuring bit complexity.

| Case | Meaning | Example |
|---|---|---|
| Best case | Least work among inputs of size `n` | Linear search finds the key at index 0 |
| Worst case | Greatest work among inputs of size `n` | Linear search finds the key last or not at all |
| Average case | Expected work under a stated input probability model | Expected comparisons for a uniformly positioned key |
| Amortized | Average cost per operation over a sequence, without requiring random inputs | Dynamic-array append over many operations |

**Do not confuse average-case and amortized analysis.** Average-case analysis needs a distribution over inputs. Amortized analysis bounds a sequence of operations, even if an adversary chooses the sequence.

## 2. Asymptotic notation, bounds and growth

Asymptotic notation describes growth while ignoring constant factors and lower-order terms.

### 2.1 Formal definitions

Let `f(n)` and `g(n)` be eventually non-negative functions.

| Notation | Formal meaning | Interpretation |
|---|---|---|
| `f(n) = O(g(n))` | There exist `c > 0`, `n0` such that `0 ≤ f(n) ≤ c g(n)` for all `n ≥ n0` | Asymptotic upper bound |
| `f(n) = Ω(g(n))` | There exist `c > 0`, `n0` such that `0 ≤ c g(n) ≤ f(n)` for all `n ≥ n0` | Asymptotic lower bound |
| `f(n) = Θ(g(n))` | Both `O(g(n))` and `Ω(g(n))` hold | Tight asymptotic bound |
| `f(n) = o(g(n))` | For every `c > 0`, eventually `f(n) < c g(n)` | Strictly smaller growth |
| `f(n) = ω(g(n))` | For every `c > 0`, eventually `f(n) > c g(n)` | Strictly larger growth |

Example: `7n² + 4n + 20 = Θ(n²)`. The `n²` term dominates as `n` grows; the constants do not change the growth class.

### 2.2 Upper bound, lower bound and tight bound

A lower bound is a statement about the minimum work any valid algorithm must perform under a specified computational model and problem formulation. An upper bound is a guarantee for one algorithm. A tight bound matches both asymptotically. For example, comparison sorting has a worst-case lower bound of `Ω(n log n)` comparisons: a comparison decision tree needs at least `n!` leaves for the `n!` possible input orders, and a binary tree of height `h` has at most `2^h` leaves. Thus `h ≥ log₂(n!) = Ω(n log n)`. Mergesort provides an `O(n log n)` comparison upper bound, giving a tight `Θ(n log n)` bound for comparison sorting in the worst case.

::: {.callout .exam}
**Exam wording:** `O(n log n)` is an upper bound; it is not automatically a tight bound. Write `Θ(n log n)` only when both upper and lower bounds have been established.
:::

### 2.3 Common growth classes

| Order | Typical name | Example |
|---|---|---|
| `Θ(1)` | Constant | Array index access |
| `Θ(log n)` | Logarithmic | Binary search |
| `Θ(n)` | Linear | Single array scan |
| `Θ(n log n)` | Linearithmic | Mergesort; expected quicksort |
| `Θ(n²)` | Quadratic | Two nested full loops; worst-case simple quicksort |
| `Θ(n³)` | Cubic | Floyd-Warshall |
| `Θ(2ⁿ)` | Exponential | Enumerating all subsets |
| `Θ(n!)` | Factorial | Enumerating all permutations |

For sufficiently large `n`, the growth order is:

`1 < log n < n < n log n < n² < n³ < 2ⁿ < n!`.

### 2.4 Loop-analysis patterns

| Code shape | Count / summation | Complexity |
|---|---|---|
| One loop `i = 0..n-1` | `n` iterations | `Θ(n)` |
| Two full nested loops | `n × n` iterations | `Θ(n²)` |
| Inner loop doubles `j` | `1 + 2 + 4 + ...` or logarithmic steps | `Θ(log n)` for one doubling loop |
| Outer `n` loop, inner doubling loop | `n × log n` | `Θ(n log n)` |
| Triangular nested loop `j < i` | `Σ(i=1..n) i = n(n+1)/2` | `Θ(n²)` |

**Example:**

```cpp
for (int i = 1; i <= n; ++i) {
    for (int j = 1; j <= i; ++j) {
        work();
    }
}
```

The operation count is `1 + 2 + ... + n = n(n+1)/2`, so the time complexity is `Θ(n²)`, not `Θ(n)`.

### 2.5 Complexity of recursive and iterative algorithms

When an algorithm makes recursive calls, express the total work as a recurrence. When loops are nested, count the number of executions of the innermost operation. Do not multiply loop limits blindly if one loop depends on another.

::: {.callout .mistake}
**Common mistake:** Counting recursive calls but ignoring the non-recursive work in each call. In `T(n) = 2T(n/2) + n`, the `+n` work contributes at every recursion level.
:::

## 3. Recurrences and the Master Theorem

A **recurrence relation** defines the running time of a recursive algorithm using smaller input sizes. A common divide-and-conquer form is:

`T(n) = a T(n/b) + f(n)`

where:

- `a` = number of recursive subproblems;
- `n/b` = size of each subproblem;
- `f(n)` = work outside the recursive calls;
- base case = cost when the input becomes small enough.

### 3.1 Recursion-tree interpretation

For `T(n) = 2T(n/2) + n`, every level has total non-recursive work `n`. The tree has `log₂ n` levels before reaching size 1, followed by `n` leaves with constant work. The total is `Θ(n log n)`.

<figure>
<img src="diagrams/recursion_tree.svg" alt="Recursion tree for T of n equals two T of n over two plus n; each level sums to n." />
<figcaption>Figure 1. Recursion-tree view of mergesort-style work.</figcaption>
</figure>

### 3.2 Master Theorem (standard three-case form)

For `T(n) = aT(n/b) + f(n)`, let `d = log_b(a)` and compare `f(n)` with `n^d`.

| Case | Condition | Solution |
|---|---|---|
| 1 | `f(n) = O(n^(d-ε))` for some `ε > 0` | `T(n) = Θ(n^d)` |
| 2 | `f(n) = Θ(n^d log^k n)` for `k ≥ 0` | `T(n) = Θ(n^d log^(k+1) n)` |
| 3 | `f(n) = Ω(n^(d+ε))` for some `ε > 0`, plus regularity `a f(n/b) ≤ c f(n)` for a constant `c < 1` | `T(n) = Θ(f(n))` |

The regularity condition in Case 3 matters. A larger `f(n)` alone is not sufficient for this theorem's standard Case 3.

### 3.3 Solved Master-Theorem examples

| Recurrence | `a`, `b`, `d=log_b(a)` | Comparison | Result |
|---|---|---|---|
| `T(n)=2T(n/2)+1` | `2, 2, 1` | `1 = O(n^(1-ε))` | `Θ(n)` |
| `T(n)=2T(n/2)+n` | `2, 2, 1` | `f(n)=Θ(n)` | `Θ(n log n)` |
| `T(n)=2T(n/2)+n²` | `2, 2, 1` | `n²` is polynomially larger; regularity holds | `Θ(n²)` |
| `T(n)=4T(n/2)+n` | `4, 2, 2` | `n` is polynomially smaller | `Θ(n²)` |
| `T(n)=3T(n/2)+n` | `3, 2, log₂3 ≈ 1.585` | `n` is polynomially smaller | `Θ(n^1.585)` |
| `T(n)=T(n/2)+1` | `1, 2, 0` | `f(n)=Θ(1)` | `Θ(log n)` |
| `T(n)=4T(n/2)+n²` | `4, 2, 2` | `f(n)=Θ(n²)` | `Θ(n² log n)` |

**Computed recurrence checks:** With `T(1)=1`, `T(n)=2T(n/2)+n` gives `T(16)=80`; `T(n)=T(n/2)+1` gives `T(16)=5`; `T(n)=3T(n/2)+n` gives `T(16)=211`. The exact values are produced by `examples/verify_reference.py`.

### 3.4 Substitution method (self-study)

The substitution method proves a guessed asymptotic bound, usually by induction.

**Example:** `T(n)=T(n-1)+n`, with `T(1)=1`.

Expansion gives:

`T(n) = T(n-2) + (n-1) + n`

`= T(1) + 2 + 3 + ... + n`

`= 1 + 2 + ... + n = n(n+1)/2 = Θ(n²)`.

**Induction proof of the upper bound:** Assume `T(k) ≤ c k²` for smaller `k`. Then `T(n) ≤ c(n-1)² + n`. For a sufficiently large constant `c`, this is at most `c n²`. A corresponding lower-bound proof establishes `Ω(n²)`, so the result is `Θ(n²)`.

The substitution method is more general than the Master Theorem. Use it when subproblem sizes are unequal, the recurrence does not fit the theorem, or a proof of a guessed bound is required.

### 3.5 When the Master Theorem does not apply

It does not directly solve every recurrence. Examples include:

- `T(n)=T(n-1)+n` (subproblem size decreases by one);
- `T(n)=T(n/3)+T(2n/3)+n` (unequal recursive sizes);
- recurrences with irregular terms or non-polynomial structure outside the chosen theorem's conditions.

Use expansion, recursion trees, substitution/induction, or an appropriate generalized theorem. State the theorem variant and assumptions.

## 4. P, NP, NP-Hard and NP-Complete

Complexity classes in this unit are defined for **decision problems** (yes/no questions), unless explicitly stated otherwise.

| Class / term | Meaning | Important implication |
|---|---|---|
| P | Decision problems solvable by a deterministic algorithm in polynomial time | Efficiently solvable in the standard theoretical model |
| NP | Decision problems whose yes-instances have certificates verifiable in polynomial time | `P ⊆ NP` |
| NP-Hard | Every problem in NP can be reduced to the problem in polynomial time (under the stated reduction) | It need not itself be in NP or even be a decision problem |
| NP-Complete | A problem that is both in NP and NP-Hard | It is among the hardest problems in NP under polynomial-time reductions |

### 4.1 Certificate example: Hamiltonian cycle

**Decision question:** Does graph `G` contain a cycle that visits every vertex exactly once and returns to the start?

A certificate is an ordered list of vertices. A verifier checks in polynomial time that:

1. every vertex appears exactly once (except the repeated start at the end);
2. each consecutive pair is connected by an edge;
3. the last vertex connects back to the first.

This explains why Hamiltonian Cycle is in NP: a proposed cycle can be checked efficiently. It does not provide a polynomial-time method to find one.

### 4.2 Polynomial-time reductions

A polynomial-time many-one reduction from `A` to `B`, written `A ≤p B`, transforms each instance `x` of `A` into an instance `f(x)` of `B` in polynomial time, preserving yes/no answers.

To prove a new problem `B` is NP-Complete:

1. Show `B ∈ NP` by giving a polynomial-time verifier.
2. Select a problem `A` already known to be NP-Complete.
3. Construct a polynomial-time reduction `A ≤p B`.
4. Prove the reduction preserves yes/no answers.

**Direction matters:** reduce a known hard problem *to* the new problem. A reduction in the opposite direction does not establish that the new problem is NP-Hard.

### 4.3 Decision and optimization versions

For TSP, the decision version asks whether a tour of total cost at most `K` exists. The optimization version asks for the minimum-cost tour. NP-Completeness statements normally apply to the decision version; the optimization version is described as NP-Hard.

### 4.4 P versus NP status

The Clay Mathematics Institute lists P versus NP as **unsolved**. No proof that `P = NP` or `P ≠ NP` is known as of this guide's date (20 December 2026). Do not write that NP means “not polynomial”; the letters stand for nondeterministic polynomial time, with an equivalent verifier-based definition.

::: {.callout .exam}
**7–8 mark answer structure:** Define P and NP → explain polynomial verification with a certificate → define NP-Hard and NP-Complete → show `P ⊆ NP` → explain reduction direction → give Hamiltonian Cycle or TSP as an example → state that P versus NP is open.
:::

---

# UNIT II — Divide & Conquer and Greedy methods {#unit-ii}

## 5. Divide & Conquer paradigm

Divide & Conquer solves a problem by splitting it into smaller subproblems of the same type, solving those subproblems recursively, and combining their results.

### 5.1 Three phases

| Phase | Action | Question to ask |
|---|---|---|
| Divide | Split the input | Are the parts smaller and well-defined? |
| Conquer | Solve each part recursively | Are the subproblems independent or reusable? |
| Combine | Merge sub-results | How much work does combining require? |

The **control abstraction** is a generic outline:

```text
D_AND_C(P):
    if P is small:
        return solve_directly(P)
    split P into P1, P2, ..., Pa
    solve each Pi recursively
    return combine(the sub-solutions)
```

The time analysis is usually expressed as `T(n)=Σ T(ni)+g(n)`, where `g(n)` is divide/combine work. For equal subproblem sizes this often reduces to the Master-Theorem form.

<figure>
<img src="diagrams/paradigms.svg" alt="Comparison of Divide and Conquer, Greedy, Dynamic Programming, Branch and Bound, and Backtracking." />
<figcaption>Figure 2. The five design paradigms in this syllabus.</figcaption>
</figure>

## 6. Binary Search

**Idea:** On a sorted array, compare the key with the middle element and discard the half that cannot contain the key. It is like narrowing a dictionary search by opening the middle page.

**Why Divide & Conquer fits:** Each comparison reduces the remaining search interval to at most half its previous size. The problem is reduced to one smaller subproblem.

**Precondition:** The array must be sorted according to the same ordering used by the comparison.

```cpp
int binarySearch(const vector<int>& a, int key) {
    int low = 0, high = static_cast<int>(a.size()) - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == key) return mid;
        if (a[mid] < key) low = mid + 1;
        else high = mid - 1;
    }
    return -1;
}
```

### Dry run

Array: `[2, 5, 8, 12, 16, 23, 38]`, key = `23` (0-based indices).

| Step | low | high | mid | A[mid] | Action |
|---:|---:|---:|---:|---:|---|
| 1 | 0 | 6 | 3 | 12 | 12 < 23, set low = 4 |
| 2 | 4 | 6 | 5 | 23 | Found at index 5 |

Recurrence: `T(n)=T(n/2)+Θ(1)`, so `T(n)=Θ(log n)`. Iterative auxiliary space is `Θ(1)`; recursive binary search uses `Θ(log n)` call-stack space.

**Correctness invariant:** If the key exists, it remains inside the inclusive interval `[low, high]`. Each iteration removes only values proven unable to contain the key. The loop ends with a valid index or an empty interval.

::: {.callout .mistake}
**Common mistakes:** Applying binary search to an unsorted array; using `mid=(low+high)/2` where integer overflow is possible; mixing inclusive and exclusive high bounds; forgetting the not-found return value.
:::

## 7. Quick Sort

**Idea:** Select a pivot, partition elements into those not greater than the pivot and those greater than the pivot, then sort the two sides recursively.

**Paradigm:** Divide & Conquer. The partition step places the pivot in its final sorted position; the two subarrays can then be solved independently.

### 7.1 Lomuto partition (pivot = last element)

```cpp
int partition(vector<int>& a, int low, int high) {
    int pivot = a[high];
    int i = low;
    for (int j = low; j < high; ++j) {
        if (a[j] <= pivot) swap(a[i++], a[j]);
    }
    swap(a[i], a[high]);
    return i;
}
```

After partitioning, every element left of the pivot is `≤ pivot`, and every element right of it is `> pivot`.

### 7.2 First partition trace

Input: `[9, 3, 7, 1, 0, 12, 4]`. Pivot = `4`.

| Scan value | Action | Array after action |
|---:|---|---|
| 9 | Keep on right side | `[9, 3, 7, 1, 0, 12, 4]` |
| 3 | Swap into left region | `[3, 9, 7, 1, 0, 12, 4]` |
| 7 | Keep on right side | `[3, 9, 7, 1, 0, 12, 4]` |
| 1 | Swap into left region | `[3, 1, 7, 9, 0, 12, 4]` |
| 0 | Swap into left region | `[3, 1, 0, 9, 7, 12, 4]` |
| 12 | Keep on right side | `[3, 1, 0, 9, 7, 12, 4]` |
| Final | Place pivot | `[3, 1, 0, 4, 7, 12, 9]` |

### 7.3 Complexity and correctness

| Case | Partition balance | Time |
|---|---|---|
| Best | Two roughly equal subarrays | `Θ(n log n)` |
| Average (under random permutation / randomized pivot model) | Expected balanced splits | `Θ(n log n)` |
| Worst | One side has `n-1` elements repeatedly | `Θ(n²)` |

The partition step is `Θ(n)`. The balanced recurrence is `T(n)=2T(n/2)+Θ(n)`. The worst recurrence is `T(n)=T(n-1)+Θ(n)`. Auxiliary stack space is `Θ(log n)` when balanced and `Θ(n)` in the worst recursion shape; this implementation is in-place apart from recursion stack.

**Correctness argument:** Partition establishes the pivot's final position and the order relation across it. By induction, recursively sorting the two subarrays sorts each region; concatenating left, pivot, right gives the sorted array.

**Exam tip:** State the pivot rule used. Quicksort's complexity depends on partition balance; “quicksort is always `O(n log n)`” is incorrect.

## 8. Integer multiplication and Merge Sort

### 8.1 Grade-school multiplication

Splitting `x` and `y` into high and low halves gives:

`x = aB + b`, `y = cB + d`, where `B = 10^m` for decimal digits (or `2^m` for bits).

Direct expansion computes four half-size products:

`xy = ac B² + (ad + bc)B + bd`.

The recurrence is `T(n)=4T(n/2)+Θ(n)=Θ(n²)`.

### 8.2 Karatsuba multiplication

Karatsuba reduces the four recursive products to three:

- `z2 = ac`
- `z0 = bd`
- `z1 = (a+b)(c+d) - z2 - z0 = ad + bc`

Then:

`xy = z2 B² + z1 B + z0`.

The recurrence is `T(n)=3T(n/2)+Θ(n)`. By Master Theorem, `T(n)=Θ(n^(log₂3))`, approximately `Θ(n^1.585)`, which improves on quadratic multiplication asymptotically.

**Computed 15-digit example:**

`123456789012345 × 987654321098765`

`= 121932631137021071359549253925`.

The result is checked with C++ Boost `cpp_int` and independently with Python arbitrary-precision integers. The executable Karatsuba implementation is in `examples/01_divide_conquer.cpp`.

::: {.callout .tip}
The recursion splits by digit count. In real implementations, padding, signs, unbalanced lengths and the base-case threshold must be handled. The teaching implementation accepts non-negative values and uses a one-digit base case.
:::

### 8.3 Merge Sort (self-study)

Split the array into halves, recursively sort both halves, and merge them into order. The recurrence is `T(n)=2T(n/2)+Θ(n)=Θ(n log n)` for all input arrangements. Standard array-based merging uses `Θ(n)` auxiliary memory. Merge sort is stable when equal keys are taken from the left half first.

| Quick Sort | Merge Sort |
|---|---|
| Partition around pivot | Merge two sorted halves |
| Average `Θ(n log n)`, worst `Θ(n²)` | `Θ(n log n)` worst and average |
| Typically in-place except stack | Requires `Θ(n)` auxiliary array space for arrays |
| Often fast in practice due to locality and small constants | Stable by default in the usual merge implementation |

## 9. Greedy method and the Knapsack problem

A greedy algorithm repeatedly makes a locally best feasible choice. It is correct only when the problem has a **greedy-choice property** and the remaining subproblem preserves optimality. A locally attractive choice is not a proof.

### 9.1 Fractional Knapsack

In fractional knapsack, an item may be divided. Sort by profit density `pᵢ/wᵢ` in descending order and take as much as possible from each item.

Example: capacity = 50; items `(weight, profit)` are `(10,60)`, `(20,100)`, `(30,120)`.

| Item | Profit / weight | Amount taken | Profit contributed |
|---|---:|---:|---:|
| 1 | 6 | 10 / 10 | 60 |
| 2 | 5 | 20 / 20 | 100 |
| 3 | 4 | 20 / 30 | 80 |
| **Total** | | **50 weight** | **240** |

**Exchange argument:** If a solution takes a lower-density amount while leaving a higher-density amount available, exchange equal weight from the lower-density item to the higher-density item. The total profit does not decrease. Repeating this exchange gives the density-descending greedy solution.

Time: `Θ(n log n)` for sorting; scan: `Θ(n)`; auxiliary storage depends on sorting implementation.

### 9.2 Why greedy does not solve 0/1 knapsack

In 0/1 knapsack, each item is either taken whole or not taken. A local density choice can block a better combination. Example: capacity 50; items `(10,60)`, `(20,100)`, `(30,120)`. Greedy density chooses items 1 and 2 for profit 160, while the optimal 0/1 choice is items 2 and 3? Their total weight is 50 and profit 220. Thus the fractional strategy is not valid for 0/1 knapsack. Use DP or Branch & Bound for the exact 0/1 problem.

### 9.3 Job sequencing with deadlines

Assumptions for the standard greedy formulation: each job takes one time slot, each job has a deadline and profit, only one job runs per slot, and profit is earned only when the job finishes by its deadline.

Strategy: sort jobs by decreasing profit. For each job, reserve the latest free slot not later than its deadline. Placing a selected job as late as possible preserves earlier slots for jobs with tighter deadlines.

**Dry run:**

| Job | Deadline | Profit |
|---|---:|---:|
| J1 | 2 | 100 |
| J2 | 1 | 19 |
| J3 | 2 | 27 |
| J4 | 1 | 25 |
| J5 | 3 | 15 |

Sorted order: J1, J3, J4, J2, J5. The feasible schedule is slot 1 = J3, slot 2 = J1, slot 3 = J5. Total profit = `27 + 100 + 15 = 142`.

With a simple slot scan, time is `O(n log n + nD)` where `D` is the maximum deadline. The provided implementation uses a disjoint-set successor structure to find the latest free slot efficiently after sorting; it runs in approximately `O(n log n + n α(D))`.

### 9.4 Dijkstra's single-source shortest path

Dijkstra repeatedly finalizes the unprocessed vertex with the smallest tentative distance, then relaxes its outgoing edges.

**Critical precondition:** Edge weights must be non-negative. Negative edges invalidate the “smallest tentative distance is final” argument. Use Bellman-Ford when negative edges may exist.

With an adjacency list and binary min-heap, a typical implementation takes `O((V+E) log V)` time and `O(V+E)` storage. With a simple matrix/array implementation, time is `O(V²)`.

<figure>
<img src="diagrams/dijkstra_graph.svg" alt="Weighted graph A through E and isolated vertex U; edge weights shown." />
<figcaption>Figure 3. Small weighted graph for shortest-path reasoning; an isolated vertex represents an unreachable room.</figcaption>
</figure>

**Relaxation rule:** If `dist[u] + w(u,v) < dist[v]`, update `dist[v]` and record `u` as its predecessor. A vertex not reachable from the source retains infinity; the lab output converts it to `-1`.

### 9.5 15-room dungeon example (Lab 3)

Rooms are numbered 0 through 14. The undirected weighted corridors connect rooms 0–13; room 14 has no corridor. Source = room 0.

| Room | Shortest distance | Room | Shortest distance |
|---:|---:|---:|---:|
| 0 | 0 | 8 | 20 |
| 1 | 4 | 9 | 22 |
| 2 | 3 | 10 | 25 |
| 3 | 5 | 11 | 26 |
| 4 | 9 | 12 | 31 |
| 5 | 8 | 13 | 33 |
| 6 | 14 | 14 | -1 (unreachable) |
| 7 | 16 | | |

The full adjacency-list program and tests are in `examples/02_greedy.cpp`.

## 10. Minimum Spanning Tree (self-study)

A **spanning tree** of a connected, undirected graph includes every vertex, is connected, has no cycle, and contains exactly `V-1` edges. A **minimum spanning tree (MST)** minimizes the sum of selected edge weights. It is not a shortest-path tree: an MST minimizes total tree weight, while a shortest-path tree preserves shortest distances from one source.

### 10.1 Kruskal's algorithm

1. Sort edges by non-decreasing weight.
2. Start with each vertex in its own disjoint set.
3. Consider edges in sorted order; add an edge only when its endpoints belong to different components.
4. Stop after selecting `V-1` edges.

With a disjoint-set union structure, time is `O(E log E)` (sorting dominates; DSU operations are almost constant amortized).

### 10.2 Prim's algorithm

Start from any vertex. Repeatedly add the minimum-weight edge connecting the current tree to a vertex outside it. A min-heap with adjacency lists gives `O(E log V)` for a connected sparse graph; an adjacency matrix implementation is `O(V²)`.

**Cut property:** A lightest edge crossing a cut that respects the edges already selected is safe to add to some MST. This property supports both Kruskal and Prim.

---

# UNIT III — Dynamic Programming and Branch & Bound {#unit-iii}

## 11. Dynamic Programming: core idea

Dynamic Programming (DP) solves a problem by defining smaller states, writing a recurrence, and storing solved states so that overlapping subproblems are not recomputed.

Two common approaches:

- **Memoization:** top-down recursion plus a cache.
- **Tabulation:** bottom-up table filling in dependency order.

DP is suitable when the problem has:

1. **Optimal substructure:** an optimal solution can be built from optimal solutions to smaller subproblems.
2. **Overlapping subproblems:** the same smaller states occur repeatedly.

### DP design checklist

1. Define the state precisely (what does `DP[...]` mean?).
2. Write the recurrence from the final decision.
3. Specify base cases.
4. Choose an order that computes dependencies before dependents.
5. State the answer cell and reconstruct choices if required.
6. Analyze the number of states and work per state.

## 12. Bellman-Ford algorithm

Bellman-Ford computes single-source shortest paths and supports negative edge weights. It detects a negative-weight cycle reachable from the source.

**Key fact:** If no reachable negative-weight cycle exists, a shortest path can be chosen to be simple and therefore uses at most `V-1` edges.

Algorithm:

1. Initialize source distance to 0 and all other distances to infinity.
2. Repeat `V-1` times: relax every edge `(u,v,w)`.
3. Scan all edges once more. If an edge can still be relaxed from a source-reachable vertex, a reachable negative cycle exists.

```text
BELLMAN_FORD(G, source):
    dist[source] = 0; all other dist = infinity
    repeat V-1 times:
        changed = false
        for each edge (u, v, w):
            if dist[u] is finite and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = true
        if not changed: break
    for each edge (u, v, w):
        if dist[u] is finite and dist[u] + w < dist[v]:
            report reachable negative cycle
```

Time: `O(VE)`; distance storage: `O(V)`. An early-stop flag improves practical behavior but does not change the worst-case bound.

**Example output** (source 0, five vertices): `0, 2, 7, 4, -2`; no reachable negative cycle. The graph contains negative edges, so Dijkstra is not appropriate.

## 13. Floyd-Warshall all-pairs shortest paths

Floyd-Warshall computes shortest-path distances between every ordered pair of vertices. It uses dynamic programming over the set of allowed intermediate vertices.

Let `Dᵏ[i][j]` be the shortest distance from `i` to `j` when only vertices `1..k` may be internal vertices. Then:

`Dᵏ[i][j] = min(Dᵏ⁻¹[i][j], Dᵏ⁻¹[i][k] + Dᵏ⁻¹[k][j])`.

Initialize `D[i][j]` with direct edge weights, `D[i][i]=0`, and infinity where no direct edge exists. For each intermediate vertex `k`, try every pair `(i,j)` and improve the path through `k`.

Time `O(V³)`; space `O(V²)`. Negative edges are allowed, but a negative cycle makes finite shortest-path distances undefined for affected pairs. After the algorithm, a negative diagonal value `D[i][i] < 0` indicates a negative cycle.

### Worked phone-line example

Suppose four exchanges have direct link costs:

| From / To | A | B | C | D |
|---|---:|---:|---:|---:|
| A | 0 | 3 | 10 | ∞ |
| B | ∞ | 0 | 2 | 8 |
| C | ∞ | ∞ | 0 | 1 |
| D | ∞ | ∞ | ∞ | 0 |

The best route A→D is A→B→C→D, cost `3 + 2 + 1 = 6`. Floyd-Warshall computes the best cost for every pair, not just one source.

::: {.callout .mistake}
**Common mistake:** Updating `k` in the innermost loop. The intermediate-vertex loop must be outermost for the standard in-place recurrence.
:::

## 14. Binomial coefficients

The binomial coefficient `C(n,r)` counts ways to choose `r` objects from `n` distinct objects. Pascal's identity is:

`C(n,r) = C(n-1,r-1) + C(n-1,r)`

with boundary conditions `C(n,0)=C(n,n)=1` and `C(n,r)=0` when `r<0` or `r>n`.

The DP table follows Pascal's triangle. A one-dimensional implementation updates `r` from right to left so values from the previous row are not overwritten before they are used.

For `n=5`, `r=2`, `C(5,2)=10`. Time is `O(nr)` and auxiliary space can be `O(r)`.

## 15. 0/1 Knapsack using DP

Given `n` items with weight `wᵢ`, profit `pᵢ` and capacity `W`, choose each item at most once to maximize total profit without exceeding capacity.

Define `DP[i][c]` as maximum profit using the first `i` items with capacity `c`.

Base cases: `DP[0][c]=0`, `DP[i][0]=0`.

Recurrence:

- If `wᵢ > c`: `DP[i][c] = DP[i-1][c]`.
- Otherwise: `DP[i][c] = max(DP[i-1][c], pᵢ + DP[i-1][c-wᵢ])`.

<figure>
<img src="diagrams/dp_knapsack.svg" alt="The two predecessor choices for a 0/1 knapsack dynamic programming state." />
<figcaption>Figure 4. A 0/1 knapsack state compares excluding and including the current item.</figcaption>
</figure>

### Computed table

Weights = `[2,3,4,5]`, profits = `[3,4,5,6]`, capacity = `5`.

| Items considered | c=0 | c=1 | c=2 | c=3 | c=4 | c=5 |
|---|---:|---:|---:|---:|---:|---:|
| none | 0 | 0 | 0 | 0 | 0 | 0 |
| item 1 | 0 | 0 | 3 | 3 | 3 | 3 |
| items 1–2 | 0 | 0 | 3 | 4 | 4 | 7 |
| items 1–3 | 0 | 0 | 3 | 4 | 5 | 7 |
| items 1–4 | 0 | 0 | 3 | 4 | 5 | 7 |

The optimum is 7, taking item 1 and item 2 (total weight 5). Time is `O(nW)` and table space is `O(nW)`. A rolling one-dimensional DP can reduce space to `O(W)` by iterating capacity downward. The algorithm is **pseudo-polynomial**: the running time depends on the numeric value `W`, not just the bit-length of `W`.

## 16. Optimal Binary Search Tree (OBST) — self-study

An OBST arranges ordered keys so that the expected search cost is minimized for known access probabilities. It includes successful-search probabilities `p₁..pₙ` for keys and unsuccessful-search probabilities `q₀..qₙ` for gaps between keys.

Let `e[i,j]` be the minimum expected cost for keys `i..j`. Let `w[i,j]` be the total probability mass in that interval, including unsuccessful-search gaps. Base case: `e[i,i-1]=q[i-1]`, `w[i,i-1]=q[i-1]`.

For every possible root `r` in `i..j`:

`e[i,j] = min_r (e[i,r-1] + e[r+1,j] + w[i,j])`.

The standard bottom-up algorithm takes `O(n³)` time and `O(n²)` storage. The executable example includes both the standard successful-and-unsuccessful probability form and a simplified successful-frequency-only form; do not confuse the two models.

For the classic five-key probability example, the standard expected cost is `2.75` comparisons under the convention that root depth is 1. The implementation asserts this value.

## 17. Branch & Bound

Branch & Bound is an exact optimization technique. It constructs a state-space tree of partial decisions and uses a valid bound to prune a node that cannot beat the best complete solution already found.

- **Branch:** create child states by making the next decision (for knapsack: take or skip the next item).
- **Bound:** estimate the best possible objective reachable below the state.
- **Incumbent:** best feasible complete solution found so far.
- **Prune:** if the node cannot improve the incumbent, stop expanding that node.

<figure>
<img src="diagrams/bnb_tree.svg" alt="Branch and bound state-space tree showing two children and a pruned node." />
<figcaption>Figure 5. A valid bound can eliminate a subtree without enumerating its leaves.</figcaption>
</figure>

### 17.1 FIFO, LIFO and Least-Cost (LC) node selection

| Strategy | Live-node structure | Search order | Typical property |
|---|---|---|---|
| FIFO | Queue | Breadth-first / level order | Can retain many nodes at shallow levels |
| LIFO | Stack | Depth-first | Often reaches a complete solution early; memory follows depth plus siblings |
| LC (least-cost / best-first) | Priority queue | Expand most promising bound first | Often prioritizes strong bounds; priority-queue operations add logarithmic overhead |

For a **maximization** problem such as profit, “most promising” means the largest upper bound. Some textbooks describe the corresponding minimization form as least-cost. The data structure and node-selection rule must be stated clearly.

All three strategies can return the same optimum when they use a correct bound and explore all non-pruned nodes. They may expand different numbers of states and use different memory.

### 17.2 0/1 Knapsack B&B upper bound

Sort items by decreasing profit/weight ratio. For a partial node, fill the remaining capacity with whole remaining items, then allow a fraction of the next item. The fractional value is an **upper bound** because the relaxed fractional problem cannot be worse than the original 0/1 restriction.

For a maximization problem, prune when `bound ≤ current_best_profit`. The bound is valid for positive item weights and the usual non-negative profit model. State assumptions before applying this rule.

**Executed comparison:** Four items, capacity 7. FIFO, LIFO and LC each returned profit 115. On this input the observed expanded-node counts were FIFO 8, LIFO 11 and LC 8. These counts are properties of this implementation and input, not a universal ranking.

### 17.3 Travelling Salesperson Problem (TSP)

TSP asks for a minimum-cost Hamiltonian cycle in a weighted graph. A branch-and-bound node stores the current partial tour, visited set, current endpoint and cost so far. The lower bound must never exceed the true minimum completion cost; otherwise pruning could discard the optimal tour.

The included C++ example solves a small complete symmetric instance using a lower bound formed from:

`cost so far + MST(unvisited) + minimum current-to-unvisited edge + minimum unvisited-to-start edge`.

This is an under-estimate for that stated complete, symmetric setting. The sample's optimal tour cost is 80. The general TSP search remains exponential/factorial in the worst case; a good bound improves pruning but does not create a polynomial worst-case guarantee.

### 17.4 Sum of subsets using B&B — self-study {.pagebreak}

For positive integers and target `M`, branch on include/exclude for the next number. Maintain the current sum and the sum of values not yet considered. Prune when:

- current sum exceeds `M`; no later positive value can bring it down; or
- current sum plus all remaining values is still less than `M`; even taking every remaining value cannot reach the target.

**Trace for target 30 and values `[5,10,12,13,15,18]`:**

| Decision prefix | Current sum | Bound check | Action |
|---|---:|---|---|
| `{}` | 0 | `0 + 73 ≥ 30` | Continue |
| `{5}` | 5 | `5 + 68 ≥ 30` | Continue |
| `{5,10}` | 15 | `15 + 58 ≥ 30` | Continue |
| `{5,10,15}` | 30 | Exact target reached | Report solution |
| `{5,10,18}` | 33 | `33 > 30` | Prune |

The executable example finds `[5,10,15]`. These are **feasibility bounds**, not objective-value bounds like the fractional upper bound used for knapsack maximization. Worst-case search remains `O(2ⁿ)` because every include/exclude combination may need to be considered.

---

# UNIT IV — Backtracking {#unit-iv}

## 18. Backtracking: principle and control abstraction

Backtracking incrementally constructs a candidate solution. If a partial candidate violates a constraint or cannot be extended to a solution, the algorithm undoes the last decision and tries another choice.

A partial state is **promising** if it may still lead to a complete valid solution. A state is **non-promising** if a constraint is already violated or no valid completion is possible.

```text
BACKTRACK(state):
    if state is a complete solution:
        report solution
        return
    for each legal next choice:
        apply choice
        if partial state is promising:
            BACKTRACK(updated state)
        undo choice
```

<figure>
<img src="diagrams/backtracking_tree.svg" alt="Backtracking state-space tree: one branch reaches a dead end and is undone; another continues." />
<figcaption>Figure 6. Backtracking abandons a non-promising partial assignment and restores the prior state.</figcaption>
</figure>

Backtracking is often exponential in the worst case because it may explore many combinations. Its practical value comes from early constraint checks and pruning. Time analysis should specify the branching factor and depth, not claim that pruning always makes it polynomial.

## 19. N-Queen problem

Place `N` queens on an `N×N` board so that no two queens share a row, column or diagonal. Place one queen per row. For each row, try each column and check whether it conflicts with an earlier queen.

With one queen per row, the state can store `col[row]`. A candidate at `(r,c)` conflicts with previous `(i,col[i])` if:

- `col[i] == c` (same column); or
- `abs(col[i] - c) == abs(i-r)` (same diagonal).

For `N=4`, one solution (0-based columns by row) is `[1,3,0,2]`:

| Row | Column | Reason |
|---:|---:|---|
| 0 | 1 | First legal choice in this solution |
| 1 | 3 | Not same column or diagonal as row 0 |
| 2 | 0 | Not attacked by earlier queens |
| 3 | 2 | Not attacked by earlier queens |

A straightforward upper bound is `O(N!)` placements when one column is chosen per row with columns not reused; diagonal pruning reduces explored branches. The code finds one solution, not all solutions.

## 20. Graph Coloring

Given a graph and `m` colors, assign one color to every vertex so adjacent vertices receive different colors. Backtracking processes vertices, tries colors, and rejects a color if any already-colored neighbour uses it.

The naive search has at most `m^V` assignments. Constraint checks and vertex-ordering heuristics can reduce the practical search. The problem is decision-oriented: the question is whether a valid coloring exists using at most `m` colors.

**Correctness:** Every complete assignment returned assigns one color to every vertex and passes every edge constraint. Completeness follows because the search tries every allowed color for each vertex unless a partial assignment is already invalid.

## 21. 0/1 Knapsack using Backtracking

For each item, branch into include and exclude. Reject a branch if its weight exceeds capacity. An optimistic profit bound (for example, the sum of all remaining positive profits) can prune branches that cannot beat the current best.

This is different from DP: DP merges repeated `(item index, remaining capacity)` states; backtracking explores a search tree and prunes infeasible or unpromising prefixes. Branch & Bound strengthens optimization pruning with a numeric upper bound.

Worst-case time is `O(2ⁿ)`. The included implementation assumes positive item weights and non-negative profits for its simple remaining-profit upper bound.

## 22. Hamiltonian Path and Hamiltonian Cycle

A Hamiltonian path visits every vertex exactly once. A Hamiltonian cycle does the same and returns to its starting vertex. They are not Eulerian: Hamiltonian concerns vertices; Eulerian concerns edges.

Backtracking maintains the current path and a visited array. At each step, append an unused vertex adjacent to the current endpoint. For a cycle, when all vertices are included, check the closing edge to the start.

The implementation tries all possible starting vertices for a Hamiltonian path. For a cycle, fixing vertex 0 as the start is sufficient because a cycle can be rotated to start at any of its vertices. A simple worst-case bound is `O(V!)` candidate vertex orders.

::: {.callout .mistake}
**Common mistake:** Reporting a Hamiltonian path when the final edge back to the start is missing. That is a path, not a cycle. Also do not confuse “visit each vertex once” with “use each edge once.”
:::

## 23. Sum of Subsets using Backtracking

Given positive integers and a target `M`, find a subset whose sum equals `M`. At each item, branch into include/exclude. Stop when the sum is exactly `M`; prune when the sum exceeds `M` (for positive values) or no items remain.

Example: values `[3,34,4,12,5,2]`, target 9. One found subset is `{3,4,2}`. Worst-case time is `O(2ⁿ)`.

The positive-input assumption matters: if negative numbers are allowed, the “current sum exceeds target” pruning is no longer generally safe.

## 24. Knight's Tour — self-study

A knight's tour is a sequence of knight moves that visits every square of a chessboard exactly once. It is a Hamiltonian path problem on a graph whose vertices are board squares and edges are legal knight moves. A closed tour additionally returns to the starting square.

Backtracking marks the current square, explores each unvisited legal move, and undoes the move if it leads to a dead end. Warnsdorff's rule orders candidate moves by the number of onward moves (fewest first); it is a heuristic ordering rule, not a proof that backtracking can never fail.

**Executed sample:** a 5×5 open tour was found and verified to contain each of 25 move numbers exactly once. The complete numbered board is printed by `examples/05_backtracking.cpp`.

---

# Practical workbook — all seven labs {#practical-workbook}

Run the complete C++ set from `examples/`:

```bash
cd examples
./run_tests.sh
```

The examples require a C++17 compiler. The large-integer multiplication example also requires the Boost Multiprecision header (`boost/multiprecision/cpp_int.hpp`).

**Executable source map.** The code is grouped by algorithm family to avoid duplicating implementations. Each file contains a `main()` test driver and assertions; `examples/run_tests.sh` compiles and runs the complete suite with C++17.

| Laboratory | Source file | Main implementation / verification |
|---|---|---|
| Lab 1 — large-integer multiplication | `examples/01_divide_conquer.cpp` | Grade-school and Karatsuba multiplication; 30-digit product assertion |
| Lab 2 — job sequencing | `examples/02_greedy.cpp` | Deadline scheduling and total-profit assertion |
| Lab 3 — 15+ room dungeon | `examples/02_greedy.cpp` | Dijkstra, unreachable-room handling and negative-edge guard |
| Lab 4 — Floyd–Warshall | `examples/03_dynamic_programming.cpp` | All-pairs matrix, infinity handling and path assertion |
| Lab 5 — B&B knapsack | `examples/04_branch_bound.cpp` | FIFO, LIFO and LC strategies compared with exhaustive reference cases |
| Lab 6 — Knight's Tour | `examples/05_backtracking.cpp` | 5×5 tour checks every square exactly once |
| Lab 7 — Hamiltonian path/cycle | `examples/05_backtracking.cpp` | Feasible path and cycle examples |

**Clean run:** from the pack root execute `bash examples/run_tests.sh`. Expected outputs and independent Python reference assertions are reproduced in the verification appendix. Compilation proves the test programs run on the listed compiler; it is not a complexity benchmark.

## Lab 1 — Multiply two 15+ digit numbers

**Objective:** Implement large-integer multiplication using Karatsuba-style divide and conquer.

**Input:** two non-negative decimal integers with at least 15 digits.  
**Method:** split each input into high/low halves; compute three recursive products; combine with powers of base 10.  
**Expected test:**

```text
x = 123456789012345
y = 987654321098765
product = 121932631137021071359549253925
```

**Complexity:** `Θ(n^(log₂3))` arithmetic operations in the digit model, plus the cost of the chosen big-integer representation. The practical implementation uses Boost `cpp_int`; built-in fixed-width integer multiplication would overflow for the example.

**Viva:** Why are three products enough? What is the recurrence? Why is the product cross-term `(a+b)(c+d)-ac-bd`?

## Lab 2 — Job sequencing with deadlines

**Objective:** Maximize total profit for unit-time jobs with deadlines.

**Expected output for the supplied five-job test:** profit `142`, schedule `J3 J1 J5` in slots 1, 2, 3.  
**Checks:** no slot contains two jobs; each selected job finishes by its deadline; the schedule contains no duplicate job; total profit equals the sum of scheduled profits.

**Viva:** Why schedule a chosen job in the latest free slot? What changes if job durations differ? Does the method remain valid if jobs have arbitrary processing times? (No; that is a different scheduling model.)

## Lab 3 — Dijkstra on a 15+ room dungeon

**Objective:** Find shortest distances from an entrance room in a weighted dungeon graph.

**Test setup:** 15 rooms, labels 0–14, non-negative corridor weights, room 14 unreachable from source 0.  
**Expected distances:** `0 4 3 5 9 8 14 16 20 22 25 26 31 33 -1`.

**Checks:** source distance is 0; every finite result can be supported by a path; unreachable rooms print `-1`; reject negative edge weights.

**Viva:** Why does Dijkstra require non-negative weights? What does relaxation do? What is the difference between adjacency-list and matrix complexity?

## Lab 4 — Floyd-Warshall phone-line problem

**Objective:** Find shortest paths between every pair of exchanges.

**Input model:** an adjacency matrix where `0` is the diagonal, a finite value is a direct call-link cost, and infinity means no direct link.  
**Expected check:** in the four-exchange example, A→D improves from direct infinity to cost 6 through A→B→C→D.

**Checks:** run all `k` intermediate stages; prevent infinity arithmetic overflow; detect negative cycles via a negative diagonal after completion if negative edges are allowed.

**Viva:** Why does the algorithm have three nested loops? What does the intermediate-vertex index mean? How does it differ from Bellman-Ford?

## Lab 5 — Branch & Bound 0/1 knapsack

**Objective:** Compare FIFO, LIFO and LC node selection with one valid upper bound.

**Executed sample:** capacity 7; profits returned by all three strategies are 115. Best item IDs are 2 and 3. Expanded nodes for this exact code/input: FIFO 8, LIFO 11, LC 8.

**Checks:** selected weight never exceeds capacity; fractional relaxation is an upper bound; prune only when the bound cannot improve the incumbent; compare optimum values, not only node counts.

**Viva:** What is a live node? What is an incumbent? Why is a fractional fill an upper bound for 0/1 knapsack?

## Lab 6 — Knight's Tour

**Objective:** Visit each square exactly once using legal knight moves.

**Executed sample:** 5×5 open tour from the top-left square. The code applies Warnsdorff ordering, backtracks if a candidate fails, and verifies the board contains each step `0..24` exactly once.

**Checks:** every move changes coordinates by `(±2,±1)` or `(±1,±2)`; no square repeats; all `N²` squares are visited. A closed tour needs an additional final-to-start move check.

**Viva:** Why is a knight's move represented as a graph edge? Is Warnsdorff's rule itself a correctness proof? What does the algorithm undo when it backtracks?

## Lab 7 — Hamiltonian path and cycle

**Objective:** Detect a path visiting every vertex once and separately detect a cycle visiting every vertex once and returning to its start.

**Checks:** try all starts for path detection; fix one start for cycle detection; verify every consecutive pair has an edge; require the closing edge only for a cycle.

**Viva:** Hamiltonian versus Eulerian; why can a cycle search fix vertex 0 as its start? What is the worst-case search order?

---

# Exam preparation {#exam-preparation}

## 25. Model long answers (7–8 marks)

Each answer below is written as an exam response, not merely a checklist. In an examination, reproduce the labelled table or state-space sketch neatly and show at least one intermediate calculation.

### Q1. Explain asymptotic notations with examples.

**Definition.** Asymptotic analysis describes how an algorithm's resource use grows as the input size becomes large. It suppresses machine-dependent constants and lower-order terms so that algorithms can be compared by their growth rates.

For eventually non-negative functions `f(n)` and `g(n)`:

| Notation | Formal condition | Meaning |
|---|---|---|
| `O(g(n))` | `∃ c>0,n₀: 0≤f(n)≤c·g(n)` for all `n≥n₀` | Upper bound |
| `Ω(g(n))` | `∃ c>0,n₀: 0≤c·g(n)≤f(n)` for all `n≥n₀` | Lower bound |
| `Θ(g(n))` | Both `O(g(n))` and `Ω(g(n))` | Tight bound |

**Worked example.** Let `f(n)=7n²+4n+20`. For `n≥1`, `4n≤4n²` and `20≤20n²`, so `f(n)≤31n²`; hence `f(n)=O(n²)`. Also `f(n)≥7n²`; hence `f(n)=Ω(n²)`. Therefore `f(n)=Θ(n²)`.

**Growth order:** `1 < log n < n < n log n < n² < n³ < 2ⁿ < n!` for sufficiently large `n` (with a fixed logarithm base greater than 1). A tight bound is stronger than simply writing an upper bound: `O(n²)` does not prove that the algorithm needs quadratic time.

**Conclusion.** Use `O` for an established upper bound, `Ω` for a lower bound and `Θ` when both match. Always state the input-size parameter and the case being analysed.

### Q2. Explain the Master Theorem and solve a recurrence.

**Purpose.** The Master Theorem estimates divide-and-conquer recurrences of the form

\[T(n)=aT(n/b)+f(n),\qquad a\ge1,\ b>1.\]

Here `a` is the number of recursive subproblems, `n/b` is the size of each subproblem, and `f(n)` is the non-recursive work performed at the current level. Compare `f(n)` with `n^{log_b a}`.

| Case | Condition (regularity assumptions apply to Case 3) | Result |
|---|---|---|
| 1 | `f(n)=O(n^{log_b a−ε})` for some `ε>0` | `Θ(n^{log_b a})` |
| 2 | `f(n)=Θ(n^{log_b a} log^k n)`, `k≥0` | `Θ(n^{log_b a} log^{k+1} n)` |
| 3 | `f(n)=Ω(n^{log_b a+ε})` and regularity `a f(n/b)≤c f(n)` for some `c<1` | `Θ(f(n))` |

**Worked example.** Solve `T(n)=2T(n/2)+n`, with `T(1)=Θ(1)`. We have `a=2`, `b=2`, so `n^{log₂2}=n`. The non-recursive work is `f(n)=n`, which matches Case 2 with `k=0`. Thus

\[T(n)=\Theta(n\log n).\]

A recursion tree explains the result: each level performs total work `n`, the subproblem size halves, and there are `log₂n` levels before the leaves. Therefore total internal work is `n log₂n`; leaf work is `Θ(n)`.

**Limitations.** The standard theorem does not directly apply to unequal subproblem sizes, recurrences with irregular terms, or many forms such as `T(n)=T(n−1)+n`. Use a recursion tree, substitution/induction or another theorem in those cases.

**Conclusion.** Identify `a`, `b` and `f(n)` first; compute `log_b a`; then verify the exact case and its assumptions before giving the bound.

### Q3. Explain P, NP, NP-Hard and NP-Complete.

These classes are defined for **decision problems** (problems whose answer is YES or NO).

- **P:** decision problems solvable by a deterministic algorithm in polynomial time.
- **NP:** decision problems for which every YES instance has a certificate verifiable in polynomial time. Equivalently, solvable by a nondeterministic polynomial-time machine.
- **NP-Hard:** a problem to which every problem in NP can be reduced in polynomial time. It need not itself be in NP or even be a decision problem.
- **NP-Complete:** a problem that is both in NP and NP-Hard.

The known inclusion is `P ⊆ NP`; whether `P = NP` remains an open problem. A polynomial-time reduction `A ≤p B` means a fast transformation that preserves YES/NO answers. If an NP-complete problem has a polynomial-time algorithm, every NP problem does too, so `P=NP`.

**Certificate example — Hamiltonian Cycle.** A certificate is an ordering of all vertices. A verifier checks that every vertex appears exactly once and each consecutive pair, including the final-to-first pair, is connected by an edge. These checks take polynomial time. This establishes membership in NP; NP-completeness additionally requires a hardness proof by reduction.

| Class | Must be in NP? | Polynomial algorithm known? |
|---|---|---|
| P | Yes | Yes, by definition |
| NP | Yes | Not necessarily known |
| NP-Hard | No | Not necessarily |
| NP-Complete | Yes | No polynomial algorithm known unless `P=NP` |

**Conclusion.** Do not say “NP means non-polynomial”. NP means polynomial-time verifiability of YES certificates. NP-hardness is about reductions; NP-completeness adds membership in NP.

### Q4. Explain Quick Sort with algorithm and complexity.

**Idea.** Quick Sort chooses a pivot and partitions the array so that elements on its left are no greater than the pivot and elements on its right are greater (for the Lomuto partition convention below). The pivot is then in its final sorted position; the algorithm recursively sorts the two sides.

**Lomuto partition (pivot = last element):**

1. Set `pivot=A[high]` and `i=low−1`.
2. Scan `j=low…high−1`.
3. If `A[j]≤pivot`, increment `i` and swap `A[i]` with `A[j]`.
4. Swap `A[i+1]` with the pivot and return `i+1`.

**Dry run.** For `[4,2,7,1,3]`, pivot `3`: the scan moves `2` and `1` to the left region. The final pivot swap gives `[2,1,3,4,7]`; pivot index is 2. Recursive calls then sort `[2,1]` and `[4,7]`.

**Correctness.** The partition loop maintains the invariant that `A[low…i]≤pivot` and `A[i+1…j−1]>pivot`. At termination, swapping the pivot into `i+1` places it between the two regions. The recursive calls correctly sort strictly smaller subarrays. By induction on subarray length, the full array is sorted.

| Case | Partition balance | Time |
|---|---|---|
| Best | Nearly equal halves | `Θ(n log n)` |
| Average (under suitable pivot/input assumptions) | Expected balanced progress | `Θ(n log n)` |
| Worst | One side has `n−1` elements repeatedly | `Θ(n²)` |

The recursion stack is `Θ(log n)` on balanced partitions and `Θ(n)` in the worst case for this simple recursive implementation. Randomized or median-based pivot strategies reduce the chance of pathological partitions but do not change the worst-case bound of ordinary Quick Sort.

**Conclusion.** Quick Sort is in-place apart from recursion-stack use and is often efficient in practice, but its pivot strategy determines whether the recursion stays balanced.

### Q5. Explain Dijkstra's single-source shortest-path algorithm.

**Problem.** Given a weighted directed or undirected graph with **non-negative edge weights**, find the minimum distance from one source vertex to every reachable vertex.

**Method.** Initialize `dist[source]=0` and all other distances to infinity. Insert the source into a min-priority queue. Repeatedly extract the vertex with the smallest tentative distance; for each outgoing edge `(u,v,w)`, test whether `dist[u]+w<dist[v]`. If so, update `dist[v]` and its queue entry. This operation is called **relaxation**.

**Why the greedy choice is safe.** When the smallest tentative vertex `u` is extracted, all remaining unsettled vertices have tentative distance at least `dist[u]`. Since every remaining edge weight is non-negative, a path reaching `u` through an unsettled vertex cannot improve `dist[u]`. Thus the distance of `u` is final. This argument fails with negative edges.

**Complexity.** With adjacency lists and a binary heap, the usual bound is `O((V+E)log V)`; with an adjacency matrix and linear minimum selection it is `O(V²)`. Unreachable vertices retain infinity; the dungeon lab prints `-1` for them.

**Comparison.** Dijkstra is generally faster when all edge weights are non-negative. Bellman–Ford allows negative edges and detects reachable negative cycles, but takes `O(VE)` time.

**Conclusion.** State the non-negative-weight precondition explicitly. A correct implementation must also ignore stale priority-queue entries or otherwise prevent them from causing redundant work.

### Q6. Explain Bellman–Ford and compare it with Dijkstra.

**Purpose.** Bellman–Ford computes single-source shortest paths even when some edges have negative weights. It can also detect a negative-weight cycle reachable from the source.

**Algorithm.** Initialize the source distance to zero and every other distance to infinity. Repeat `V−1` times: scan every edge `(u,v,w)` and, if `dist[u]` is finite and `dist[u]+w<dist[v]`, update `dist[v]`. Stop early if a full pass makes no change. Then scan all edges once more. If any edge can still be relaxed, a reachable negative cycle exists.

**Why `V−1` passes?** If there is no reachable negative cycle, a shortest path can be chosen simple: it does not repeat a vertex. A simple path has at most `V−1` edges. Each full pass propagates shortest-path information by at least one more edge, so after `V−1` passes all shortest distances are established.

| Property | Dijkstra | Bellman–Ford |
|---|---|---|
| Negative edges | Not supported | Supported |
| Reachable negative-cycle detection | No | Yes, extra pass |
| Typical adjacency-list time | `O((V+E)log V)` with heap | `O(VE)` |
| Main strategy | Greedy minimum tentative distance | Repeated edge relaxation |

**Conclusion.** Choose Dijkstra for non-negative weights when performance matters; choose Bellman–Ford when negative edges may occur or negative-cycle detection is required. Neither returns finite shortest distances for vertices affected by a reachable negative cycle.

### Q7. Explain 0/1 Knapsack using Dynamic Programming.

**Problem.** There are `n` items, each with weight `wᵢ` and value `vᵢ`. Choose each item either zero or one time so that total weight does not exceed capacity `W`, maximizing total value.

Define `DP[i][c]` as the maximum value obtainable using the first `i` items and capacity `c`.

**Base cases:** `DP[0][c]=0` for every `c`, and `DP[i][0]=0` for every `i`.

**Recurrence:**

\[
DP[i][c]=\begin{cases}
DP[i-1][c], & w_i>c,\\
\max(DP[i-1][c],\ v_i+DP[i-1][c-w_i]), & w_i\le c.
\end{cases}
\]

The first choice excludes item `i`; the second includes it once and uses only the previous row for the remaining capacity. Using the previous row is what enforces the 0/1 constraint.

**Worked example.** Items `(weight,value)=(2,3),(3,4),(4,5)`, capacity `W=5`. Feasible best choices are items 1+2 (weight 5, value 7), item 3 alone (value 5), item 2 alone (4), or item 1 alone (3). Optimum is 7.

**Complexity.** The table has `(n+1)(W+1)` states, each filled in constant time: `O(nW)` time and `O(nW)` space; a one-dimensional descending-capacity update reduces space to `O(W)`. The time is pseudo-polynomial because it depends on the numeric capacity `W`, not merely the number of bits needed to encode `W`.

**Conclusion.** Dynamic programming is correct because the optimal solution either includes the current item or excludes it, and each case reduces to an optimal smaller subproblem. Do not confuse this with fractional knapsack, which permits splitting items and has a greedy solution.

### Q8. Explain FIFO, LIFO and Least-Cost Branch & Bound.

**Definition.** Branch & Bound solves an optimization problem by exploring a state-space tree. A **live node** is generated but not yet expanded. An **incumbent** is the best feasible solution found so far. A **bound** estimates the best objective value that any completion of a node could achieve.

| Strategy | Live-node container | Exploration order |
|---|---|---|
| FIFO | Queue | First generated, first expanded (breadth-first) |
| LIFO | Stack | Last generated, first expanded (depth-first) |
| Least-Cost (LC) | Priority queue | Best bound / least estimated cost first |

For maximization, let `UB(node)` be a valid **upper bound**. If `UB(node)≤incumbent`, no descendant can improve the current solution, so the node can be pruned. For 0/1 knapsack, a common upper bound fills the remaining capacity fractionally after taking the node's fixed decisions, producing an optimistic value.

**Worked interpretation.** If the best feasible value currently is 90 and a node's valid upper bound is 84, every completion of that node is worth at most 84. Expanding it cannot improve 90; prune it. If the bound were 94, the node must remain live.

**Correctness and complexity.** An optimal solution is not lost when bounds are valid and only nodes unable to beat the incumbent are pruned. Worst-case node count remains exponential. FIFO, LIFO and LC change exploration order, memory behaviour and the number of nodes explored, not the problem's worst-case complexity class.

**Conclusion.** Clearly distinguish a feasible value (lower bound for maximization) from an optimistic upper bound. An invalid or overly optimistic bound can make pruning unsound.

### Q9. Explain Backtracking using the N-Queen problem.

**Problem.** Place `N` queens on an `N×N` chessboard so that no two queens attack one another. No two may share a row, column or diagonal.

**State representation.** Place exactly one queen per row. Let `x[r]` be the selected column in row `r`. A new choice `c` is safe if, for every earlier row `i`, `x[i]≠c` (different column) and `|x[i]−c|≠|i−r|` (different diagonal).

**Backtracking method.** Start at row zero. Try each column that passes the safety test. If a safe column is found, record it and recurse to the next row. If no column works, return to the previous row, undo its choice and try another column. A complete assignment of `N` rows is a solution.

**Example.** One valid four-queen arrangement, using zero-based columns, is `[1,3,0,2]`. The row placements are `(0,1),(1,3),(2,0),(3,2)`. Their columns are distinct and no pair has equal row and column distance, so no diagonal conflict exists.

**Correctness.** Every candidate placement is considered unless it already violates a constraint; an invalid prefix cannot be extended to a valid solution. The algorithm therefore explores all feasible completions and reports a solution whenever one exists. It can stop after the first solution or continue to enumerate all solutions.

**Complexity.** A simple row-by-row implementation has a factorial upper bound because each row tries unused columns, with pruning reducing practical work. Space is `O(N)` for the recursion and placement arrays, excluding output storage.

**Conclusion.** Backtracking is suitable for constraint-satisfaction problems: build a partial candidate, test whether it remains promising, recurse, and undo when it cannot lead to a solution.

### Q10. Differentiate Greedy, Dynamic Programming, Branch & Bound and Backtracking.

| Dimension | Greedy | Dynamic Programming | Branch & Bound | Backtracking |
|---|---|---|---|---|
| Core action | Commit to a locally safe choice | Solve and reuse subproblems | Explore optimisation states, prune by objective bound | Explore feasible assignments, undo invalid choices |
| State memory | Usually little | Table/cache of subproblems | Live-node queue/stack/priority queue and incumbent | Current partial assignment / recursion path |
| Proof obligation | Greedy-choice property, often by exchange argument | Optimal substructure and correct recurrence | Bound must be valid; all non-pruned regions explored | Pruning must reject only prefixes with no valid completion |
| Objective | Often optimization | Optimization / counting / decision | Optimization | Usually feasibility or enumeration; can optimize with added bound |
| Syllabus examples | Fractional knapsack, job sequencing, Dijkstra | Bellman–Ford, Floyd–Warshall, 0/1 knapsack | 0/1 knapsack, TSP | N-Queen, graph coloring, Hamiltonian cycle |

**Example distinction — knapsack.** Fractional knapsack sorts by value/weight and takes a fraction of the last item (greedy). 0/1 knapsack cannot split items, so dynamic programming explores capacity/item states. Branch & Bound uses an upper bound to discard state-space subtrees that cannot beat the incumbent. Backtracking explores include/exclude choices and prunes infeasible or non-promising partial choices.

**Conclusion.** The names are not interchangeable. Choose a paradigm from the problem's structure and state the condition that makes its pruning or choice rule correct.

## 26. Common mistakes and troubleshooting

| Mistake / symptom | Why it fails | Correction |
|---|---|---|
| Calling O a tight bound | O only gives an upper bound | Use Θ when matching upper and lower bounds are proved |
| Applying Master Theorem to `T(n-1)` | Its subproblem-size pattern does not fit | Use expansion or substitution |
| Saying NP means “not polynomial” | Incorrect interpretation | Explain certificates verifiable in polynomial time |
| Reducing new problem to known NP-Complete problem | Wrong direction for proving NP-Hardness | Reduce known NP-Complete problem to new problem |
| Binary search on unsorted data | Half-discard property is invalid | Sort first or use a suitable search method |
| Assuming quicksort always has `n log n` | Poor pivots can yield `n²` | State best/average/worst case and pivot model |
| Using greedy density for 0/1 knapsack | Fractional exchange argument does not apply | Use DP or Branch & Bound |
| Running Dijkstra with negative edges | Finalization proof fails | Use Bellman-Ford or another suitable method |
| Omitting the extra Bellman-Ford pass | Misses negative-cycle detection | Relax once more after `V-1` passes |
| Putting Floyd-Warshall `k` innermost | Breaks the intermediate-vertex DP invariant | Put `k` outermost |
| Updating 0/1 knapsack 1D capacity upward | Same item can be reused | Iterate capacity downward |
| Pruning B&B with a non-conservative bound | Can prune the optimal branch | Prove the bound is optimistic for maximization / pessimistic for minimization |
| Confusing Hamiltonian and Eulerian | One concerns vertices, one edges | State the visited object explicitly |
| Subset-sum prune with negative values | Current sum can later decrease | Use non-negative-input assumption or a different bound |
| Treating Knight's Tour heuristic as proof | A heuristic only orders choices | Keep backtracking and validate all squares/moves |

## 27. Revision tables

### Algorithm complexity summary

| Algorithm | Paradigm | Time | Auxiliary space / notes |
|---|---|---:|---|
| Binary search | Divide & Conquer | `Θ(log n)` | `Θ(1)` iterative; `Θ(log n)` recursive |
| Quick Sort | Divide & Conquer | Average `Θ(n log n)`; worst `Θ(n²)` | Stack `Θ(log n)` average; `Θ(n)` worst |
| Merge Sort | Divide & Conquer | `Θ(n log n)` | `Θ(n)` array auxiliary |
| Karatsuba | Divide & Conquer | `Θ(n^1.585)` digit operations | Recursion / big-integer storage |
| Fractional knapsack | Greedy | `Θ(n log n)` | Sorting storage depends on implementation |
| Job sequencing | Greedy | `O(n log n + n α(D))` with DSU | `O(D)` slots/DSU |
| Dijkstra | Greedy | `O((V+E) log V)` with binary heap | `O(V+E)` graph + distance data |
| Kruskal MST | Greedy | `O(E log E)` | DSU `O(V)` |
| Bellman-Ford | DP-style relaxation | `O(VE)` | `O(V)` distance array |
| Floyd-Warshall | DP | `O(V³)` | `O(V²)` |
| Binomial coefficients | DP | `O(nr)` | `O(r)` with rolling row |
| 0/1 knapsack | DP | `O(nW)` | `O(nW)` or `O(W)` |
| OBST | DP | `O(n³)` standard form | `O(n²)` |
| 0/1 knapsack B&B | Branch & Bound | Worst-case `O(2ⁿ)` | Depends on live-node strategy |
| TSP B&B | Branch & Bound | Exponential / factorial worst case | Priority queue / partial tours |
| N-Queen | Backtracking | Exponential; `O(N!)` simple upper bound | `O(N)` placement state |
| Graph coloring | Backtracking | `O(m^V)` naive upper bound | `O(V)` assignments + graph |
| Hamiltonian path/cycle | Backtracking | `O(V!)` simple upper bound | `O(V)` path/visited state |
| Sum of subsets | Backtracking | `O(2ⁿ)` | `O(n)` recursion/path |
| Knight's Tour | Backtracking | Exponential worst case | `O(N²)` board + recursion |

### Paradigm selection guide

| If the problem... | Consider | Check before choosing |
|---|---|---|
| Splits into independent smaller copies | Divide & Conquer | Is combining efficient? |
| Has a provably safe local decision | Greedy | Can you prove exchange/cut property? |
| Repeats the same subproblems | Dynamic Programming | Can you define a finite state and recurrence? |
| Seeks an optimum over many combinations | Branch & Bound | Can you compute a valid objective bound? |
| Builds a constrained assignment | Backtracking | Can invalid prefixes be rejected early? |

### Proof techniques to remember

| Technique | Typical use |
|---|---|
| Loop invariant | Binary search, partition correctness |
| Induction | Recursive algorithm correctness, DP recurrence |
| Exchange argument | Fractional knapsack, scheduling proofs |
| Cut property | Minimum spanning tree algorithms |
| Path-length induction | Bellman-Ford / shortest paths |
| Intermediate-set induction | Floyd-Warshall |
| Bound validity | Branch & Bound pruning correctness |
| Soundness + completeness | Backtracking enumeration |

---

# Verification, changelog and references {#verification}

## Verification results

**Compiler:** g++ 14.2.0 · `-std=c++17 -O2 -Wall -Wextra -pedantic`  
**Python:** 3.13.5 · standard library only for reference verification.  
**Boost:** Boost Multiprecision header available for arbitrary-precision Karatsuba example.

### Executed C++ test outputs

The test runner compiled five independent C++17 programs and executed their assertions. It also performed 100 deterministic random sorting comparisons, 80 independent small-knapsack checks and 25 cross-strategy Branch & Bound checks.

```text
=== 01_divide_conquer ===
binary_search(16) index = 4; missing key = -1
quick_sort = -3 0 1 4 7 9 12 
merge_sort matches quick_sort = true (100 deterministic random cases)
Karatsuba product = 121932631137021071359549253925
All divide-and-conquer assertions passed.
=== 02_greedy ===
Fractional knapsack maximum value = 240
Job sequencing profit = 142; slots = 3 1 5 
Dijkstra from room 0: 0 4 3 5 9 8 14 16 20 22 25 26 31 33 -1 (unreachable = -1)
Kruskal MST weight = 7
Negative-edge Dijkstra guard = passed
All greedy assertions passed.
=== 03_dynamic_programming ===
Bellman-Ford distances from 0 = 0 2 7 4 -2 
Bellman-Ford reachable negative cycle = false; detection test = passed
Floyd-Warshall distance 0 -> 3 = 6
C(5,2) = 10
0/1 knapsack optimum = 7 (items indexed from 0: 0 1 )
OBST successful-frequency cost = 142
OBST standard expected cost (p and q) = 2.75
80 randomized 0/1-knapsack cross-checks = passed
All dynamic-programming assertions passed.
=== 04_branch_bound ===
0/1 knapsack B&B profits: FIFO=115, LIFO=115, LC=115
Best selected item IDs = 2 3 
Expanded nodes: FIFO=8, LIFO=11, LC=8
25 deterministic knapsack cases cross-checked across FIFO/LIFO/LC = passed
B&B subset sum target 30 found = 5 10 15 
TSP least-cost B&B optimal tour cost = 80
All branch-and-bound assertions passed.
=== 05_backtracking ===
4-Queens first solution columns (row 0..3) = 1 3 0 2 
Graph coloring with 3 colors = 1 2 3 2 
Subset sum target 9 found using = 2 4 3 
Backtracking 0/1 knapsack maximum profit = 7
Hamiltonian path exists = true; Hamiltonian cycle exists = true
5x5 Knight's Tour covers all 25 squares = true
0	19	8	13	2	
9	14	1	18	23	
20	7	22	3	12	
15	10	5	24	17	
6	21	16	11	4	
All backtracking assertions passed.
Independent Python verification: PASS
T(n)=2T(n/2)+n, T(1)=1, n=16 -> 80
T(n)=T(n/2)+1, T(1)=1, n=16 -> 5
T(n)=T(n-1)+n, T(1)=1, n=10 -> 55
T(n)=3T(n/2)+n, T(1)=1, n=16 -> 211
C(5,2) -> 10
0/1 knapsack example -> 7
Fractional knapsack example -> 240
Floyd-Warshall distance 0->3 -> 6
Dijkstra 15-room distances -> [0, 4, 3, 5, 9, 8, 14, 16, 20, 22, 25, 26, 31, 33, inf]
0/1 knapsack DP rows -> [[0, 0, 0, 0, 0, 0], [0, 0, 3, 3, 3, 3], [0, 0, 3, 4, 4, 7], [0, 0, 3, 4, 5, 7], [0, 0, 3, 4, 5, 7]]
Quicksort first partition -> [3, 1, 0, 4, 7, 12, 9]; pivot index = 3
Branch-and-bound knapsack exhaustive optimum -> 115
TSP exhaustive optimum -> 80
All independent assertions passed.
```

### Independent Python checks

`examples/verify_reference.py` independently computes recurrence values, 0/1 and fractional knapsack examples, Floyd-Warshall, Dijkstra's 15-room distance vector, brute-force knapsack optimum, TSP optimum and the quicksort first-partition trace. All assertions passed.

## Changelog

| Version | Changes |
|---|---|
| 2.0 · 21 Dec 2026 | Rebuilt using the educational-PDF skill; replaced answer outlines with 10 complete model answers, mapped all lab code files, expanded practical workbook navigation, included machine-generated coverage evidence, and performed full-page rendering and inspection. |
| 1.0 | Initial DAA guide; all units, six self-study topics and seven labs mapped; C++17 examples written and executed; independent Python checks added; diagrams rendered to static SVG; PDF bookmarks and metadata added. |
| 1.0 QA corrections | Corrected the Dijkstra lab's expected final reachable distance to 33; corrected the B&B knapsack optimum to 115 after execution; fixed an infeasible-state update in the backtracking knapsack code; updated Hamiltonian-path search to try every possible start; added standard OBST `p` and `q` model; added B&B subset-sum implementation. |

## Limitations and assumptions register

| Item | Treatment |
|---|---|
| Original PCCOE syllabus PDF | Not supplied; coverage uses the supplied transcription and course prompt |
| Language/tool choice | C++17 selected for examples because the prompt permits C++; tested with g++ 14.2.0 |
| Large integers | Boost Multiprecision header required by the Karatsuba sample |
| Greedy knapsack | Interpreted as fractional knapsack; 0/1 knapsack is explicitly treated under DP and B&B |
| Job sequencing | Assumes unit-time jobs and profit earned only by finishing by deadline |
| Dijkstra | Requires non-negative edge weights |
| B&B TSP code | Demonstration for a complete, symmetric cost matrix; lower bound and assumptions are stated in the code |
| Knight's Tour | Executed 5×5 open tour with Warnsdorff move ordering; not a closed-tour guarantee |
| Historical NPTEL code `noc19_cs47` | Listed in the supplied course prompt; exact archived page was not independently located during this build |

## References — sources used

1. MIT OpenCourseWare, **6.006 Introduction to Algorithms**, Spring 2020, lecture notes (sorting, graph algorithms, Bellman-Ford, Dijkstra, dynamic programming, complexity). <https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/>
2. MIT OpenCourseWare, **6.046J Introduction to Algorithms**, Fall 2005, reading schedule (asymptotic notation, recurrences, substitution, Master Method, divide and conquer, quicksort). <https://ocw.mit.edu/courses/6-046j-introduction-to-algorithms-sma-5503-fall-2005/pages/readings/>
3. NPTEL, **Design and Analysis of Algorithms**, Chennai Mathematical Institute course, course outline and lessons (asymptotic analysis, sorting, dynamic programming, Bellman-Ford, Floyd-Warshall, intractability). <https://nptel.ac.in/courses/106106131>
4. Cornell University, **Using the Substitution and Master Methods**, CS 3110 recitation notes. <https://www.cs.cornell.edu/courses/cs3110/2011sp/Recitations/rec19.htm>
5. Clay Mathematics Institute, **P vs NP**, official Millennium Problem description and status. <https://www.claymath.org/millennium/p-vs-np/>
6. University of Illinois Urbana-Champaign, **P, NP, and NP-Hardness**, CS/ECE 374 lecture notes (definitions and reductions). <https://courses.grainger.illinois.edu/cs374al1/fa2026/lectures/NP-hardness.html>
7. Stephen A. Cook, **The Complexity of Theorem-Proving Procedures**, Proceedings of STOC 1971, pp. 151–158. <https://apice.unibo.it/bin/view/Publication/TheoremprovingStoc1971>
8. E. W. Dijkstra, **A Note on Two Problems in Connexion with Graphs**, *Numerische Mathematik*, 1, 269–271 (1959). <https://www.cs.utexas.edu/~EWD/ewd08xx/EWD841a.PDF>
9. A. A. Karatsuba and Yu. Ofman, **Multiplication of Multidigit Numbers on Automata**, *Soviet Physics Doklady*, 7(7), 1963 (paper presented in 1962). <https://www.researchgate.net/profile/Anatolii_Karatsuba/publication/234346907_Multiplication_of_Multidigit_Numbers_on_Automata/links/00b495357e64391356000000.pdf>
10. P. K. Pandya, IIT Bombay, **Karatsuba Algorithm**, DAA lecture notes. <https://www.cse.iitb.ac.in/~pandya58/cs218m/Lect7ann.pdf>
11. Sercan Kulcu, **Advanced Algorithms: Branch and Bound**, lecture notes (FIFO, LIFO and best-first node-selection discussion). <https://sercankulcu.github.io/files/advanced_algorithms/notes/Chapter_05_Branch_and_Bound_Lecture_Notes.html>
12. George Washington University, **Algorithms Module 9**, Floyd-Warshall dynamic-programming recurrence notes. <https://www2.seas.gwu.edu/~simhaweb/alg/modules/module9/module9.html>
13. University of California, Davis, **NP-Completeness and Reductions**, Theory of Computation notes (certificate verification and Hamiltonian-path example). <https://web.cs.ucdavis.edu/~doty/ecs120slides/08b_NP-Completeness-deck.html>
14. University of Stony Brook, **Dynamic Programming**, knapsack recurrence and DP-state notes. <https://www3.cs.stonybrook.edu/~pramod.ganapathi/doc/algorithms/dynamicprogramming.html>

### Course-recommended textbooks from the supplied prompt

- Ellis Horowitz and Sartaj Sahni, *Fundamentals of Computer Algorithms*.
- Gilles Brassard and Paul Bratley, *Fundamentals of Algorithmics*.
- Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest and Clifford Stein, *Introduction to Algorithms*, 4th edition.
- Michael T. Goodrich and Roberto Tamassia, *Algorithm Design and Applications* / relevant algorithm-design text.
- Parag Dave, *Design and Analysis of Algorithms*.

These books are listed because they appear in the supplied course prompt. The web-linked references above are the sources directly consulted during this guide's preparation.
