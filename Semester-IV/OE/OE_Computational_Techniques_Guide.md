\begin{titlepage}
\thispagestyle{empty}
\pagecolor{Ink}
\color{PaperStrong}
\vspace*{20mm}
{\sffamily\bfseries\color{Gold}\large PCCOE\; /\; OPEN ELECTIVE\; /\; SEMESTER IV\par}
\vspace{12mm}
{\sffamily\bfseries\fontsize{37}{43}\selectfont COMPUTATIONAL\par}
{\sffamily\bfseries\fontsize{37}{43}\selectfont TECHNIQUES\par}
\vspace{7mm}
{\sffamily\fontsize{16}{21}\selectfont\color{RustSoft} Statistics\; ·\; Probability\; ·\; Inference\; ·\; Optimization\par}
\vspace{12mm}
{\color{Gold}\rule{0.21\textwidth}{1.5pt}\par}
\vspace{8mm}
{\rmfamily\large A numerical field guide for engineering students\par}
\vspace{3mm}
{\sffamily\small\color{PaperStrong!78} Concepts, derivations, worked problems, decision procedures and verified computations.\par}
\vspace{4mm}
\begin{center}\includegraphics[width=0.88\textwidth]{diagrams/cover_motif.pdf}\end{center}
\vspace{3mm}
\vfill
\rowcolors{1}{Ink}{Ink}
\noindent\begin{tabular}{@{}p{0.47\textwidth}p{0.47\textwidth}@{}}
{\sffamily\bfseries\color{Gold}\small COURSE} & {\sffamily\bfseries\color{Gold}\small EDITION}\\[-1pt]
{\large BSH24OE07} & {\large 3.0\; /\; 21 DEC 2026}\\[8pt]
{\sffamily\bfseries\color{Gold}\small PROGRAMME} & {\sffamily\bfseries\color{Gold}\small ASSESSMENT}\\[-1pt]
S.Y. B.Tech Computer Engineering & FA 20\; +\; SA 30\; =\; 50 marks\\[8pt]
{\sffamily\bfseries\color{Gold}\small INSTITUTION} & {\sffamily\bfseries\color{Gold}\small SYLLABUS}\\[-1pt]
PCCOE\; ·\; Regulation 2023 & Semester IV\; ·\; 30 contact hours
\end{tabular}
\rowcolors{2}{PaperStrong}{Paper}
\vspace{11mm}
{\sffamily\small\color{PaperStrong!72} Numerical checks: Python 3.13.5 · NumPy 2.3.5 · SciPy 1.17.0\par}
\end{titlepage}
\pagecolor{Paper}
\color{Ink}
\clearpage


> **How to study:** For each numerical, write the formula, substitute values, show intermediate steps, state units where applicable, and give one final sentence interpreting the result. Do not skip hypotheses, degrees of freedom, allocation tables or loop signs.

## Course and syllabus map
## Recommended study sequence and prerequisite check

| Phase | Work | Completion target |
|---|---|---|
| 0 | Five-question algebra/calculus diagnostic | Correct the prerequisite gaps before numerical methods |
| 1 | Unit I: statistics | Formula card + 10 questions + mini quiz |
| 2 | Unit II: probability | Distribution-selection table + 10 questions + mini quiz |
| 3 | Unit III: inference | Test-selection flowchart + 10 questions + mini quiz |
| 4 | Unit IV: optimization | Full NWC/LCM/VAM/MODI and Hungarian practice + 10 questions + mini quiz |
| 5 | Revision | Core 20 problem set, common-mistake checklist and 30-mark timed paper |

**Phase 0 — answer before starting:**

1. Solve \(3x - 7 = 11\). **Answer:** \(x=6\).
2. Simplify \(\ln(e^3/e)\). **Answer:** `2`.
3. Evaluate \(\sum_{i=1}^{4} i\). **Answer:** `10`.
4. Differentiate \(f(x)=3x^2+2x\). **Answer:** \(f'(x)=6x+2\).
5. Evaluate \(\int_0^3 2x dx\). **Answer:** `9`.

These are diagnostic checks only; the OE guide assumes the calculus and algebra prerequisites stated in the supplied prompt.


| Unit | Hours | Syllabus topics | Guide sections |
|---|---:|---|---|
| I | 7 | Variability, standard deviation, coefficient of variation, moments, skewness, kurtosis, curve fitting (line/parabola/exponential), correlation, linear regression | 1–5 |
| II | 8 | Probability theorems, random variables, PMF, expectation, Binomial, Poisson, Normal | 6–9 |
| III | 7 | Sampling distributions, sampling types, population/sample, significance, confidence interval, p-test, Z, t, chi-square, ANOVA | 10–13 |
| IV | 8 | Transportation model, NWC, Least Cost, VAM, MODI, assignment model, Hungarian method | 14–17 |
| Extension | — | Python / NumPy / SciPy computations and ML connections | 18 |

**Course outcomes:** (1) apply descriptive statistics to numerical data; (2) analyze random phenomena using probability and distributions; (3) draw inferences using hypothesis tests; (4) solve transportation and assignment optimization problems.

**Assessment note:** the supplied OE prompt states FA1 = 10, FA2 = 10 and SA = 30. No official unit-wise marks distribution or detailed marking rubric was supplied; the guide does not invent one.

---

# UNIT I — Statistics

## 1. Descriptive statistics and variability

### 1.1 Symbols and basic measures

| Symbol | Meaning |
|---|---|
| `N` | Number of observations in a population / complete data set |
| `n` | Sample size |
| \(\bar{x}\) | Sample mean |
| \(\mu\) | Population mean |
| `f` | Frequency |
| \(\sigma^2\), \(\sigma\) | Population variance and standard deviation |
| \(s^2\), `s` | Sample variance and standard deviation |

**Arithmetic mean**

\[
\begin{aligned}
\text{Ungrouped}:\quad & \bar{x} = \sum x_i / n \\
\text{Frequency data}:\quad & \bar{x} = \sum fx / \sum f \\
\text{Weighted mean}:\quad & \bar{x}_w = \sum wx / \sum w
\end{aligned}
\]


For a discrete frequency table, treat each value `x` as repeated `f` times. For grouped continuous data, use class midpoints as representative values; the result is an approximation based on the grouped table.

**Variance and standard deviation**

\[
\begin{aligned}
\text{Population variance}:\quad & \sigma^2 = \sum (x_i - \mu)^2 / N \\
\text{Sample variance}:\quad & s^2 = \sum (x_i - \bar{x})^2 / (n - 1)
\end{aligned}
\]

Standard deviation: square root of variance.

Use `N` when the data set is the full population. Use \(n-1\) for the usual unbiased sample-variance estimator. Do not mix population and sample formulas in one calculation.

**Coefficient of variation**

\[
\mathrm{CV}=\frac{\mathrm{SD}}{\bar{x}}\times100\%
\]


CV compares relative dispersion across data sets with different means or units. It is meaningful for ratio-scale data with a non-zero, sensibly positive mean; it can be misleading when the mean is near zero or the scale has an arbitrary zero.

### 1.2 Worked example: mean, variance, SD and CV

Data: `2, 4, 4, 4, 5, 5, 7, 9`.

| x | x − 5 | (x − 5)² | (x − 5)³ | (x − 5)⁴ |
|---:|---:|---:|---:|---:|
| 2 | −3 | 9 | −27 | 81 |
| 4 | −1 | 1 | −1 | 1 |
| 4 | −1 | 1 | −1 | 1 |
| 4 | −1 | 1 | −1 | 1 |
| 5 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 7 | 2 | 4 | 8 | 16 |
| 9 | 4 | 16 | 64 | 256 |
| **Σ** | **0** | **32** | **42** | **356** |

1. \(\bar{x} = 40 / 8 = 5\).
2. Population variance: \(\sigma^2 = 32 / 8 = 4\).
3. Population SD: \(\sigma = \sqrt{4} = 2\).
4. Sample variance: \(s^2 = 32 / 7 = 4.5714\); sample SD \(s = 2.1381\).
5. Population CV: \((2 / 5) \times  100 = 40\%\).

**Interpretation:** the observations have mean 5 and population SD 2. The CV is 40%. The population and sample SD differ because they use different denominators.

## 2. Moments, skewness and kurtosis

### 2.1 Moments

- **r-th raw moment about origin:** \(\mu'_r = \sum x_i^r / N\).
- **r-th central moment:** \(\mu_{r} = \sum (x_i - \mu)^r / N\).
- For frequency data, multiply each term by its frequency and divide by \(\sum f\).

| Moment | Meaning |
|---|---|
| \(\mu_1\) | 0 for central moments |
| \(\mu_2\) | Population variance |
| \(\mu_3\) | Helps describe asymmetry |
| \(\mu_4\) | Helps describe tail / peakedness relative to a normal distribution |

### 2.2 Skewness

\[
\begin{aligned}
\gamma_1&=\frac{\mu_3}{\mu_2^{3/2}}=\frac{\mu_3}{\sigma^3},\\
\beta_1&=\frac{\mu_3^2}{\mu_2^3}=\gamma_1^2.
\end{aligned}
\]


| Sign | Shape (general description) |
|---|---|
| \(\gamma_1 = 0\) | Symmetric by the third-moment measure |
| \(\gamma_1 > 0\) | Positive / right skew: longer right tail |
| \(\gamma_1 < 0\) | Negative / left skew: longer left tail |

Pearson's coefficients are alternative descriptive measures: \((mean - mode)/\mathrm{SD}\), or \(3(mean - median)/\mathrm{SD}\). Do not mix Pearson's coefficient with moment skewness without naming the formula used.

### 2.3 Kurtosis

\[
\begin{aligned}
\beta_2&=\frac{\mu_4}{\mu_2^2}=\frac{\mu_4}{\sigma^4},\\
\gamma_2&=\beta_2-3.
\end{aligned}
\]


| Comparison to normal | Moment coefficient | Excess |
|---|---:|---:|
| Mesokurtic | 3 | 0 |
| Leptokurtic | Greater than 3 | Positive |
| Platykurtic | Less than 3 | Negative |

**Worked result from Section 1:** \(\mu_2 = 4\), \(\mu_3 = 5.25\), \(\mu_4 = 44.5\). Therefore \(\gamma_1 = 5.25 / 2^3 = 0.65625\); \(\beta_2 = 44.5 / 4^2 = 2.78125\); excess = \(-0.21875\). The data are positively skewed and platykurtic by this moment convention.

## 3. Correlation and linear regression

### 3.1 Correlation

Pearson's product-moment correlation measures the strength and direction of a *linear* relationship.

\[
r=\frac{\displaystyle\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})}
{\sqrt{\left[\displaystyle\sum_{i=1}^{n}(x_i-\bar{x})^2\right]
\left[\displaystyle\sum_{i=1}^{n}(y_i-\bar{y})^2\right]}}.
\]


