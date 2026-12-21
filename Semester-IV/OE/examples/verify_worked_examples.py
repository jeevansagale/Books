#!/usr/bin/env python3
"""Reproducible numerical checks for the BSH24OE07 Computational Techniques guide.

Uses NumPy/SciPy for numerical evaluation and independent optimization checks.
The MODI implementation is intentionally small and intended for the guide's
non-degenerate 3x3 transportation example, not as a production solver.
"""
from __future__ import annotations
import math
import textwrap
import numpy as np
from scipy import stats
from scipy.optimize import linear_sum_assignment, linprog

np.set_printoptions(precision=4, suppress=True)

def report(line: str) -> None:
    """Print a wrapped report line so the captured PDF transcript stays in-page."""
    print(textwrap.fill(line, width=88, break_long_words=False,
                        break_on_hyphens=False, subsequent_indent="  "))


# ---------------------------------------------------------------------------
# Unit I: descriptive statistics, correlation/regression and curve fitting
# ---------------------------------------------------------------------------
data = np.array([2, 4, 4, 4, 5, 5, 7, 9], dtype=float)
mean = float(data.mean())
mu2 = float(np.mean((data - mean) ** 2))
mu3 = float(np.mean((data - mean) ** 3))
mu4 = float(np.mean((data - mean) ** 4))
sd_pop = math.sqrt(mu2)
sd_sample = float(data.std(ddof=1))
cv = sd_pop / mean * 100
skew = mu3 / sd_pop**3
beta2 = mu4 / sd_pop**4
excess_kurtosis = beta2 - 3
assert (mean, mu2, sd_pop, cv) == (5.0, 4.0, 2.0, 40.0)
assert math.isclose(skew, 0.65625, abs_tol=1e-12)
assert math.isclose(beta2, 2.78125, abs_tol=1e-12)

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([2, 4, 5, 4, 5], dtype=float)
slope, intercept = np.polyfit(x, y, 1)
r = float(np.corrcoef(x, y)[0, 1])
assert math.isclose(intercept, 2.2, abs_tol=1e-12)
assert math.isclose(slope, 0.6, abs_tol=1e-12)
assert math.isclose(r, math.sqrt(0.6), abs_tol=1e-12)

x_par = np.array([0, 1, 2, 3], dtype=float)
y_par = np.array([1, 2, 5, 10], dtype=float)
parabola = np.polyfit(x_par, y_par, 2)
assert np.allclose(parabola, [1, 0, 1], atol=1e-10)

x_exp = np.array([0, 1, 2], dtype=float)
y_exp = np.array([2, 6, 18], dtype=float)
exp_line = np.polyfit(x_exp, np.log(y_exp), 1)
exp_a = math.exp(exp_line[1])
exp_b = math.exp(exp_line[0])
assert math.isclose(exp_a, 2.0, abs_tol=1e-12)
assert math.isclose(exp_b, 3.0, abs_tol=1e-12)

# Unit II: probability, binomial, Poisson, normal
p_union = 0.5 + 0.4 - 0.2
p_b_given_a = 0.2 / 0.5
p_a_given_b = 0.2 / 0.4
p_binom = float(stats.binom.pmf(2, 5, 0.2))
p_poisson = float(stats.poisson.pmf(2, 3))
p_normal = float(stats.norm.cdf(1) - stats.norm.cdf(-1))
normal_cdf_1 = float(stats.norm.cdf(1))
assert math.isclose(p_union, 0.7)
assert math.isclose(p_b_given_a, 0.4)
assert math.isclose(p_a_given_b, 0.5)
assert math.isclose(p_binom, 0.2048, abs_tol=1e-12)
assert math.isclose(p_poisson, math.exp(-3) * 4.5, abs_tol=1e-12)
assert math.isclose(p_normal, 0.6826894921370859, abs_tol=1e-12)

