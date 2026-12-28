# 10. Covariance, Pearson and Spearman correlation, coefficient of determination, correlation vs causation

Sources: Lecture 9 slides [L9 slide n], video L13 parts 1 and 2 transcripts [L13], Seminar 9 slides, sheet, solutions and Excel files [Sem9 Qn], Lecture 10 slides [L10 slide n]. "Lecturer:" marks points added verbally.

## 1. Association between numerical variables

Chi-square deals with two categorical variables (file 09). Correlation deals with two **numerical** variables: income and expenditure, height and weight, ice cream sold on a beach and the number of people attacked by sharks [L13]. Correlation states the extent to which two numerical variables are associated, as a number between -1 and +1.

Shapes of association [L13]:
- **Monotonic**: keeps moving in one direction (it may be curved).
- **Non-monotonic**: changes direction, for example a quadratic rise then fall, or up, down, up.
- **Linear**: a straight line describes it. Pearson measures this only.

**Always plot first** (a scatter plot: one point per individual, x horizontal, y vertical) [L9; L10 slide 4; L13].

## 2. Covariance

**What:** the average product of the two variables' deviations from their means.

cov(x, y) = Σ (x - x̄)(y - ȳ) / (n - 1)

x, y = paired observations; x̄, ȳ = sample means; n = number of pairs; n - 1 because it is calculated from a sample.

**Why it works:** a point above average on both (or below on both) gives a positive product. A point above on one and below on the other gives a negative product. The sum shows which pattern dominates [L13].

- cov > 0: similar behaviour; large x goes with large y, small with small.
- cov < 0: opposite behaviour; large x goes with small y.

Variance is the one-variable version: s² = Σ(x - x̄)²/(n - 1). Deviations are squared because unsquared they cancel to zero; s is its square root [L13].

**Why not stop at covariance:** its units come from the units of x and y, so its size changes with the measurement scale and cannot tell you the strength of the association [L13].

## 3. Pearson's correlation coefficient

Full name: Pearson's product moment correlation coefficient. Measures the degree of **linear** association. Sample value r estimates the population value ρ (rho), which is usually unknown [L13].

r = Σ (x - x̄)(y - ȳ) / [ (n - 1) s_x s_y ] = cov(x, y) / (s_x s_y)

s_x, s_y = sample standard deviations. Dividing by them **normalises** the covariance: r has no units, lies in [-1, 1] and can be compared across data sets [L13].

Equivalent hand form (the (n - 1) cancels): r = S_xy / √(S_xx S_yy), with S_xy = Σ(x - x̄)(y - ȳ), S_xx = Σ(x - x̄)², S_yy = Σ(y - ȳ)².

| r | Meaning |
|---|---|
| +1 | perfect positive linear association: all points on a rising line |
| between 0 and 1 | positive; tighter cloud gives larger r |
| 0 | no **linear** association |
| between -1 and 0 | negative; compare absolute values for strength |
| -1 | perfect negative: all points on a falling line |

- The **slope of the line does not matter** for r; what matters is how close the points are to a straight line [L13]. "It describes how close the relationship is to a perfect line" [L9 slide 13].
- Draw an ellipse round the cloud: the narrower it is, the stronger the correlation [L13].
- Perfect correlations are very rare in practice [L13].
- **How strong is strong?** The lecturer calls 0.7 strong and says it depends on the application: 0.2 between test scores is hardly worth attention, while in behavioural science 0.2 is often noteworthy. There is no fixed cut-off [L13 video part 2].

### Video example: maths and biology marks [L13 video part 2]
Ten students sit a maths test (x) and a biology test (y). Plot first: the cloud looks linear. r = **0.733**: a fairly strong positive linear association; students with higher maths marks tend to have higher biology marks. r² = 0.54: about **54%** of the variability is explained by the linear association, 46% is not.

Picture for the sign of the covariance: draw lines at x̄ and ȳ. Points top right and bottom left give positive products, points top left and bottom right give negative ones. Mostly positive products mean positive covariance and positive r.

**Confidence interval for ρ.** r is an estimate with a standard error, so an interval can be built. The lecturer says the calculation is for interest or a seminar challenge and not to worry about it.

### Lecture example [L9 slides 10-15]
184 countries, 2018: fertility (babies per woman) and child mortality (deaths under age 5 per 1000 born). r = 0.865.
Sentence: "Countries with higher fertility tend to have higher child mortality." This is a statement about an association across countries; it does not say one causes the other.

## 4. When Pearson misleads

"Correlation coefficient is just a number like mean and standard deviation. Always check whether it makes sense, for example by plotting the data" [L9 slide 16].