\(-1 \le  r \le  1\). A value near +1 indicates strong positive linear association, near −1 strong negative linear association, and near 0 weak linear association. A low `r` does not prove there is no nonlinear relationship. Correlation does not establish causation.

### 3.2 Regression lines

**Regression of y on x** (predict y from x):

\[
\begin{aligned}
y-\bar{y}&=b_{yx}(x-\bar{x}),\\
b_{yx}&=\frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}
{\sum_i(x_i-\bar{x})^2}=r\frac{s_y}{s_x}.
\end{aligned}
\]


**Regression of x on y** (predict x from y):

\[
\begin{aligned}
x-\bar{x}&=b_{xy}(y-\bar{y}),\\
b_{xy}&=\frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}
{\sum_i(y_i-\bar{y})^2}=r\frac{s_x}{s_y}.
\end{aligned}
\]


The product \(b_{yx} \times  b_{xy} = r^2\). Both lines pass through \((\bar{x},\bar{y})\). Use the regression line matching the direction of prediction; do not swap the dependent and independent variables.

![Regression fit: observed values and least-squares line](diagrams/regression_fit.svg){width=86%}

### 3.3 Worked example: correlation and regression

| x | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| y | 2 | 4 | 5 | 4 | 5 |

Calculated totals: \(n=5\), \(\sum x=15\), \(\sum y=20\), \(\sum x^2=55\), \(\sum xy=66\).

For \(y = a + bx\):

\[
\begin{aligned}
b&=\frac{n\sum xy-(\sum x)(\sum y)}
{n\sum x^2-(\sum x)^2}\\
 &=\frac{5(66)-15(20)}{5(55)-15^2}
 =\frac{30}{50}=0.6,\\
a&=\bar{y}-b\bar{x}=4-0.6(3)=2.2.
\end{aligned}
\]


Regression line: **\(\hat{y} = 2.2 + 0.6x\)**. The computed correlation is \(r = 0.774597\), so \(R^2 = 0.6\) for this simple linear regression with an intercept.

## 4. Curve fitting by least squares

Least squares chooses the parameters that minimize \(\sum (y_i - \hat{y}_i)^2\), the sum of squared residuals.

### 4.1 Straight line: \(y = a + bx\)

Normal equations:

\[
\begin{aligned}
& \sum y = na + b\sum x \\
& \sum xy = a\sum x + b\sum x^2
\end{aligned}
\]


Solve the two simultaneous equations for `a` and `b`. The regression example in Section 3 is also a straight-line least-squares fit.

### 4.2 Parabola: \(y = a + bx + cx^2\)

Normal equations:

\[
\begin{aligned}
& \sum y = na + b\sum x + c\sum x^2 \\
& \sum xy = a\sum x + b\sum x^2 + c\sum x^3 \\
& \sum x^2y = a\sum x^2 + b\sum x^3 + c\sum x^4
\end{aligned}
\]


**Worked example:** points `(0,1), (1,2), (2,5), (3,10)`. These lie exactly on \(y = 1 + x^2\); the least-squares coefficients are \(a=1\), \(b=0\), \(c=1\).

### 4.3 Exponential curve

For \(y = ae^{bx}\), take natural logarithms:

\[
\ln y=\ln a+bx.
\]


Fit a straight line to `(x, ln y)`; if fitted intercept is `A` and slope `b`, then \(a = e^A\). An equivalent form is \(y = a·q^x\), where \(q=e^b\).

**Worked example:** points `(0,2), (1,6), (2,18)` give \(a=2\) and \(q=3\); fitted curve: **\(y = 2·3^x\)**. Log transformation requires positive y values.

## 5. Unit I formula recap and practice

| Topic | Formula / rule |
|---|---|
| Mean | \(\sum x/n\); frequency mean \(\sum fx/\sum f\) |
| Population variance | \(\sum (x-\mu)^2/N\) |
| Sample variance | \(\sum (x-\bar{x})^2/(n-1)\) |
| SD | \(\sqrt{variance}\) |
| CV | \(\mathrm{SD}/mean \times 100\%\) |
| Central moment | \(\mu_{r} = \sum (x-\mu)^r/N\) |
| Moment skewness | \(\gamma_1=\mu_3/\sigma^3\) |
| Kurtosis | \(\beta_2=\mu_4/\sigma^4\); excess \(\beta_2-3\) |
| Correlation | Covariance divided by product of SDs |
| Regression y on x | \(y-\bar{y}=b_{yx}(x-\bar{x})\) |
| Line fit | \(y=a+bx\) and two normal equations |
| Parabola fit | \(y=a+bx+cx^2\) and three normal equations |
| Exponential fit | Linearize with \(ln y = ln a + bx\) |

**Practice A:** for `5, 7, 9, 11`, calculate mean, population variance, population SD and CV.  
**Answer:** mean `8`; variance `5`; SD \(\sqrt{5} = 2.2361\); CV `27.9508%`.

**Practice B:** fit a straight line to `(1,2), (2,3), (3,4)`.  
**Answer:** \(y = 1 + x\); \(r = 1\).

---

# UNIT II — Probability distributions

## 6. Probability rules and theorems

A **sample space** `S` contains all possible outcomes. An **event** is a subset of the sample space. For equally likely outcomes, \(P(A)= favourable outcomes / total outcomes\); in general probability obeys \(0\le P(A)\le 1\), \(P(S)=1\), and \(P(Aᶜ)=1-P(A)\).