# Unit III: confidence intervals and hypothesis tests
z_stat = (52 - 50) / (12 / math.sqrt(36))
z_p = float(2 * stats.norm.sf(abs(z_stat)))
z_ci = (52 - 1.96 * 12 / 6, 52 + 1.96 * 12 / 6)
assert math.isclose(z_stat, 1.0)
assert math.isclose(z_p, 0.31731050786291415, abs_tol=1e-12)
assert np.allclose(z_ci, [48.08, 55.92])

# Nine observations with x-bar = 22.5 and sample s = 3 exactly.
t_sample = np.array([19.5, 25.5, 19.5, 25.5, 19.5, 25.5, 19.5, 25.5, 22.5])
t_result = stats.ttest_1samp(t_sample, popmean=20)
t_ci = stats.t.interval(0.95, df=8, loc=float(t_sample.mean()), scale=float(t_sample.std(ddof=1) / math.sqrt(len(t_sample))))
assert math.isclose(float(t_sample.mean()), 22.5)
assert math.isclose(float(t_sample.std(ddof=1)), 3.0)
assert math.isclose(float(t_result.statistic), 2.5, abs_tol=1e-12)
assert math.isclose(float(t_result.pvalue), 0.03694203771362412, abs_tol=1e-12)
assert np.allclose(t_ci, [20.1939958648, 24.8060041352], atol=1e-9)

observed = np.array([[30, 20], [10, 40]])
chi_result = stats.chi2_contingency(observed, correction=False)
chi_stat = float(chi_result.statistic)
chi_p = float(chi_result.pvalue)
expected = chi_result.expected_freq
assert math.isclose(chi_stat, 16.666666666666668, abs_tol=1e-12)
assert math.isclose(chi_p, 4.455709060405612e-05, rel_tol=1e-10)
assert np.allclose(expected, [[20, 30], [20, 30]])

anova_groups = [np.array([8, 9, 6, 7]), np.array([5, 4, 6, 5]), np.array([10, 12, 9, 11])]
anova_result = stats.f_oneway(*anova_groups)
assert math.isclose(float(anova_result.statistic), 22.75, abs_tol=1e-12)
assert math.isclose(float(anova_result.pvalue), 0.00030220874840177506, rel_tol=1e-10)

# Unit IV: transportation methods
C = np.array([[19, 30, 50], [70, 30, 40], [40, 8, 70]], dtype=float)
supply = [7, 9, 18]
demand = [5, 8, 21]

def north_west_corner(supply_in: list[int], demand_in: list[int]) -> np.ndarray:
    s, d = supply_in.copy(), demand_in.copy()
    m, n = len(s), len(d)
    alloc = np.zeros((m, n), dtype=float)
    i = j = 0
    while i < m and j < n:
        q = min(s[i], d[j])
        alloc[i, j] = q
        s[i] -= q
        d[j] -= q
        if s[i] == 0 and d[j] == 0:
            i += 1
            j += 1
        elif s[i] == 0:
            i += 1
        else:
            j += 1
    return alloc

def least_cost(supply_in: list[int], demand_in: list[int], cost: np.ndarray) -> np.ndarray:
    s, d = supply_in.copy(), demand_in.copy()
    m, n = cost.shape
    alloc = np.zeros((m, n), dtype=float)
    active_r, active_c = set(range(m)), set(range(n))
    while active_r and active_c:
        _, i, j = min((cost[i, j], i, j) for i in active_r for j in active_c)
        q = min(s[i], d[j])
        alloc[i, j] = q
        s[i] -= q
        d[j] -= q
        if s[i] == 0:
            active_r.remove(i)
        if d[j] == 0:
            active_c.remove(j)
    return alloc