| Situation | What happens |
|---|---|
| Curved (for example U or inverted U) pattern | r can be 0 although there is a clear relationship [L13] |
| One outlier | r can be 0.92 when almost all points have the same x and there is no linear relationship [L13] |
| Several subgroups | Each group shows a clear negative trend, yet r = 0 overall. An illustration of **Simpson's paradox**: the relationship exists within groups and disappears when the data are aggregated [L9 slides 17-18] |
| Odd shapes | A scatter drawing a dinosaur also has r = 0; whether there is "a relationship" is for you to judge from the plot [L9 slides 19-20] |

(The last three slides use fake data adapted from Spiegelhalter, The Art of Statistics.)

## 5. Spurious correlation and causation

- A **false negative** (r near 0 when a relationship is there) is not good. A **false positive** (apparent correlation where no real relationship exists) may have serious consequences. These false positives are **spurious correlations**: basically coincidence [L9 slide 21].
- Films featuring Nicolas Cage per year vs swimming pool drownings, 1999-2009: r = 0.666 [L9 slide 22].
- Per capita margarine consumption vs divorce rate in Maine, 2000-2009: r = 0.992 [L9 slide 23].
- In silly cases common sense tells you there is no real link. Sometimes it is harder [L9 slide 24].
**Four explanations for an association between A and B** [L13 video part 2]: (1) chance; (2) A causes B; (3) B causes A; (4) one or more other variables cause both. Ice cream and shark bites: hot weather brings more people to the beach, raising both sales and bites (4).

- The slides say spurious correlations are produced by **something else** affecting the variables [L9 slide 25]:
  - Homelessness and murder rate: level of poverty/unemployment may drive both.
  - Vaccines and autism: children are vaccinated at about the age when symptoms of autism start to appear.
- Why we care: ultimately we want to prove that A caused B, because then changing A should change B [L9 slides 26, 28]. Does homelessness cause crime? Do vaccines cause autism? The slide answer: **NO**.
- **Correlation DOES NOT IMPLY causation** [L9 slide 27].
- Humans see patterns everywhere, a useful evolutionary skill; with today's volume of data we start to "see ghosts" [L9 slide 29].
- Regression does not remove the problem (file 11).

**Template for critiquing an over-claim:** "The data show that higher X tends to go with higher Y. This does not show that changing X would change Y. A third factor such as Z could affect both, the link could be coincidence, and the pattern should be checked on a scatter plot for curvature, outliers and subgroups."

## 6. Spearman's rank correlation (Spearman's rho)

**What:** Pearson's correlation applied to the **ranks** of the data [Sem9 Q2].

**Why / when:** used with **ordinal** (ranked) data, such as strongly agree to strongly disagree; with numerical data and a linear pattern keep Pearson [L13 video part 2]. It measures **monotonic** association, so it handles a curved relationship that keeps going the same way. It cannot handle one that changes direction [Sem9 Q3]. Ranking discards the actual values, so some information and precision are lost [Sem9 Q2].

r_s = Pearson formula applied to rank(x) and rank(y). This is the only method the materials give; use it, especially with ties.

### How to rank (from the Seminar 9 sheet)
1. Write the scores in order, smallest on the left:
   8 9 9 10 12 13 14 14 14 15 17 21 22 22 22 22
2. Count them (16).
3. Number them 1 to 16 from left to right; the last number must equal the count.

   | score | 8 | 9 | 9 | 10 | 12 | 13 | 14 | 14 | 14 | 15 | 17 | 21 | 22 | 22 | 22 | 22 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |

4. Identical scores are **ties**: two 9s, three 14s, four 22s.
5. Tied scores share the middle (average) of their positions. 9s: positions 2, 3 give 2.5 each. 14s: positions 7, 8, 9 give 8 each. 22s: positions 13 to 16 give 14.5 each. Odd-sized ties give a whole number, even-sized give a half.

## 7. Coefficient of determination

R² = r² (simple linear regression). The proportion of the variability in the outcome y that is explained by (can be predicted from) its linear relationship with x [L13/L14; L10 slide 22; Sem9 Q4].

- r = 0.943 gives R² = 0.889, about 89% [L14 advertising and sales, 13 companies].
- r = 0.865 gives about 0.75 [L10].
- Between 0 and 1; it loses the sign of r.
- It is **not** the percentage of points on the line, and it is not evidence of causation.
More in file 11.

## 8. Common traps
- Using Pearson without a plot, or on curved data.
- Reading r = 0 as "no relationship" (it means no linear one).
- Reading r as a slope, or r = 0.8 as "80%".
- Comparing covariances across different units.
- Judging a negative r as weaker than a smaller positive one: compare absolute values.
- Causal wording: "leads to", "because of", "the effect of".
- Spearman: applying the formula to raw values, or mishandling ties.

---

# Seminar 9 questions (correlation)