| Rule | Formula | Use |
|---|---|---|
| Addition | \(P(A\cup B)=P(A)+P(B)-P(A\cap B)\) | A or B |
| Mutually exclusive | \(P(A\cap B)=0\) | Cannot occur together |
| Conditional | \(P(A\mid B)=P(A\cap B)/P(B)\) | Given B occurred; \(P(B)>0\) |
| Multiplication | \(P(A\cap B)=P(A\mid B)P(B)\) | Joint probability |
| Independence | \(P(A\cap B)=P(A)P(B)\) | One event does not change the other's probability |
| Total probability | \(P(A)=\sum_iP(A\mid B_i)P(B_i)\) | Partition into cases \(B_i\) |
| Bayes | \(P(B_j\mid A)=P(A\mid B_j)P(B_j)/P(A)\) | Reverse conditional probability |

**Worked example:** \(P(A)=0.5\), \(P(B)=0.4\), \(P(A\cap B)=0.2\).

- \(P(A\cup B)=0.5+0.4-0.2=0.7\).
- \(P(B\mid A)=0.2/0.5=0.4\).
- \(P(A\mid B)=0.2/0.4=0.5\).

**Common mistake:** \(P(A\mid B)\) and \(P(B\mid A)\) are not generally equal. The denominator is the event after the vertical bar.

## 7. Random variables, PMF and expectation

A **random variable** assigns a numerical value to each outcome. A discrete random variable has a **probability mass function (PMF)** \(p(x)=P(X=x)\) satisfying \(p(x)\ge 0\) and \(\sum_x p(x)=1\).

\[
\begin{aligned}
\mathbb{E}[X]&=\sum_x x\,p(x),\\
\mathbb{E}[X^2]&=\sum_x x^2p(x),\\
\operatorname{Var}(X)&=\mathbb{E}[X^2]-\mathbb{E}[X]^2,\\
\mathbb{E}[aX+b]&=a\mathbb{E}[X]+b,\\
\operatorname{Var}(aX+b)&=a^2\operatorname{Var}(X).
\end{aligned}
\]


**Mini-example:** X takes 0, 1, 2 with probabilities 0.2, 0.5, 0.3. \(E(X)=0(0.2)+1(0.5)+2(0.3)=1.1\). \(E(X^2)=0+0.5+1.2=1.7\); variance \(=1.7-1.1^2=0.49\).

## 8. Binomial and Poisson distributions

### 8.1 When to use which distribution

| Feature | Binomial | Poisson |
|---|---|---|
| Models | Success count in fixed n trials | Event count in a fixed interval/region |
| Conditions | Fixed n; independent trials; same success probability p | Events occur at a constant average rate λ; independent increments in the standard model |
| Parameters | `n`, `p`; \(q=1-p\) | \(\lambda\) |
| Mean | `np` | \(\lambda\) |
| Variance | `npq` | \(\lambda\) |

**Binomial PMF**

\[
P(X=x)=\binom{n}{x}p^x(1-p)^{n-x},\qquad x=0,1,\ldots,n.
\]


**Worked example:** a trial succeeds with probability 0.2. In five independent trials, probability of exactly two successes:

\(P(X=2)=\binom{5}{2}(0.2)^2(0.8)^3 = 10\times 0.04\times 0.512 = 0.2048\).

Mean \(np=1\); variance \(npq=0.8\).

**Poisson PMF**

\[
P(X=x)=\frac{e^{-\lambda}\lambda^x}{x!},
\qquad x=0,1,2,\ldots.
\]

**Worked example:** average 3 arrivals per minute. Probability of exactly 2 arrivals:

\(P(X=2)=e^{-3}3^2/2! = 4.5e^{-3} = 0.224042\).

Mean and variance are both \(\lambda=3\).

Poisson can approximate a Binomial distribution when `n` is large and `p` is small with \(\lambda=np\), but check the approximation conditions and identify it as an approximation.

## 9. Normal distribution and Z transformation



A normal random variable \(X\sim N(\mu,\sigma^2)\) is continuous, symmetric and bell-shaped. Its total area is 1; mean, median and mode coincide.

![Standard normal curve with the central interval between z = -1 and z = 1 shaded](diagrams/normal_interval.svg){width=86%}

\[
Z=\frac{X-\mu}{\sigma},\qquad Z\sim N(0,1).
\]

The standard-normal CDF is \(\Phi(z)=P(Z\le z)\). Use the exact table convention provided in the examination: some tables give left-tail area \(\Phi(z)\); others give area between 0 and z.

| Z value | Left-tail area \(\Phi(z)\) | Area from 0 to z for z>0 |
|---:|---:|---:|
| 0.00 | 0.5000 | 0.0000 |
| 0.50 | 0.6915 | 0.1915 |
| 1.00 | 0.8413 | 0.3413 |
| 1.96 | 0.9750 | 0.4750 |
| 2.00 | 0.9772 | 0.4772 |

**Worked example:** marks are normally distributed with mean 70 and SD 10. Find \(P(60<X<80)\).

\(z_1=(60-70)/10=-1\); \(z_2=(80-70)/10=1\). Therefore \(P(-1<Z<1)=\Phi(1)-\Phi(-1)=0.8413-0.1587=0.6827\) (about 68.27%).

**Practice:** if \(X\sim\operatorname{Binomial}(6,0.5)\), find \(P(X=3)\). **Answer:** \(\binom{6}{3}(0.5)^6 = 20/64 = 0.3125\).  
**Practice:** if \(X\sim\operatorname{Poisson}(2)\), find \(P(X=0)\). **Answer:** \(e^{-2}=0.135335\).  
**Practice:** if \(X\sim N(100,15^2)\), find \(P(X\le 115)\). **Answer:** \(z=1\), probability \(\Phi(1)=0.841345\).

---

# UNIT III — Sampling and hypothesis testing

## 10. Population, sample and sampling distributions

- **Population:** all units of interest; a population measure is a parameter (for example \(\mu\) or \(\sigma\)).
- **Sample:** observed subset; a sample measure is a statistic (for example \(\bar{x}\) or s).
- **Sampling distribution:** probability distribution of a statistic over repeated samples of the same size drawn under the same sampling design.
- **Standard error (SE):** standard deviation of a statistic's sampling distribution.

### Sampling methods

| Method | Procedure | Example |
|---|---|---|
| Simple random | Every possible unit / sample has the prescribed equal chance | Randomly select student IDs |
| Stratified | Split population into strata; sample from each stratum | Sample from each department |
| Systematic | Random start, then every k-th unit | Every 20th entry after random start |
| Cluster | Randomly select groups/clusters and sample their members | Select a few colleges, then survey within them |

### Common sampling distributions

| Statistic | Distribution / standardization (under stated assumptions) |
|---|---|
| Sample mean, population SD known | \((\bar{x}-\mu)/(\sigma/\sqrt{n})\) is standard normal for a normal population; approximately normal under suitable large-sample conditions |
| Sample mean, σ unknown | \((\bar{x}-\mu)/(s/\sqrt{n})\) follows Student's t with \(n-1\) df for a normal population |
| Sample proportion | Approximately normal when success/failure counts are sufficiently large; \(\mathrm{SE}\approx \sqrt{p(1-p)/n}\) |
| Sample variance | \((n-1)s^2/\sigma^2\) follows chi-square with \(n-1\) df for a normal population |
| Ratio of independent sample variances | F distribution under normal-population assumptions |

**Central Limit Theorem (CLT):** under standard independence and finite-variance conditions, the sampling distribution of the standardized sample mean approaches normality as sample size increases. Do not use a fixed sample-size rule without checking the data shape, dependence, outliers and course convention.

## 11. Confidence intervals and hypothesis testing

### 11.1 Confidence intervals

A confidence interval gives a range produced by a method with a stated long-run coverage rate. A 95% confidence procedure captures the fixed population parameter in 95% of repeated samples under its assumptions; it is not a 95% posterior probability that the fixed parameter lies in this particular interval.