def vogel(supply_in: list[int], demand_in: list[int], cost: np.ndarray) -> np.ndarray:
    s, d = supply_in.copy(), demand_in.copy()
    m, n = cost.shape
    alloc = np.zeros((m, n), dtype=float)
    active_r, active_c = set(range(m)), set(range(n))
    while active_r and active_c:
        candidates = []
        for i in active_r:
            values = sorted(cost[i, j] for j in active_c)
            penalty = values[1] - values[0] if len(values) > 1 else values[0]
            candidates.append((penalty, "r", i))
        for j in active_c:
            values = sorted(cost[i, j] for i in active_r)
            penalty = values[1] - values[0] if len(values) > 1 else values[0]
            candidates.append((penalty, "c", j))
        _, kind, k = max(candidates, key=lambda v: (v[0], v[1] == "r", -v[2]))
        if kind == "r":
            i = k
            j = min(active_c, key=lambda j: (cost[i, j], j))
        else:
            j = k
            i = min(active_r, key=lambda i: (cost[i, j], i))
        q = min(s[i], d[j])
        alloc[i, j] = q
        s[i] -= q
        d[j] -= q
        if s[i] == 0:
            active_r.remove(i)
        if d[j] == 0:
            active_c.remove(j)
    return alloc

def modi(cost: np.ndarray, initial: np.ndarray):
    """MODI for a non-degenerate transportation basis with a unique leaving cell."""
    alloc = initial.astype(float).copy()
    history = []
    m, n = cost.shape
    for _ in range(20):
        basics = [(i, j) for i in range(m) for j in range(n) if alloc[i, j] > 1e-9]
        if len(basics) != m + n - 1:
            raise ValueError("Degenerate basis: add an independent epsilon basic cell.")
        u, v = [None] * m, [None] * n
        u[0] = 0.0
        changed = True
        while changed:
            changed = False
            for i, j in basics:
                if u[i] is not None and v[j] is None:
                    v[j] = cost[i, j] - u[i]
                    changed = True
                elif v[j] is not None and u[i] is None:
                    u[i] = cost[i, j] - v[j]
                    changed = True
        if any(value is None for value in u + v):
            raise ValueError("Basic cells do not form a connected tree.")
        reduced = cost - np.array(u)[:, None] - np.array(v)[None, :]
        for i, j in basics:
            reduced[i, j] = np.nan
        current_cost = float(np.sum(alloc * cost))
        if np.nanmin(reduced) >= -1e-9:
            history.append((alloc.copy(), u.copy(), v.copy(), reduced.copy(), current_cost, None, None, None))
            return alloc, history
        enter = tuple(int(v) for v in np.unravel_index(np.nanargmin(reduced), reduced.shape))
        # Basic cells form a spanning tree in a bipartite row/column graph.
        adj = {k: [] for k in range(m + n)}
        for i, j in basics:
            adj[i].append((m + j, (i, j)))
            adj[m + j].append((i, (i, j)))
        stack = [(enter[0], [enter[0]], [])]
        path = None
        goal = m + enter[1]
        while stack:
            node, visited, edges = stack.pop()
            if node == goal:
                path = edges
                break
            for nxt, cell in adj[node]:
                if nxt not in visited:
                    stack.append((nxt, visited + [nxt], edges + [cell]))
        if path is None or len(path) % 2 != 1:
            raise ValueError("Unable to construct an alternating closed loop.")
        cycle = [enter] + path
        plus, minus = cycle[::2], cycle[1::2]
        theta = min(alloc[i, j] for i, j in minus)
        history.append((alloc.copy(), u.copy(), v.copy(), reduced.copy(), current_cost, tuple(cycle), enter, theta))
        for i, j in plus:
            alloc[i, j] += theta
        for i, j in minus:
            alloc[i, j] -= theta
        if sum(abs(alloc[i, j]) < 1e-9 for i, j in minus) != 1:
            raise ValueError("Degenerate MODI pivot; explicit epsilon-basis handling required.")
    raise RuntimeError("MODI did not converge within iteration limit.")