## Sem9 Q1: three data sets with the same r

**Question.** Sheet 1 gives three pairs of variables. a) Calculate Pearson's r for each pair (use Excel). What do you find? b) Scatter plot the three data sets and comment.

| x1 | y1 | x2 | y2 | x3 | y3 |
|---|---|---|---|---|---|
| 10 | 8.04 | 10 | 9.14 | 8 | 6.58 |
| 8 | 6.95 | 8 | 8.14 | 8 | 5.76 |
| 13 | 7.58 | 13 | 8.74 | 8 | 7.71 |
| 9 | 8.81 | 9 | 8.77 | 8 | 8.84 |
| 11 | 8.33 | 11 | 9.26 | 8 | 8.47 |
| 14 | 9.96 | 14 | 8.10 | 8 | 7.04 |
| 6 | 7.24 | 6 | 6.13 | 8 | 5.25 |
| 4 | 4.26 | 4 | 3.10 | 19 | 12.50 |
| 12 | 10.84 | 12 | 9.13 | 8 | 5.56 |
| 7 | 4.82 | 7 | 7.26 | 8 | 7.91 |
| 5 | 5.68 | 5 | 4.74 | 8 | 6.89 |

### Solution
**a)** For (x1, y1): n = 11, x̄ = 9, ȳ = 7.50091, s_x = 3.31662, s_y = 2.03157, Σ(x - x̄)(y - ȳ) = 55.01.
r = 55.01 / (10 x 3.31662 x 2.03157) = **0.8164**.
Second pair: ȳ = 7.50091, s_y = 2.03166, sum = 55.00, r = 0.8162. Third: ȳ = 7.50091, s_y = 2.03058, sum = 54.99, r = 0.8165. (x̄ = 9 and s_x = 3.31662 in all three.)
All three give r = 0.816. Taken at face value this suggests a strong positive linear relationship in each.

**b)** Plots:
- (x1, y1): a scattered but straight rising cloud. Linear; Pearson is appropriate.
- (x2, y2): a smooth curve that rises and then turns down. Obvious curvature; Pearson is inappropriate.
- (x3, y3): ten points in a vertical line at x = 8 and one point at (19, 12.5) in the top right. That single observation exerts **undue influence**; Pearson is inappropriate.

Moral: ALWAYS plot before calculating a correlation coefficient. Excel tools used: `AVERAGE`, `SQRT(VAR(...))`, scatter chart.

## Sem9 Q2: seven pairs, covariance, Pearson, Spearman

**Question.** (1,5) (3,7) (4,6) (5,8) (7,9) (3,6) (5,7). a) Produce a suitable plot. b) Compute the covariance. c) Pearson's r. d) Spearman's correlation.

### Solution
**a)** Scatter plot of y against x. Points rise from (1,5) to (7,9) in a roughly straight band. Label both axes (the slide plot [Sem9 slide 5] is a plain scatter).

**b)** x̄ = 28/7 = 4, ȳ = 48/7 = 6.857143.

| x | y | x - x̄ | y - ȳ | product | (x - x̄)² | (y - ȳ)² |
|---|---|---|---|---|---|---|
| 1 | 5 | -3 | -1.857 | 5.571 | 9 | 3.449 |
| 3 | 7 | -1 | 0.143 | -0.143 | 1 | 0.020 |
| 4 | 6 | 0 | -0.857 | 0 | 0 | 0.735 |
| 5 | 8 | 1 | 1.143 | 1.143 | 1 | 1.306 |
| 7 | 9 | 3 | 2.143 | 6.429 | 9 | 4.592 |
| 3 | 6 | -1 | -0.857 | 0.857 | 1 | 0.735 |
| 5 | 7 | 1 | 0.143 | 0.143 | 1 | 0.020 |
| Sum | | | | 14.000 | 22 | 10.857 |

cov = 14/6 = **2.333**.

**c)** s_x = √(22/6) = 1.914854; s_y = √(10.857/6) = 1.345185.
r = 2.333/(1.914854 x 1.345185) = **0.906**: strong positive linear association.

**d)** Rank each variable separately, averaging ties. x sorted 1,3,3,4,5,5,7 gives ranks 1, 2.5, 2.5, 4, 5.5, 5.5, 7. y sorted 5,6,6,7,7,8,9 gives 1, 2.5, 2.5, 4.5, 4.5, 6, 7.

| (x, y) | rank x | rank y | dev x | dev y | product |
|---|---|---|---|---|---|
| (1,5) | 1 | 1 | -3 | -3 | 9 |
| (3,7) | 2.5 | 4.5 | -1.5 | 0.5 | -0.75 |
| (4,6) | 4 | 2.5 | 0 | -1.5 | 0 |
| (5,8) | 5.5 | 6 | 1.5 | 2 | 3 |
| (7,9) | 7 | 7 | 3 | 3 | 9 |
| (3,6) | 2.5 | 2.5 | -1.5 | -1.5 | 2.25 |
| (5,7) | 5.5 | 4.5 | 1.5 | 0.5 | 0.75 |
| Sum | | | | | 23.25 |