\[
\begin{aligned}
\text{Mean, }\sigma\text{ known}:\quad
&\bar{x}\pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}},\\
\text{Mean, }\sigma\text{ unknown}:\quad
&\bar{x}\pm t_{\alpha/2,n-1}\frac{s}{\sqrt{n}},\\
\text{One proportion (large-sample)}:\quad
&\hat{p}\pm z_{\alpha/2}
\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}.
\end{aligned}
\]


Common two-sided critical Z values: 90% → 1.645; 95% → 1.96; 99% → 2.576.

### 11.2 Six-step test template

1. State the null hypothesis \(H_0\) and alternative \(H_1\) (one-sided or two-sided).
2. Choose significance level \(\alpha\) (often 0.05 if specified).
3. Select the test statistic and verify its assumptions.
4. Compute the statistic and degrees of freedom where needed.
5. Obtain the p-value or compare with the appropriate critical value.
6. Reject \(H_0\) if \(p\le \alpha\); otherwise **fail to reject** \(H_0\). State the conclusion in context.

A p-value is the probability, assuming \(H_0\) and the test model, of observing a result at least as extreme as the one obtained. It is **not** the probability that \(H_0\) is true. “Fail to reject” does not mean “prove H₀”.

## 12. Which hypothesis test? Z, t, chi-square and ANOVA

![Test-selection flow: choose the test from the outcome type, design and known population quantities](diagrams/test_selection.svg){width=100%}

| Test | Typical question | Test statistic / df | Conditions to check |
|---|---|---|---|
| Z test for a mean | One mean, population σ known | \(z=(\bar{x}-\mu_0)/(\sigma/\sqrt{n})\) | Random/independent sample; population normal or suitable large-sample approximation |
| One-sample t test | One mean, σ unknown | \(t=(\bar{x}-\mu_0)/(s/\sqrt{n})\), df=\(n-1\) | Independent observations; approximate normality for small samples |
| Chi-square goodness-of-fit | Do observed category counts fit a specified distribution? | \(\chi^2=\sum (O-E)^2/E\); df depends on categories and estimated parameters | Independent counts; expected frequencies adequate for approximation |
| Chi-square independence | Are two categorical variables associated? | \(\chi^2=\sum (O-E)^2/E\); df=\((r-1)(c-1)\) | Independent observations; expected counts adequate |
| One-way ANOVA | Do 3+ independent group means differ? | \(F=\mathrm{MS}_{\text{between}}/\mathrm{MS}_{\text{within}}\); df=\((k-1, N-k)\) | Independent samples, approximately normal residuals, similar population variances |

**Decision note:** a proportion test is often a one-sample Z test for a proportion when the normal approximation is valid. The supplied OE prompt lists “p-test”, but that phrase is not a universally standardized test name. This guide explains the p-value decision method and includes the one-proportion Z formula; confirm with your lecturer whether “p-test” means a proportion test or simply the p-value approach. Do not silently treat it as a separate test.

### 12.1 Z-test worked example

A population SD is known to be \(\sigma=12\). A sample of \(n=36\) has mean \(\bar{x}=52\). Test \(H_0: \mu=50\) against \(H_1: \mu≠50\) at \(\alpha=0.05\).

1. \(\mathrm{SE}=\sigma/\sqrt{n}=12/6=2\).
2. \(z=(52-50)/2=1.00\).
3. Two-sided p-value = \(2P(Z\ge 1)=0.317311\).
4. Since `0.317311>0.05`, fail to reject \(H_0\).

95% CI: \(52 \pm  1.96(2) = [48.08,55.92]\). The sample does not provide sufficient evidence of a difference from 50 at the 5% level.

### 12.2 One-sample t-test worked example

Nine measurements: `19.5, 25.5, 19.5, 25.5, 19.5, 25.5, 19.5, 25.5, 22.5`. Test \(H_0: \mu=20\) against a two-sided alternative.

- \(n=9\), \(\bar{x}=22.5\), sample \(s=3\), \(df=8\).
- \(\mathrm{SE}=3/\sqrt{9}=1\).
- \(t=(22.5-20)/1=2.5\).
- Two-sided p-value = `0.036942`.
- At \(\alpha=0.05\), reject \(H_0\).

95% t interval uses \(t_{0.025,8}=2.3060\): \(22.5 \pm  2.3060(1) = [20.1940,24.8060]\).

### 12.3 Chi-square independence worked example

Observed contingency table:

| | Outcome A | Outcome B | Row total |
|---|---:|---:|---:|
| Group 1 | 30 | 20 | 50 |
| Group 2 | 10 | 40 | 50 |
| Column total | 40 | 60 | 100 |

Expected count: \(E_{ij}=(row total \times  column total)/grand total\).

Expected matrix: `[[20,30],[20,30]]`.

\(\chi^2 = (30-20)^2/20 + (20-30)^2/30 + (10-20)^2/20 + (40-30)^2/30 = 16.6667\).

\(df=(2-1)(2-1)=1\); p-value \(\approx 4.4557\times 10-⁵\). At 5%, reject independence: the sample provides evidence of association between the categorical variables. In a real test, inspect expected counts and use an exact alternative where approximation conditions fail.

### 12.4 One-way ANOVA worked example

Three independent groups:

| Group A | Group B | Group C |
|---:|---:|---:|
| 8 | 5 | 10 |
| 9 | 4 | 12 |
| 6 | 6 | 9 |
| 7 | 5 | 11 |

Group means: `7.5`, `5.0`, `10.5`; grand mean `7.6667`.

| Source | SS | df | MS |
|---|---:|---:|---:|
| Between groups | 60.6667 | 2 | 30.3333 |
| Within groups | 12.0000 | 9 | 1.3333 |
| Total | 72.6667 | 11 | — |

\(F=30.3333/1.3333=22.75\); p-value \(=0.00030221\). At 5%, reject equal-means null hypothesis: at least one population mean differs. ANOVA alone does not identify which pair differs; a suitable post-hoc procedure is needed for pairwise conclusions.

## 13. Unit III revision and practice

**Test-selection quick rules**

- Mean with known population SD → Z test for a mean, if assumptions fit.
- Mean with unknown population SD → t test.
- Categorical frequency table → chi-square test.
- Three or more independent group means → one-way ANOVA.
- One proportion → proportion Z test only when its approximation conditions and the lecturer's intended “p-test” meaning are confirmed.

**Practice A:** sample `[6,7,9,8,10]`; test \(H_0: \mu=7\) with a one-sample t test.  
**Answer:** \(\bar{x}=8\), \(s=1.5811\), \(t=1.4142\), \(df=4\), two-sided \(p=0.2302\); fail to reject at 5%.

**Practice B:** observed table `[[18,12],[12,18]]`; test independence.  
**Answer:** expected counts 15 in every cell; \(\chi^2=2.4\), \(df=1\), \(p=0.121335\); fail to reject independence at 5%.

**Practice C:** groups `[4,5,6]`, `[6,7,8]`, `[8,9,10]`; one-way ANOVA.  
**Answer:** \(F=12.0\), \(p=0.008\); reject equal-means null hypothesis at 5%.

---

# UNIT IV — Transportation and assignment problems

## 14. Transportation problem: model and balancing

A transportation problem determines how much of a homogeneous product to ship from each source to each destination while meeting supplies/demands at minimum total cost.

Let \(x_{ij}\) = quantity shipped from source i to destination j; \(c_{ij}\) = unit shipping cost; \(a_i\) = supply at source i; \(b_j\) = demand at destination j.

\[
\begin{aligned}
\min\;Z&=\sum_{i=1}^{m}\sum_{j=1}^{n}c_{ij}x_{ij},\\
\sum_{j=1}^{n}x_{ij}&=a_i,\qquad i=1,\ldots,m,\\
\sum_{i=1}^{m}x_{ij}&=b_j,\qquad j=1,\ldots,n,\\
x_{ij}&\ge0.
\end{aligned}
\]


A problem is **balanced** when \(\sum a_i=\sum b_j\). If total supply exceeds demand, add a dummy destination with demand equal to the surplus; if total demand exceeds supply, add a dummy source for the shortage. Dummy costs are zero only when unused supply/unmet demand has no penalty; use a stated penalty when the problem specifies one.