nwc = north_west_corner(supply, demand)
lcm = least_cost(supply, demand, C)
vam = vogel(supply, demand, C)
nwc_cost = float(np.sum(nwc * C))
lcm_cost = float(np.sum(lcm * C))
vam_cost = float(np.sum(vam * C))
assert np.array_equal(nwc, [[5, 2, 0], [0, 6, 3], [0, 0, 18]])
assert math.isclose(nwc_cost, 1715.0)
expected_opt = np.array([[5, 0, 2], [0, 0, 9], [0, 8, 10]], dtype=float)
assert np.array_equal(lcm, expected_opt) and np.array_equal(vam, expected_opt)
assert math.isclose(lcm_cost, 1319.0) and math.isclose(vam_cost, 1319.0)
modi_solution, modi_history = modi(C, nwc)
assert np.array_equal(modi_solution, expected_opt)
assert [round(step[4], 6) for step in modi_history] == [1715.0, 1403.0, 1319.0]
# Independent LP formulation: row supplies and column demands as equality constraints.
m, n = C.shape
Aeq, beq = [], []
for i in range(m):
    row = np.zeros((m, n)); row[i, :] = 1
    Aeq.append(row.ravel()); beq.append(supply[i])
for j in range(n):
    row = np.zeros((m, n)); row[:, j] = 1
    Aeq.append(row.ravel()); beq.append(demand[j])
lp = linprog(C.ravel(), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=(0, None), method="highs")
assert lp.success and math.isclose(float(lp.fun), 1319.0, abs_tol=1e-8)

# Unbalanced transportation illustration: add dummy demand for excess supply.
excess_supply, total_demand = sum([20, 30]), sum([10, 25])
dummy_demand = excess_supply - total_demand
assert dummy_demand == 15

# Hungarian method: row reduction, column reduction, line cover and adjustment.
assignment_cost = np.array([[15, 18, 16], [3, 18, 17], [3, 19, 15]], dtype=float)
row_reduced = assignment_cost - assignment_cost.min(axis=1)[:, None]
col_reduced = row_reduced - row_reduced.min(axis=0)[None, :]
assert np.array_equal(row_reduced, [[0, 3, 1], [0, 15, 14], [0, 16, 12]])
assert np.array_equal(col_reduced, [[0, 0, 0], [0, 12, 13], [0, 13, 11]])
smallest_uncovered = 11.0
adjusted = col_reduced.copy()
adjusted[1:, 1:] -= smallest_uncovered
adjusted[0, 0] += smallest_uncovered  # intersection of the covering row and column
assert np.array_equal(adjusted, [[11, 0, 0], [0, 1, 2], [0, 2, 0]])
rows, cols = linear_sum_assignment(assignment_cost)
assignment_total = float(assignment_cost[rows, cols].sum())
assignment = list(zip((rows + 1).tolist(), (cols + 1).tolist()))
assert assignment == [(1, 2), (2, 1), (3, 3)]
assert math.isclose(assignment_total, 36.0)

# Practice set answers (computed independently and asserted).
practice_stats = np.array([5, 7, 9, 11], dtype=float)
assert math.isclose(float(practice_stats.mean()), 8.0)
assert math.isclose(float(practice_stats.std()), math.sqrt(5), abs_tol=1e-12)
practice_t = stats.ttest_1samp([6, 7, 9, 8, 10], popmean=7)
assert math.isclose(float(practice_t.statistic), math.sqrt(2), abs_tol=1e-12)
assert math.isclose(float(practice_t.pvalue), 0.2301996410804989, abs_tol=1e-12)
practice_chi = stats.chi2_contingency([[18, 12], [12, 18]], correction=False)
assert math.isclose(float(practice_chi.statistic), 2.4, abs_tol=1e-12)
practice_anova = stats.f_oneway([4, 5, 6], [6, 7, 8], [8, 9, 10])
assert math.isclose(float(practice_anova.statistic), 12.0, abs_tol=1e-12)