Mean rank 4 for both; s = 2.12132 for both; cov of ranks = 23.25/6 = 3.875.
r_s = 3.875/(2.12132 x 2.12132) = **0.861**.
Slightly smaller than r = 0.906, reflecting the information lost by using ranks.

## Sem9 Q3: which coefficient? (from Clegg, Simple Statistics)

**Question.** For three data sets in the Excel file, use scatter plots to decide what kind of relationship is shown, state whether Pearson or Spearman is more appropriate, and calculate by hand.

The official solution comments on the plots only and gives no hand calculation. The calculations below were done for this file.

### Solution: Dataset 1 (n = 16)
(A, B): (1,1) (4,2) (3,3) (6,3) (6,5) (8,5) (9,6) (1,12) (7,7) (9,9) (6,9) (5,10) (7,11) (5,13) (3,12) (2,14).

Plot: a sideways U (open to the right). **Neither** coefficient is appropriate: Pearson is restricted to linear association; Spearman allows curves only if monotonic. So do not calculate one. For illustration of why: r = -0.081 and r_s = -0.104, both near zero despite a clear pattern.

### Solution: Dataset 2 (n = 5)
Plot: all points on a falling straight line. Perfect negative linear association; Pearson is appropriate.
x̄ = 24/5 = 4.8, ȳ = 37/5 = 7.4.

| A (x) | B (y) | x - x̄ | y - ȳ | product | (x - x̄)² | (y - ȳ)² |
|---|---|---|---|---|---|---|
| 8 | 1 | 3.2 | -6.4 | -20.48 | 10.24 | 40.96 |
| 7 | 3 | 2.2 | -4.4 | -9.68 | 4.84 | 19.36 |
| 5 | 7 | 0.2 | -0.4 | -0.08 | 0.04 | 0.16 |
| 3 | 11 | -1.8 | 3.6 | -6.48 | 3.24 | 12.96 |
| 1 | 15 | -3.8 | 7.6 | -28.88 | 14.44 | 57.76 |
| Sum | | | | -65.6 | 32.8 | 131.2 |

r = -65.6/√(32.8 x 131.2) = -65.6/65.6 = **-1**. (In fact y = 17 - 2x.)

### Solution: Dataset 3 (n = 12)
Plot: positive, slightly curved, monotonic. **Spearman** is appropriate. The curve is slight, so Pearson could probably be defended; the official solution notes these judgements are very subjective.

| A | B | rank A | rank B | dev A rank | dev B rank | product | (dev A)² | (dev B)² |
|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 1 | 1.5 | -5.5 | -5 | 27.5 | 30.25 | 25 |
| 3 | 5 | 3 | 3 | -3.5 | -3.5 | 12.25 | 12.25 | 12.25 |
| 5 | 8 | 5.5 | 5 | -1 | -1.5 | 1.5 | 1 | 2.25 |
| 5 | 11 | 5.5 | 7.5 | -1 | 1 | -1 | 1 | 1 |
| 8 | 12 | 8 | 9.5 | 1.5 | 3 | 4.5 | 2.25 | 9 |
| 11 | 14 | 10 | 11 | 3.5 | 4.5 | 15.75 | 12.25 | 20.25 |
| 4 | 4 | 4 | 1.5 | -2.5 | -5 | 12.5 | 6.25 | 25 |
| 2 | 7 | 2 | 4 | -4.5 | -2.5 | 11.25 | 20.25 | 6.25 |
| 7 | 10 | 7 | 6 | 0.5 | -0.5 | -0.25 | 0.25 | 0.25 |
| 10 | 11 | 9 | 7.5 | 2.5 | 1 | 2.5 | 6.25 | 1 |
| 13 | 12 | 11 | 9.5 | 4.5 | 3 | 13.5 | 20.25 | 9 |
| 15 | 15 | 12 | 12 | 5.5 | 5.5 | 30.25 | 30.25 | 30.25 |
| Sum | | | | | | 130.25 | 142.5 | 141.5 |

Mean rank = 6.5. r_s = 130.25/√(142.5 x 141.5) = **0.917**.
(For comparison, Pearson on the raw values: x̄ = 7, ȳ = 9.417, S_xy = 164, S_xx = 220, S_yy = 156.917, r = 0.883.)

Interpretation: "As A increases, B consistently tends to increase."

## Sem9 Q4
Correlation, R² and regression on 190 infants: the whole question is in file 11.