**Initial basic feasible solution (IBFS):** a feasible allocation satisfying all row supplies and column demands. A non-degenerate basis has \(m+n-1\) independent basic cells. If fewer are positive, introduce a very small `ε` into an independent empty cell without creating a closed loop. This is degeneracy—not an actual shipment amount.

## 15. Initial solutions: NWC, Least Cost and VAM

Use the same cost matrix for all three methods:

| Source / destination | D1 | D2 | D3 | Supply |
|---|---:|---:|---:|---:|
| S1 | 19 | 30 | 50 | 7 |
| S2 | 70 | 30 | 40 | 9 |
| S3 | 40 | 8 | 70 | 18 |
| **Demand** | **5** | **8** | **21** | **34** |

Total supply = \(7+9+18=34\); total demand = \(5+8+21=34\), so the problem is balanced.

### 15.1 North-West Corner (NWC)

**Rule:** start at the top-left cell. Allocate the minimum of remaining row supply and column demand. If a row is exhausted, move down; if a column is satisfied, move right. Repeat until all supply and demand are allocated.

| Step | Cell | Allocation | Remaining supply / demand action |
|---:|---|---:|---|
| 1 | S1-D1 | 5 | D1 satisfied; S1 has 2 |
| 2 | S1-D2 | 2 | S1 exhausted; D2 has 6 |
| 3 | S2-D2 | 6 | D2 satisfied; S2 has 3 |
| 4 | S2-D3 | 3 | S2 exhausted; D3 has 18 |
| 5 | S3-D3 | 18 | All satisfied |

Allocation matrix:

| | D1 | D2 | D3 |
|---|---:|---:|---:|
| S1 | 5 | 2 | 0 |
| S2 | 0 | 6 | 3 |
| S3 | 0 | 0 | 18 |

Cost = \(5(19)+2(30)+6(30)+3(40)+18(70)=1715\).

### 15.2 Least Cost Method (LCM)

**Rule:** among active cells choose the smallest unit cost; allocate as much as possible. Remove a satisfied row/column and repeat. For tied minimum costs, use a consistent tie rule (the worked solution uses smallest row index, then column index).

| Step | Selected cell | Unit cost | Allocation |
|---:|---|---:|---:|
| 1 | S3-D2 | 8 | 8 (D2 satisfied) |
| 2 | S1-D1 | 19 | 5 (D1 satisfied) |
| 3 | S2-D3 | 40 | 9 (S2 exhausted) |
| 4 | S1-D3 | 50 | 2 (S1 exhausted) |
| 5 | S3-D3 | 70 | 10 (D3 satisfied) |

Final allocation:

| | D1 | D2 | D3 |
|---|---:|---:|---:|
| S1 | 5 | 0 | 2 |
| S2 | 0 | 0 | 9 |
| S3 | 0 | 8 | 10 |

Cost = \(5(19)+2(50)+9(40)+8(8)+10(70)=1319\).

### 15.3 Vogel's Approximation Method (VAM)

**Penalty:** difference between the two smallest active costs in a row or column. Select the row/column with the largest penalty, then allocate as much as possible to its least-cost cell. Recompute penalties after removing satisfied rows/columns.

Initial penalties:

| Active line | R1 | R2 | R3 | C1 | C2 | C3 |
|---|---:|---:|---:|---:|---:|---:|
| Penalty | 11 | 10 | **32** | 21 | 22 | 10 |

Largest penalty is R3 = 32. Its least cost is D2 (8), so allocate 8 to S3-D2. D2 is satisfied.

Recompute with D1 and D3 active:

| Active line | R1 | R2 | R3 | C1 | C3 |
|---|---:|---:|---:|---:|---:|
| Penalty | **31** | 30 | 30 | 21 | 10 |

Largest is R1 = 31. Allocate 5 to S1-D1. D1 is satisfied. Only D3 remains: allocate 9 to S2-D3, 2 to S1-D3 and 10 to S3-D3. This produces the same allocation matrix as LCM, with cost **1319**.

### 15.4 Initial-method comparison

| Method | Initial cost | Comment |
|---|---:|---|
| NWC | 1715 | Position-based; ignores unit costs |
| Least Cost | 1319 | Uses smallest unit costs |
| VAM | 1319 | Uses row/column penalties; often provides a strong initial solution |

An initial solution is not automatically optimal. Use MODI (or another optimality method) when required by the question.

## 16. MODI (u-v) optimality method — full worked improvement

![Closed MODI adjustment loop: alternating plus and minus cells](diagrams/modi_loop.svg){width=74%}



For each basic cell `(i,j)`, calculate potentials satisfying \(u_i+v_j=c_{ij}\). Set one potential (usually \(u_1=0\)) and solve the rest. For each non-basic cell:

\[
\Delta_{ij}=c_{ij}-u_i-v_j.
\]

For a minimization problem, if every non-basic cell has \(\Delta_{ij}\ge0\), the current solution is optimal. If any \(\Delta_{ij}<0\), choose a negative cell to enter (often the most negative).

Form a closed row/column loop through basic cells and the entering cell. Put `+` at the entering cell, then alternate \(-\), `+`, \(-\) around the loop. Let \(\theta\) equal the smallest allocation in the minus positions. Add θ to plus cells and subtract θ from minus cells.

### Start from the NWC solution

Initial cost = 1715. Basic cells are S1D1, S1D2, S2D2, S2D3 and S3D3.

Potentials: \(u=(0,0,30)\), \(v=(19,30,40)\).

Reduced costs for empty cells:

| | D1 | D2 | D3 |
|---|---:|---:|---:|
| S1 | basic | basic | 10 |
| S2 | 51 | basic | basic |
| S3 | −9 | **−52** | basic |

Most negative is S3-D2. Loop: \(+S3D2, -S3D3, +S2D3, -S2D2\). \(\theta=min(18,6)=6\).

| Cell | Before | Change | After |
|---|---:|---:|---:|
| S3D2 (+) | 0 | +6 | 6 |
| S3D3 (−) | 18 | −6 | 12 |
| S2D3 (+) | 3 | +6 | 9 |
| S2D2 (−) | 6 | −6 | 0 |

New cost: \(1715 + 6(-52) = 1403\).

### Second MODI iteration

Potentials for the new basis: \(u=(0,-52,-22)\), \(v=(19,30,92)\).

| | D1 | D2 | D3 |
|---|---:|---:|---:|
| S1 | basic | basic | **−42** |
| S2 | 103 | 52 | basic |
| S3 | 43 | basic | basic |

Enter S1-D3. Loop: \(+S1D3, -S1D2, +S3D2, -S3D3\). \(\theta=min(2,12)=2\).

Cost changes by \(2(-42)\), so new cost = \(1403-84=1319\).

### Optimality check

Final potentials: \(u=(0,-10,20)\), \(v=(19,-12,50)\).

| Empty cell | Reduced cost |
|---|---:|
| S1-D2 | 42 |
| S2-D1 | 61 |
| S2-D2 | 52 |
| S3-D1 | 1 |

All are non-negative, so the solution is optimal for this minimization problem.

| | D1 | D2 | D3 | Supply |
|---|---:|---:|---:|---:|
| S1 | 5 | 0 | 2 | 7 |
| S2 | 0 | 0 | 9 | 9 |
| S3 | 0 | 8 | 10 | 18 |
| Demand | 5 | 8 | 21 | 34 |

Minimum cost: **1319**. An independent linear-programming solve also returns 1319 (see verification output).

![Transportation workflow from balancing and initial feasible allocation to MODI optimality check](diagrams/transportation_flow.svg){width=80%}

**Paper check:** feasibility is established before optimality is tested. Every row allocation must equal its supply and every column allocation its demand. A MODI loop preserves these totals; the objective changes by \(\theta\Delta_{ij}\) for the entering cell.

### Transportation edge cases