# Additional 10-per-unit problem-bank checks.
# Unit I
u1a = np.array([4, 6, 7, 8, 10], dtype=float)
assert (float(u1a.mean()), float(np.median(u1a))) == (7.0, 7.0)
assert len(set(u1a.tolist())) == len(u1a)  # no mode
u1b = np.array([2, 4, 6, 8], dtype=float)
assert math.isclose(float(u1b.var()), 5.0) and math.isclose(float(u1b.std()/u1b.mean()*100), 44.721359549995796)
assert math.isclose(float(u1b.std()), math.sqrt(5))
u1c_x, u1c_f = np.array([1, 2, 3]), np.array([2, 3, 1])
assert math.isclose(float(np.sum(u1c_x*u1c_f)/u1c_f.sum()), 11/6)
u1d = np.array([1, 2, 3], dtype=float)
assert math.isclose(float(np.mean((u1d-u1d.mean())**2)), 2/3)
assert math.isclose(float(np.mean((u1d-u1d.mean())**3)), 0.0)
assert np.allclose(np.polyfit([1, 2, 3], [2, 3, 4], 1), [1, 1])
u1g = float(np.corrcoef([1, 2, 3], [3, 5, 7])[0, 1])
assert math.isclose(u1g, 1.0)
# Unit II
u2_union = 0.6 + 0.5 - 0.2
u2_bayes = (0.95*0.01) / (0.95*0.01 + 0.05*0.99)
u2_exp = 0*0.2 + 1*0.5 + 2*0.3
u2_var = (0**2*0.2 + 1**2*0.5 + 2**2*0.3) - u2_exp**2
u2_poisson_le1 = float(stats.poisson.cdf(1, 3))
u2_normal_upper = float(stats.norm.sf(1))
assert math.isclose(1-0.3, 0.7)
assert math.isclose(u2_union, 0.9)
assert math.isclose(0.15/0.3, 0.5)
assert math.isclose(float(stats.binom.pmf(3, 6, 0.5)), 0.3125)
assert math.isclose(float(stats.binom.mean(5, 0.2)), 1.0)
assert math.isclose(float(stats.binom.var(5, 0.2)), 0.8)
assert math.isclose(u2_bayes, 0.16101694915254236, abs_tol=1e-12)
assert math.isclose(u2_exp, 1.1) and math.isclose(u2_var, 0.49)
assert math.isclose(u2_poisson_le1, 0.1991482734714558, abs_tol=1e-12)
assert math.isclose(u2_normal_upper, 0.15865525393145707, abs_tol=1e-12)
# Unit III
u3_se = 12/math.sqrt(36)
u3_gof = stats.chisquare([50, 30, 20], f_exp=[40, 40, 20])
u3_prop_z = (0.58-0.5)/math.sqrt(0.5*0.5/100)
u3_prop_p = float(2*stats.norm.sf(abs(u3_prop_z)))
assert math.isclose(u3_se, 2.0)
assert math.isclose(float(u3_gof.statistic), 5.0)
assert math.isclose(float(u3_gof.pvalue), 0.0820849986238988, abs_tol=1e-12)
assert math.isclose(u3_prop_z, 1.6)
assert math.isclose(u3_prop_p, 0.10959858339911405, abs_tol=1e-12)
# Unit IV practice transport and reduced-cost check
p_cost = np.array([[4, 8], [6, 5]], dtype=float)
p_s, p_d = [20, 30], [25, 25]
p_nwc = north_west_corner(p_s, p_d)
p_lcm = least_cost(p_s, p_d, p_cost)
p_vam = vogel(p_s, p_d, p_cost)
assert np.array_equal(p_nwc, [[20, 0], [5, 25]])
assert np.array_equal(p_lcm, p_nwc) and np.array_equal(p_vam, p_nwc)
assert math.isclose(float(np.sum(p_nwc*p_cost)), 235.0)
assert sum([30, 20, 10]) == sum([15, 25, 20])
assert 3 + 4 - 1 == 6  # m+n-1 basis cells for a 3x4 problem
# For the three occupied basis cells: u1=0, v1=4, u2=2, v2=3; Delta12=5.
assert math.isclose(8 - 0 - 3, 5.0)
p_profit = np.array([[10, 5], [6, 8]], dtype=float)
p_profit_rows, p_profit_cols = linear_sum_assignment(p_profit, maximize=True)
assert math.isclose(float(p_profit[p_profit_rows, p_profit_cols].sum()), 18.0)