| Case | Treatment |
|---|---|
| Supply > demand | Add dummy destination for surplus supply |
| Demand > supply | Add dummy source for unmet demand |
| Forbidden route | Exclude the variable or use a suitably large penalty M where the algorithm requires a matrix; explain the convention |
| Degenerate BFS | Need \(m+n-1\) independent basic cells; add ε in an independent empty cell without a loop |
| Multiple equal penalties/costs | State and apply a consistent tie-breaking rule |
| Maximization / profit | Convert to a minimization cost matrix (for fixed total allocation, \(c'_{ij}=M-p_{ij}\) is one standard transformation) |

**Practice:** supplies `[20,30]`, demands `[10,25]`.  
**Answer:** totals are 50 and 35; add dummy destination demand `15` (assuming no cost/penalty for unused supply).

## 17. Assignment problem and Hungarian method

An assignment problem allocates one job to one person/machine (and vice versa), minimizing total cost or maximizing total profit. It is a special case of a transportation problem with unit supplies and demands.

\[
\begin{aligned}
\min\;Z&=\sum_{i=1}^{n}\sum_{j=1}^{n}c_{ij}x_{ij},\\
\sum_{j=1}^{n}x_{ij}&=1,\qquad i=1,\ldots,n,\\
\sum_{i=1}^{n}x_{ij}&=1,\qquad j=1,\ldots,n,\\
x_{ij}&\in\{0,1\}.
\end{aligned}
\]


### Hungarian method (minimization)

1. If rectangular, balance to square with a dummy row or column (dummy cost should represent the intended unassigned penalty; it is not always automatically zero).
2. Subtract the minimum element of each row from every element in that row.
3. Subtract the minimum element of each column from every element in that column.
4. Cover all zeros with the minimum number of horizontal/vertical lines.
5. If number of lines equals matrix order n, choose n independent zeros (one per row and column). If fewer than n lines, adjust: subtract the smallest uncovered value from every uncovered element; add it to each intersection of two lines; leave singly covered entries unchanged. Repeat.
6. Read the assignments and calculate total cost using the original matrix.

![Hungarian method: reductions, zero cover, matrix adjustment and independent assignments](diagrams/hungarian_flow.svg){width=84%}

**Paper check:** the final selections must contain exactly one zero in every row and every column. Calculate the objective from the **original cost matrix**, not the reduced matrix. For rectangular cases, explain what the dummy row or column represents.

### Worked example with adjustment step

Original cost matrix:

| Person / job | J1 | J2 | J3 |
|---|---:|---:|---:|
| P1 | 15 | 18 | 16 |
| P2 | 3 | 18 | 17 |
| P3 | 3 | 19 | 15 |

**<strong>Row reduction</strong> (subtract row minimum):**

| | J1 | J2 | J3 | Row min |
|---|---:|---:|---:|---:|
| P1 | 0 | 3 | 1 | 15 |
| P2 | 0 | 15 | 14 | 3 |
| P3 | 0 | 16 | 12 | 3 |

**<strong>Column reduction</strong> (column minima are 0, 3, 1):**

| | J1 | J2 | J3 |
|---|---:|---:|---:|
| P1 | 0 | 0 | 0 |
| P2 | 0 | 12 | 13 |
| P3 | 0 | 13 | 11 |

Cover all zeros with two lines: row P1 and column J1. Two lines are fewer than n=3, so adjust. The smallest uncovered value is \(k=11\).

- Subtract 11 from uncovered cells (P2/P3 × J2/J3).
- Add 11 to the intersection of two lines (P1-J1).
- Leave entries covered by exactly one line unchanged.

**Adjusted matrix:**

| | J1 | J2 | J3 |
|---|---:|---:|---:|
| P1 | 11 | 0 | 0 |
| P2 | 0 | 1 | 2 |
| P3 | 0 | 2 | 0 |

Choose independent zeros: `P1→J2`, `P2→J1`, `P3→J3`.

Use the original matrix for cost: \(18 + 3 + 15 = 36\). The independently computed minimum is **36**.

### Assignment variations

- **Unbalanced:** add dummy row/column to make square; explain the dummy interpretation.
- **Maximization:** convert profit to cost using \(c'_{ij}=Pmax-p_{ij}\) (for a fixed number of assignments), then minimize.
- **Prohibited assignment:** mark the cell as prohibited or use a carefully chosen large penalty M; ensure M is larger than any feasible assignment total and that a feasible assignment exists.
- **Multiple optimal assignments:** more than one set of independent zeros may yield the same optimum.

**Practice:** cost matrix `[[8,3],[4,6]]`.  **Answer:** P1→J2 and P2→J1; total \(3+4=7\).

---

# REVISION AND PYTHON APPLICATION

## 18. Python verification and connection to data science

The guide's worked calculations are cross-checked with the supplied script. Run from the extracted folder:

```bash
python examples/verify_worked_examples.py
```

**Actual output from the executed verification script:**

```text
UNIT I
mean=5.0000; population variance=4.0000; population SD=2.0000; sample SD=2.1381;
  CV=40.00%
mu3=5.2500; mu4=44.5000; moment skewness=0.65625; beta2=2.78125; excess=-0.21875
regression: y=2.2000+0.6000x; r=0.774597; R2=0.600000
parabola coefficients (a,b,c)=[ 1. -0.  1.]; exponential y=2.0000*3.0000^x
UNIT II
P(A union B)=0.7000; P(B|A)=0.4000; P(A|B)=0.5000; Binomial P(X=2)=0.204800; Poisson
  P(X=2)=0.224042
Normal P(-1<Z<1)=0.682689; Phi(1)=0.841345
UNIT III
z-test z=1.0000; p=0.317311; 95% CI=(48.08,55.92)
t-test t=2.5000; df=8; p=0.036942; 95% CI=(20.1940,24.8060)
chi-square=16.666667; df=1; p=4.4557091e-05; expected=[[20.0, 30.0], [20.0, 30.0]]
one-way ANOVA F=22.7500; p=0.00030221
UNIT IV
NWC cost=1715.00; LCM cost=1319.00; VAM cost=1319.00
MODI costs=[1715.0, 1403.0, 1319.0]; optimal allocation=[[5, 0, 2], [0, 0, 9], [0, 8,
  10]]; LP check=1319.00
Hungarian assignment=[(1, 2), (2, 1), (3, 3)]; total cost=36.00; uncovered
  adjustment=11.00
Unbalanced case: dummy demand=15
PRACTICE CHECKS
practice SD=2.236068; practice t=1.414214, p=0.230200; practice chi-square=2.4000;
  practice ANOVA F=12.0000
Extra bank: U1 mean/median=7.0/7.0; grouped mean=1.833333; r=1.0
Extra bank: Bayes posterior=0.161017; PMF E=1.10, Var=0.49; Poisson P(X<=1)=0.199148;
  Normal upper tail=0.158655
Extra bank: SE=2.00; chi-square GOF=5.0000, p=0.082085; proportion z=1.60, p=0.109599
Extra bank: transport NWC/LCM/VAM=235; dummy supply=15; profit-max assignment=18
All numerical assertions: PASS
```

**Verification method:** the script calculates the values and asserts them against independently hand-derived expected values. Transportation optimality is cross-checked using `scipy.optimize.linprog`. Assignment cost is cross-checked with SciPy's `linear_sum_assignment` routine, which uses a modified Jonker–Volgenant algorithm. This is an independent optimality check, not a claim that SciPy ran the textbook Hungarian steps.

### How these units connect to programming / ML

| Unit concept | Python / data-science connection |
|---|---|
| Mean, variance, SD, correlation | NumPy descriptive statistics and feature analysis |
| Regression and curve fitting | `numpy.polyfit`; linear regression; calibration |
| Binomial / Poisson / Normal | `scipy.stats` PMFs, CDFs, random sampling |
| Confidence intervals and tests | `scipy.stats`; A/B test reasoning (with design assumptions) |
| Transportation | `scipy.optimize.linprog` as an independent LP check |
| Assignment | `scipy.optimize.linear_sum_assignment` as an independent optimal assignment check |

## 19. One-page formula sheet

| Topic | Formula |
|---|---|
| Arithmetic mean | \(\displaystyle \bar{x}=\frac{\sum_i x_i}{n}\); frequency mean \(\displaystyle\bar{x}=\frac{\sum_i f_ix_i}{\sum_i f_i}\) |
| Population variance / SD | \(\displaystyle\sigma^2=\frac{\sum_i(x_i-\mu)^2}{N}\); \(\sigma=\sqrt{\sigma^2}\) |
| Sample variance / SD | \(\displaystyle s^2=\frac{\sum_i(x_i-\bar{x})^2}{n-1}\); \(s=\sqrt{s^2}\) |
| CV | \(\displaystyle \mathrm{CV}=\frac{\mathrm{SD}}{\bar{x}}\times100\%\) |
| Central moment | \(\displaystyle \mu_r=\frac{\sum_i(x_i-\mu)^r}{N}\) |
| Skewness | \(\displaystyle \gamma_1=\frac{\mu_3}{\sigma^3}\) |
| Kurtosis / excess | \(\displaystyle \beta_2=\frac{\mu_4}{\sigma^4}\); excess \(\gamma_2=\beta_2-3\) |
| Correlation | \(\displaystyle r=\frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum_i(x_i-\bar{x})^2\sum_i(y_i-\bar{y})^2}}\) |
| Regression y on x | \(y-\bar{y}=b_{yx}(x-\bar{x})\); \(\displaystyle b_{yx}=r\frac{s_y}{s_x}\) |
| Binomial | \(\displaystyle P(X=x)=\binom{n}{x}p^x(1-p)^{n-x}\); mean \(np\), variance \(np(1-p)\) |
| Poisson | \(\displaystyle P(X=x)=\frac{e^{-\lambda}\lambda^x}{x!}\); mean = variance = \(\lambda\) |
| Normal Z | \(\displaystyle Z=\frac{X-\mu}{\sigma}\) |
| SE of mean (σ known) | \(\displaystyle \mathrm{SE}=\frac{\sigma}{\sqrt{n}}\) |
| Z statistic | \(\displaystyle z=\frac{\bar{x}-\mu_0}{\sigma/\sqrt{n}}\) |
| t statistic | \(\displaystyle t=\frac{\bar{x}-\mu_0}{s/\sqrt{n}}\), df \(n-1\) |
| Chi-square | \(\displaystyle \chi^2=\sum\frac{(O-E)^2}{E}\); independence df \((r-1)(c-1)\) |
| ANOVA | \(\displaystyle F=\frac{MS_{between}}{MS_{within}}\); df \((k-1,N-k)\) |
| Transportation objective | \(\displaystyle \min Z=\sum_i\sum_j c_{ij}x_{ij}\) |
| MODI reduced cost | \(\displaystyle \Delta_{ij}=c_{ij}-u_i-v_j\); all non-basic \(\Delta_{ij}\ge0\) ⇒ optimal (minimization) |
| Hungarian adjustment | Subtract the smallest uncovered value; add it at intersections of two cover lines. |

## 20. Common mistakes checklist

| Mistake | Correction |
|---|---|
| Divide sample variance by n | Use \(n-1\) for the usual unbiased sample variance |
| Mix population and sample SD in CV | State which SD you use |
| Treat \(r=0\) as proof of no relationship | It only indicates no linear correlation in the sample/population measure |
| Use \(P(A\mid B)\) with the wrong denominator | Divide joint probability by \(P(B)\) |
| Use Binomial without fixed n / same p / independence | Verify its model assumptions |
| Read a Z table with the wrong area convention | Identify whether it gives left-tail or mean-to-z area |
| Interpret p as probability H₀ is true | It is a tail probability assuming H₀ and the test model |
| Write “accept H₀” automatically | Prefer “fail to reject H₀” |
| Use chi-square without checking expected counts | Verify approximation conditions or use a suitable exact method |
| Conclude which ANOVA groups differ from a significant F alone | Use a suitable post-hoc comparison |
| Assume NWC is optimal | NWC provides only an initial feasible allocation |
| Forget the \(m+n-1\) basis requirement | Check independent basic cells; handle degeneracy with ε |
| Reverse MODI signs | For minimization use \(Δ=c-u-v\); negative cells can improve cost |
| Ignore plus/minus order in MODI loop | Start `+` at entering cell and alternate around the loop |
| Read assignment cost from reduced matrix | Always total the selected assignments in the original matrix |
| Skip dummy row/column in an unbalanced assignment | Balance the square matrix with a correctly interpreted dummy |

## 21. Unit-wise problem bank (10 questions per unit)

All numerical answer keys below were checked by `examples/verify_worked_examples.py`. Work the question on paper before looking at the compact answer. These are representative practice questions, not predictions of the university paper.

### Unit I — 10 questions

| # | Problem | Answer / check |
|---:|---|---|
| 1 | Find mean, median and mode for `4, 6, 7, 8, 10`. | Mean = 7; median = 7; no mode (all values distinct). |
| 2 | For `2, 4, 6, 8`, find population variance, SD and CV. | Mean = 5; variance = 5; SD = 2.2361; CV = 44.7214%. |
| 3 | Find mean for x: `1,2,3`, f: `2,3,1`. | \(\sum fx/\sum f = 11/6 = 1.8333\). |
| 4 | For `1,2,3`, find central moments \(\mu_2\) and \(\mu_3\). | Mean 2; \(\mu_2\) = 2/3; \(\mu_3\) = 0. |
| 5 | If \(\mu_2=4\) and \(\mu_3=5.25\), find moment skewness. | \(\gamma_1 = 5.25/4^(3/2) = 0.65625\). |
| 6 | If \(\mu_2=4\) and \(\mu_4=44.5\), find kurtosis and excess. | \(\beta_2\) = 2.78125; excess = −0.21875. |
| 7 | Find r for pairs `(1,3),(2,5),(3,7)`. | \(r=1\) (perfect positive linear correlation). |
| 8 | Fit a line to `(1,2),(2,4),(3,5),(4,4),(5,5)`. | \(\hat{y}=2.2+0.6x\); \(r=0.774597\). |
| 9 | Fit a parabola to `(0,1),(1,2),(2,5),(3,10)`. | \(y=1+x^2\). |
| 10 | Fit \(y=a·q^x\) to `(0,2),(1,6),(2,18)`. | \(a=2\), \(q=3\); \(y=2·3^x\). |

**Mini quiz:** (a) Which SD denominator is used for a sample variance? (b) What does negative skewness indicate? (c) Does correlation prove causation?  
**Answers:** (a) \(n-1\); (b) longer left tail; (c) no.

### Unit II — 10 questions

| # | Problem | Answer / check |
|---:|---|---|
| 1 | If P(A)=0.3, find P(Aᶜ). | 0.7. |
| 2 | If P(A)=0.6, P(B)=0.5, P(A∩B)=0.2, find P(A∪B). | 0.9. |
| 3 | If P(A∩B)=0.15 and P(B)=0.3, find P(A\|B). | 0.5. |
| 4 | Prevalence 1%, sensitivity 95%, false-positive rate 5%; find P(disease\|positive). | \(0.0095/(0.0095+0.0495)=0.161017\) (about 16.10%). |
| 5 | X has values 0,1,2 with probabilities 0.2,0.5,0.3. Find E(X), Var(X). | \(\mathbb{E}[X]=1.1\); \(\operatorname{Var}(X)=0.49\). |
| 6 | \(X\sim\operatorname{Binomial}(6,0.5)\). Find P(X=3). | \(\binom{6}{3}(0.5)^6=0.3125\). |
| 7 | X~Binomial(5,0.2). Find mean and variance. | Mean = 1; variance = 0.8. |
| 8 | X~Poisson(3). Find P(X=2). | \(e^{-3}·3^2/2=0.224042\). |
| 9 | X~Poisson(3). Find P(X≤1). | \(e^{-3}(1+3)=0.199148\). |
| 10 | \(X\sim N(70,10^2)\). Find P(60<X<80). | \(P(-1<Z<1)=0.682689\). |

**Mini quiz:** (a) Does a PMF sum to 1? (b) State Binomial mean and variance. (c) State Poisson mean and variance.  
**Answers:** (a) yes; (b) `np`, \(np(1-p)\); (c) both \(\lambda\).

### Unit III — 10 questions

| # | Problem | Answer / check |
|---:|---|---|
| 1 | Distinguish parameter and statistic. | Parameter describes population; statistic is computed from a sample. |
| 2 | Name a sampling method that ensures each department is represented. | Stratified sampling. |
| 3 | Population \(\sigma=12\), n=36. Find SE of \(\bar{x}\). | \(12/\sqrt{36}=2\). |
| 4 | \(\bar{x}=52,\sigma=12,n=36\). Find a 95% Z interval. | `[48.08,55.92]`. |
| 5 | Test \(H_0:\mu=50\) with \(\bar{x}=52,\sigma=12,n=36\) (two-sided). | z=1; p=0.317311; fail to reject at 5%. |
| 6 | For the nine-value sample in Section 12.2, test \(\mu=20\). | t=2.5; df=8; p=0.036942; reject at 5%. |
| 7 | For observed table `[[30,20],[10,40]]`, test independence. | \(\chi^2\)=16.6667; df=1; p≈4.4557×10⁻⁵; reject independence at 5%. |
| 8 | Observed GOF counts `[50,30,20]`, expected `[40,40,20]`. | \(\chi^2\)=5; df=2; p=0.082085; fail to reject at 5%. |
| 9 | For the three groups in Section 12.4, perform one-way ANOVA. | F=22.75; p=0.00030221; reject equal means. |
| 10 | p̂=0.58, p₀=0.50, n=100. Find one-proportion Z statistic and two-sided p-value. | z=1.6; p=0.109599; fail to reject at 5%. Use only if a proportion test is intended by the lecturer's “p-test” label. |

**Mini quiz:** (a) What does p≤α imply? (b) What are df for chi-square independence in a 3×4 table? (c) Does significant ANOVA identify the differing pair?  
**Answers:** (a) reject H₀; (b) \((3-1)(4-1)=6\); (c) no, use post-hoc comparisons.

### Unit IV — 10 questions

| # | Problem | Answer / check |
|---:|---|---|
| 1 | Supply `[30,20,10]`, demand `[15,25,20]`: is the problem balanced? | Both total 60; balanced. |
| 2 | Supply `[20,30]`, demand `[10,25]`: balance the problem. | Add dummy destination demand 15. |
| 3 | Apply NWC to cost `[[4,8],[6,5]]`, supply `[20,30]`, demand `[25,25]`. | Allocations \(x_{11}=20,x_{21}=5,x_{22}=25\); cost 235. |
| 4 | Apply Least Cost to the same 2×2 problem. | Same allocations for this matrix; cost 235. |
| 5 | Apply VAM to the same 2×2 problem. | First choose row 1 (penalty 4), allocate 20 to cell (1,1); final cost 235. |
| 6 | For the allocation in #3, compute MODI Δ₁₂. | Potentials u₁=0, v₁=4, u₂=2, v₂=3; Δ₁₂=8−0−3=5, non-negative. |
| 7 | How many basic cells are needed for an m=3, n=4 non-degenerate transportation basis? | \(m+n-1=6\); if only five independent basics, add ε in an independent cell. |
| 8 | In Section 16, find the first entering cell, θ and next cost. | S3-D2; Δ=−52; θ=6; new cost 1403. |
| 9 | Solve the 3×3 assignment example in Section 17. | P1→J2, P2→J1, P3→J3; minimum cost 36. |
| 10 | Maximize profit matrix `[[10,5],[6,8]]`. | P1→J1, P2→J2; maximum profit 18. |

**Mini quiz:** (a) What is NWC used for? (b) What does a negative MODI Δ mean in minimization? (c) What is an independent zero in Hungarian assignment?  
**Answers:** (a) initial feasible solution; (b) that cell can enter to reduce cost; (c) a zero selected so no other selected zero shares its row or column.

## 22. Core 20 revision problems

For a shorter final revision, prioritize these representative problems from the four banks (not an official prediction list):

| Unit | Core problems |
|---|---|
| I | Mean/SD/CV; moments/skewness; correlation; regression; exponential fit |
| II | Bayes theorem; expectation/variance; Binomial; Poisson; Normal table |
| III | Standard error/CI; Z test; t test; chi-square; ANOVA |
| IV | NWC; VAM; MODI loop; unbalanced / degeneracy; Hungarian adjustment |

## 23. Timed 30-mark practice paper

**Suggested practice time:** 60 minutes. This is a self-test, not an official examination duration or predicted paper.

| Question | Marks | Task |
|---|---:|---|
| Q1 — Unit I | 8 | For data `2,4,4,4,5,5,7,9`, calculate mean, population SD, CV and moment skewness. |
| Q2 — Unit II | 6 | If X~Binomial(5,0.2), find P(X=2), mean and variance; then standardize x=80 for N(70,10²). |
| Q3 — Unit III | 8 | For the sample in Section 12.2, test H₀: \(\mu=20\) using a two-sided one-sample t test at 5%; state df, statistic, p-value and conclusion. |
| Q4 — Unit IV | 8 | Solve the assignment matrix in Section 17 using row/column reductions, zero-line adjustment and final original-cost calculation. |
| **Total** | **30** | |

**Answer checkpoints:** Q1: mean 5, SD 2, CV 40%, skewness 0.65625. Q2: 0.2048, mean 1, variance 0.8, z=1. Q3: t=2.5, df=8, p=0.036942; reject H₀. Q4: P1→J2, P2→J1, P3→J3; cost 36.

## Sources and references

**Syllabus and prescribed reading (from the supplied OE prompt):**

1. Peter O'Neil, *Advanced Engineering Mathematics*, 7th edition.
2. B. V. Ramana, *Higher Engineering Mathematics*.
3. Marvin J. Greenberg, *Advanced Engineering Mathematics*.
4. B. S. Grewal, *Higher Engineering Mathematics*.
5. N. P. Bali and H. K. Das, engineering mathematics texts listed in the course prompt.

**Online references actually checked for computational API behavior and additional study (accessed 21 Dec 2026):**

6. SciPy 1.17.0, `scipy.stats.ttest_1samp` — one-sample t-test statistic, p-value and degrees of freedom. <https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.stats.ttest_1samp.html>
7. SciPy 1.17.0, `scipy.optimize.linprog` — linear programming formulation used for independent transportation optimality verification. <https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.optimize.linprog.html>
8. SciPy 1.17.0, `scipy.stats.chi2_contingency` — Pearson chi-square test and expected-frequency notes. <https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.stats.contingency.chi2_contingency.html>
9. SciPy 1.17.0, `scipy.optimize.linear_sum_assignment` — independent assignment solver and cost calculation. <https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.optimize.linear_sum_assignment.html>
10. NPTEL, *Operations Research Applications – Linear and Integer Programming*, course 110106059; transportation and assignment modules. <https://archive.nptel.ac.in/content/syllabus_pdf/110106059.pdf>
11. NPTEL, *Probability Theory for Data Science*, course 111106525; probability, random variables and distributions. <https://www.nptel.ac.in/courses/111106525>
12. NPTEL, *Introduction to Operations Research*, course 110106062; includes transportation and assignment problem modules. <https://www.nptel.ac.in/courses/110106062>

## Changelog and verification record

| Version | Date | Change |
|---|---|---|
| 1.0 | 20 Dec 2026 | First HTML-based pilot guide and numerical verifier. |
| 2.0 | 21 Dec 2026 | First LaTeX-backed edition with typeset mathematics, six figures, expanded traceability and numerical verification. |
| 3.0 | 21 Dec 2026 | Applied the complete `create_pdf.zip` production skill: refined cover motif, more balanced process-diagram pages, explicit source/version traceability, updated coverage pages, reproducible dependencies, bundled QA scripts and full page-by-page render inspection. |

**Source limitation:** the original university syllabus PDF was not attached in this turn. This guide uses the uploaded syllabus transcription and full OE prompt. No laboratory list was specified for this OE, so none is invented. The term “p-test” remains ambiguous and is explicitly flagged for confirmation with the course instructor.

**Execution status:** the Python verifier was executed successfully on Python 3.13.5, NumPy 2.3.5 and SciPy 1.17.0. All numerical assertions passed. The PDF was rebuilt with Pandoc 3.1.11.1 and XeLaTeX (two passes), then rendered page-by-page for visual QA. Online documentation links were checked on 21 Dec 2026; SciPy API references are pinned to the locally tested 1.17.0 documentation.

---

**End of BSH24OE07 Computational Techniques guide.**