report("UNIT I")
report(f"mean={mean:.4f}; population variance={mu2:.4f}; population SD={sd_pop:.4f}; sample SD={sd_sample:.4f}; CV={cv:.2f}%")
report(f"mu3={mu3:.4f}; mu4={mu4:.4f}; moment skewness={skew:.5f}; beta2={beta2:.5f}; excess={excess_kurtosis:.5f}")
report(f"regression: y={intercept:.4f}+{slope:.4f}x; r={r:.6f}; R2={r*r:.6f}")
report(f"parabola coefficients (a,b,c)={parabola[::-1]}; exponential y={exp_a:.4f}*{exp_b:.4f}^x")
report("UNIT II")
report(f"P(A union B)={p_union:.4f}; P(B|A)={p_b_given_a:.4f}; P(A|B)={p_a_given_b:.4f}; Binomial P(X=2)={p_binom:.6f}; Poisson P(X=2)={p_poisson:.6f}")
report(f"Normal P(-1<Z<1)={p_normal:.6f}; Phi(1)={normal_cdf_1:.6f}")
report("UNIT III")
report(f"z-test z={z_stat:.4f}; p={z_p:.6f}; 95% CI=({z_ci[0]:.2f},{z_ci[1]:.2f})")
report(f"t-test t={float(t_result.statistic):.4f}; df={int(t_result.df)}; p={float(t_result.pvalue):.6f}; 95% CI=({t_ci[0]:.4f},{t_ci[1]:.4f})")
report(f"chi-square={chi_stat:.6f}; df={int(chi_result.dof)}; p={chi_p:.8g}; expected={expected.tolist()}")
report(f"one-way ANOVA F={float(anova_result.statistic):.4f}; p={float(anova_result.pvalue):.8f}")
report("UNIT IV")
report(f"NWC cost={nwc_cost:.2f}; LCM cost={lcm_cost:.2f}; VAM cost={vam_cost:.2f}")
report(f"MODI costs={[round(step[4], 2) for step in modi_history]}; optimal allocation={modi_solution.astype(int).tolist()}; LP check={float(lp.fun):.2f}")
report(f"Hungarian assignment={assignment}; total cost={assignment_total:.2f}; uncovered adjustment={smallest_uncovered:.2f}")
report(f"Unbalanced case: dummy demand={dummy_demand}")
report("PRACTICE CHECKS")
report(f"practice SD={practice_stats.std():.6f}; practice t={practice_t.statistic:.6f}, p={practice_t.pvalue:.6f}; practice chi-square={practice_chi.statistic:.4f}; practice ANOVA F={practice_anova.statistic:.4f}")
report(f"Extra bank: U1 mean/median={u1a.mean():.1f}/{np.median(u1a):.1f}; grouped mean={11/6:.6f}; r={u1g:.1f}")
report(f"Extra bank: Bayes posterior={u2_bayes:.6f}; PMF E={u2_exp:.2f}, Var={u2_var:.2f}; Poisson P(X<=1)={u2_poisson_le1:.6f}; Normal upper tail={u2_normal_upper:.6f}")
report(f"Extra bank: SE={u3_se:.2f}; chi-square GOF={u3_gof.statistic:.4f}, p={u3_gof.pvalue:.6f}; proportion z={u3_prop_z:.2f}, p={u3_prop_p:.6f}")
report(f"Extra bank: transport NWC/LCM/VAM={np.sum(p_nwc*p_cost):.0f}; dummy supply=15; profit-max assignment={p_profit[p_profit_rows,p_profit_cols].sum():.0f}")
report("All numerical assertions: PASS")
