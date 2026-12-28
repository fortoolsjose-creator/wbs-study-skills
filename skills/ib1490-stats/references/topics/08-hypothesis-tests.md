# 08. Hypothesis tests: logic, t tests, z tests for proportions, p values

Sources: Lecture 8 slides [L8], Lecture 9 videos on hypothesis testing parts 1 and 2 [L9 video], Lecture 10 videos part 1 and 2 [L10 video], Lecture 10 slides [L10], Seminar 7 [Sem7], Seminar 8 [Sem8], Formulae and Statistical Tables. Slide numbers are PDF page numbers. "Lecturer:" marks points made on the videos. The chi-squared test of independence is covered in its own topic file; here it appears only where it compares two proportions.

Exam context [L10 slides]: 2 hour open-book paper, 80% of the module, focus on understanding and interpretation. Follow instructions exactly and **show all working**: a calculator answer without steps and formulas earns no marks.

## 1. Which test do I use?

### Decision guide [L8 slides 9 to 12; Sem8 slide 4]
```
What are you testing?

MEANS
  Large sample and/or population SD known?
      yes -> z test
      no  -> t test
  (Module advice: for large samples t and z agree, so you may use t in all cases [Sem7 slide 2])

  Which t test?
      one sample compared with a fixed value µ0          -> ONE SAMPLE t
      two separate, independent groups                   -> TWO SAMPLE t
      same people twice, or matched pairs (twins)        -> PAIRED t

PROPORTIONS / CATEGORIES
  Do the variables have more than 2 levels?
      yes -> chi-squared test
      no  -> large sample and proportions not too extreme?
                 yes -> z test (chi-squared gives the same result for a 2x2 table)
                 no  -> chi-squared test (this is the branch on the lecture flowchart)
```

| Test | Use for | Assumptions | Do not use when |
|---|---|---|---|
| z (means) | mean against a value, or two means | Normal population with known SD, or large sample (CLT) | small sample with unknown SD |
| One sample t | mean against µ0 | data from a Normal population; SD unknown | small and clearly non-Normal data |
| Two sample t | two independent means | independent groups; each from a Normal population; equal population variances | groups are linked |
| Paired t | two linked measurements | pairs matched; differences treated as one Normal sample | groups unrelated |
| z (proportions) | two proportions, or one against a value | large n, proportions not near 0 or 1 | small samples; more than 2 categories |
| Chi-squared | two categorical variables | categorical counts | numerical data |

The lectures list z tests and t tests as also comparing a single value: z for "a proportion to a hypothesised value" [L8 slide 13], t also for regression coefficients [L8 slide 14]. No formula or worked example for a one-proportion z test appears in the materials or on the formula sheet.

Chi-squared can compare two proportions, test independence and assess goodness of fit; it is the most common test for contingency tables [L8 slide 16].

## 2. The logic of hypothesis testing

### Idea
Assume nothing is going on (the **null hypothesis**), work out what samples would look like in that world, and see whether your sample looks unusual there. The null is what we assume to be true unless we have evidence against it [L8 slide 27].

### The five steps [L8 slide 8] (write them every time)
1. State **H0** (the null).
2. State **H1** (the alternative).
3. **Assume H0 is true.**
4. Calculate the test statistic and the p value.
5. Conclude, in context.

The same flow in other words: define the null, choose a statistic, define its distribution, ask whether the observed statistic is extreme under a chosen critical p value [L8 slide 7].

Lecturer: always follow all five steps; say explicitly that you assume H0, so it is clear what you are testing against [L10 video].

### Hypotheses are about the population
Write µ (or p) in hypotheses, never x̄ or p̂. Lecturer: students often get this wrong. Sample means will nearly always differ; the question is whether they differ **enough** to suggest a real difference between the population means [L10 video part 2].

Equivalent forms: H0: µA = µB is the same as H0: µA − µB = 0.

### Test statistic
```
statistic = (what you observed − what H0 says) / standard error
```
It counts how many standard errors your result is from the null value.

### p value [L8 slide 36]
**The probability of observing a result as extreme as ours, or more extreme, if the null hypothesis is true.**

It is **not** the probability that H0 is true, and not the probability that the result "happened by chance". Flag: in L10 video part 1 the wording slips to "the probability of the population mean is not different to 200 is really small". Use the slide definition above in the exam.

### Significance level α and decision
- α is chosen **in advance**, usually 5%.
- p < α: statistically significant; reject H0; "we have evidence that ...".
- p ≥ α: do not reject H0; "we have no evidence that ...". Do not write that H0 has been proved.

Critical value route [L10 video part 1]: for a two-sided test put α/2 in each tail; if |t| exceeds the table value for α/2, the statistic is in the **rejection region**, so p < α.

### Wording of the evidence, as used in the official solutions
The lecture scale is in section 2b. The official solutions use these phrases:

| p value in the solution | Wording | Where |
|---|---|---|
| P < 0.001 | very strong evidence | Sem8 Q3 |
| 0.002 < P < 0.01 | strong evidence | L8 exam question |
| P < 0.01 | strong evidence | L10 pizza |
| 0.01 < P < 0.02 | strong evidence | Sem7 Q2c |
| P = 0.023, 0.03, 0.02 to 0.05 | "some evidence" / "evidence" | Sem7 Q5, Sem8 Q2, Sem7 Q2a |
| P > 0.1 | no evidence | Sem7 Q1, Q3, Sem8 Q1 |

### One tailed and two tailed [L8 slides 37 to 39]
- **Two tailed** (non-directional): H1 says "different". p counts both tails.
- **One tailed** (directional): H1 says "larger" (or "smaller"). p counts one tail, so it is half the two-tailed value for a symmetric statistic.

Lecturer: use a two-sided test even when the sample mean already points one way. If you already knew the direction you would not need to test it [L10 video part 1]. The January 2022 paper asks you to explain what a two-sided test is and why it suits a "is the mean different" question: it allows for a difference in either direction.

### Errors
Type I and Type II errors, α, β and power are defined in section 2b [L9 video]. A related idea appears in the correlation lecture [L9 slides], which calls "a relationship appears when there is none" a **false positive** (potentially serious consequences; spurious correlations are coincidences) and "no correlation shown when a relationship exists" a **false negative**.

### Statistical significance and practical significance
With large samples, tests tend to produce significant results. A significant difference may be too small to matter [Sem7 Q5]. Always report the **size** of the difference in real units next to the p value.

### Caveats about the method [L8 slide 18]
Hypothesis tests come with conditions: know the assumptions of the statistic you use. Testing has fallen somewhat out of favour and alternatives such as Bayesian statistics have grown, yet it remains the most popular way of conducting research.

## 2b. The lecture videos on hypothesis testing [L9 video parts 1 and 2]

**Key messages (lecturer).** We look for **evidence**, never proof. H0 is always "no difference, no effect, no relationship". **Absence of evidence is not evidence of absence**: a large p means "do not reject", never "accept H0"; a real difference may exist that the sample was too small to detect. A small p shows strong evidence that a difference exists and says nothing about its size. With a large sample a trivial difference (0.2 g of cereal) can be significant.

**Lecturer's p value guide.** p is a continuous scale; 0.05 is a convention, so avoid treating 0.049 and 0.051 as opposites.

| p | Wording |
|---|---|
| above 0.10 | little or no evidence of a difference or relationship |
| 0.05 to 0.10 | weak evidence |
| 0.01 to 0.05 | evidence |
| below 0.01 | strong evidence |
| below 0.001 | very strong evidence |

This table is on the L9 part 1 slides (after Bland, 2000). Use it for wording in the exam.

Software showing p = 0.000 means p is below 0.001.

**Worked example: cereal packets (one sample z test).** Target µ = 368 g; σ = 15 g (assumed known); n = 40; x̄ = 372.5 g.
1. H0: µ = 368. 2. H1: µ ≠ 368. 3. Assume H0.
4. z = (372.5 − 368) / (15/√40) = **1.90** (two decimals, to match the table). Table: area left of 1.90 = 0.9713, so one tail 0.0287 and **p = 0.0574**.
5. p is just above 0.05. Black and white answer: the data are consistent with 368 g. **Better answer (lecturer):** the evidence is weak and borderline; recommend testing a larger sample.

**When can the z test be used?** The sample mean is (approximately) Normal if the data are Normal and σ is known, or if n is large (CLT). Small n with σ unknown: use a t test, assuming Normal data. With large n, z and t give practically the same result, so a t test can always be used when the data are Normal.

**One sided tests (lecturer's warning).** A one sided 5% test has a smaller critical value (1.645 against 1.96), so it rejects more easily. Switching to one sided after seeing a result of, say, z = 1.80 is wrong. And if the result falls in the other direction you cannot reject, however extreme it is. Use it only in rare cases where only one direction is possible.

**Type I and Type II errors.**
| | H0 true | H0 false |
|---|---|---|
| Reject H0 | **Type I error** (false positive), probability α | correct, probability 1 − β = **power** |
| Do not reject H0 | correct | **Type II error** (false negative), probability β |

β depends on the size of effect of interest and the sample size. Courtroom: H0 = innocent; Type I convicts an innocent person; Type II frees a guilty one. The lecturer says this is for completeness and not to worry about calculating β.

**Recording slips:** "p is greater than 0.5" means 0.05; one tail is 0.0287 (heard as 0.087).

## 3. Reading p values from the tables

**t table**: upper tail areas, row ν.
1. Take |t|.
2. In row ν find the two values either side of |t|.
3. Read their column headings (one-tail areas).
4. **Double** them for a two-tailed test.
5. State a range, for example 0.02 < p < 0.05.

If |t| is beyond the last column, p is smaller than double the smallest area shown. If ν is large (above 120), use the 120 or ∞ row; the module solutions say it makes no difference. Remember the tail order: a **bigger** |t| gives a **smaller** p.

**z table**: area to the left. One tail = 1 − Φ(|z|); two tails = 2 × (1 − Φ(|z|)).

## 4. The t distribution [L8 slide 15; L10 video part 1]

- When the data come from a Normal population and σ is unknown, the standardised sample mean follows **Student's t distribution**, introduced by William Gosset under the pen name "Student".
- t corrects for using the sample standard deviation s in place of σ. In small samples s varies considerably from sample to sample.
- Shape: symmetric and bell shaped like the Normal, with **fatter tails**. So the 95% multiplier exceeds 1.96.
- One parameter: **degrees of freedom**, ν = n − 1 for one sample (one degree of freedom is used up estimating the standard deviation).
- As n grows, t approaches the standard Normal (the lecture shows n = 26 already very close; small-sample picture: ν = 5 against Normal).
- The derivation assumes Normal data; with large samples the CLT means this matters much less [L8 slide 15].
- t is the most common test in mean comparison and regression, and works when σ is unknown and n is small [L8 slide 14].

## 5. One sample t test

**What:** is the population mean equal to a claimed value µ0?
```
t = (x̄ − µ0) / (s/√n),     ν = n − 1
```
x̄ sample mean; µ0 hypothesised population mean; s sample standard deviation; n sample size.

### Worked example: frozen dinners [L10 video part 1]
Claim on the packet: mean calorie content 200. Sample of 12 dinners, values roughly 189 to 221, assumed from an approximately Normal distribution.
1. H0: µ = 200.
2. H1: µ ≠ 200.
3. Assume H0.
4. s = 10.9969, t = 2.60 (as stated), ν = 11. Table: t(11, 0.025) = 2.201 and t(11, 0.01) = 2.718. So one-tail area is between 0.01 and 0.025 and **0.02 < p < 0.05**.
5. p < 0.05: statistically significant. We have evidence to reject H0 that the mean is 200 calories. The sample mean suggests the true mean may be **greater** than 200. (The test stays two-sided.)

Discrepancy: the transcript gives x̄ = 208.5, which would give t = 2.68. A mean of 208.25 gives exactly t = 2.60, so "208.5" is probably a transcription or speaking slip. The conclusion is the same either way. The transcript also says "bigger than 0.01", a looser bound than the 0.02 above. The individual data values are not in the materials.

### Sem7 Q1: chemical yield [Sem7 Q1; Sem7 slides 3 to 11]
**Question.** A process has produced on average 800 tons of chemical per day. Last week's daily yields: 785, 805, 790, 793, 802 tons. Do the data indicate that the average yield differs from 800? Test at 5%.

#### Solution
1. H0: µ = 800.
2. H1: µ ≠ 800.
3. Assume H0.
4. x̄ = 3975/5 = 795. Deviations: −10, 10, −5, −2, 7; squares sum to 278; s² = 278/4 = 69.5; s = 8.3367.
   t = (795 − 800)/(8.3367/√5) = −5/3.728 = **−1.34**, ν = 4.
   Table row 4: P(T > 1.533) = 0.1 and 1.34 < 1.533, so one tail > 0.1 and **p > 0.2** (exact 0.251).
5. No evidence that mean daily production differs from 800 tons.

Plain English: "Last week averaged 795 tons, slightly under 800, but a shortfall that size is well within normal day-to-day variation for five days of data."

Caveats: assumes daily yields are Normal and the five days are like a random sample; n = 5 gives little ability to detect small changes.

## 6. Two sample t test (independent groups)

**What:** do two population means differ?

**Assumptions** [L10 video part 2] (the three to quote):
1. The two samples are **independent** groups.
2. Each sample comes from a **Normal** population.
3. The two population **variances are equal**. (A version allowing unequal variances exists but is outside this module.)

Sample sizes may differ.

```
t = (x̄1 − x̄2) / SE(x̄1 − x̄2)

SE(x̄1 − x̄2) = s × √(1/n1 + 1/n2)

s = √[ ((n1 − 1)s1² + (n2 − 1)s2²) / ((n1 − 1) + (n2 − 1)) ]      pooled standard deviation

ν = n1 + n2 − 2
```
x̄1, x̄2 sample means; s1, s2 sample standard deviations; n1, n2 sample sizes. The pooled variance s² is an average of the two sample variances giving more weight to the larger sample. On the formula sheet.

Order of work: pooled s, then SE, then t, then ν, then p.

### Worked example: pizza delivery [L10 video part 2]
An owner of two outlets asks whether mean delivery time differs between outlet A and outlet B (to see which is more efficient and what can be learnt).
1. H0: µA = µB.  2. H1: µA ≠ µB.  3. Assume H0.
4. From the summary statistics, t = 2.93 with n1 + n2 = 22, so ν = 20. The largest critical value needed is t(20, 0.005) = 2.845 and 2.93 exceeds it, so one tail < 0.005 and **p < 0.01** (exact 0.0083).
5. Strong evidence of a difference in mean delivery times. The sample means indicate that B is faster.

95% CI for the difference: 1.06 to 6.3 minutes using t = 2.086 (see `07-confidence-intervals.md`). The raw means, variances and sample sizes were shown on screen and are not in the materials.

### Sem7 Q2a: by hand [Sem7 Q2a; Sem7 slides 12 to 20]
**Question.** Two-tailed, 5%. Independent samples. Set A: 3, 5, 2, 4, 6, 2, 7. Set B: 9, 25, 4, 16, 36, 4, 49.

#### Solution
1. H0: µA = µB.  2. H1: µA ≠ µB.  3. Assume H0.
4. x̄A = 29/7 = 4.14; x̄B = 143/7 = 20.43.
   Sums of squared deviations: A 22.857, B 1769.714. So s1² = 3.810, s2² = 294.952.
   s = √((6 × 3.810 + 6 × 294.952)/12) = 12.22215.
   SE = 12.22215 × √(1/7 + 1/7) = 6.533014.
   t = (4.14 − 20.43)/6.533 = **−2.49**, ν = 12.
   Row 12: 2.179 (0.025) < 2.49 < 2.681 (0.01). Doubled: **0.02 < p < 0.05** (exact 0.028).
5. Evidence of a difference between the two population means.

Flag (ours; the official solution does not mention it): the sample variances are 3.8 and 295, so the **equal variance assumption looks badly violated**, and set B looks right skewed. In an exam, say so as a caveat.

### Sem7 Q2b: in Excel [Sem7 Q2b; Sem7 slides 21 to 30; solutions workbook]
**Question.** Same instructions, in Excel. Set A: 3, 8, 4, 6, 9, 2, 12. Set B: 6, 14, 8, 4, 16, 7, 19.

#### Solution
H0: µA = µB; H1: µA ≠ µB; assume H0.

| Quantity | A | B |
|---|---|---|
| Mean | 6.286 | 10.571 |
| Variance | 12.905 | 32.619 |
| n | 7 | 7 |

Pooled variance 22.762; ν = 12; t = **−1.681**; one-tail p = 0.0593; **two-tail p = 0.119**; critical values 1.782 (one tail) and 2.179 (two tail).

By hand: SE = √22.762 × √(2/7) = 2.550; t = −4.286/2.550 = −1.68; table row 12: 1.356 (0.10) < 1.68 < 1.782 (0.05), so 0.1 < p < 0.2.

Conclusion: no evidence at 5% of a difference between the means.

### Sem7 Q3: home-based early intervention and children's weight [Sem7 Q3; Sem7 slides 34 to 43]
**Question.** A study table gives results at 24 months, complete cases, n = 249 intervention and 234 control.

| Outcome | Intervention mean (95% CI) | Control mean (95% CI) | Difference, intervention − control (95% CI) | P |
|---|---|---|---|---|
| BMI | 16.49 (16.27 to 16.71) | 16.87 (16.66 to 17.08) | −0.38 (−0.68 to −0.08) | 0.01 |
| Weight (kg) | 12.98 (12.77 to 13.19) | 13.15 (12.96 to 13.35) | −0.17 (−0.46 to 0.11) | 0.24 |
| Length (cm) | 88.73 (88.28 to 89.17) | 88.42 (87.96 to 88.88) | 0.31 (−0.34 to 0.95) | 0.35 |
| Age (months) | 24.16 (24.09 to 24.23) | 24.25 (24.16 to 24.34) | −0.09 (−0.02 to 0.20) | 0.12 |

All P values are from t tests. The SE of the difference in mean weight is roughly 0.148.
a) Carry out a two sample t test comparing mean weight, reporting p as a range.
b) Explain how the CI for weight shows the comparison was not significant at 5%.
c) What is wrong with the CI for the difference in mean age?

#### Solution
a) 1. H0: no difference in mean weight between intervention and control. 2. H1: there is a difference. 3. Assume H0.
4. t = (12.98 − 13.15)/0.148 = **−1.149**, ν = 249 + 234 − 2 = 481. Large ν: |t| = 1.149 < 1.282 (one-tail 0.10), so **p > 0.2** (exact 0.251; the authors report 0.24, a rounding difference).
5. No evidence of a difference in mean weight between the groups.

Where 0.148 comes from [Sem7 slides 37 to 38]: CI = estimate ± t × SE, so −0.46 = −0.17 − 1.96 × SE, giving SE = 0.29/1.96 = 0.148. (The upper limit gives 0.143, because of rounding.)

b) The interval runs from −0.46 to 0.11 and **contains 0**, the null value for a difference, so a true difference of zero is plausible.

c) The point estimate −0.09 lies **outside** the stated interval −0.02 to 0.20, which is impossible. It is a reporting error (our inference: probably −0.20 to 0.02, a sign slip).

Flag: the official text says "infinite degrees of freedom (above 60)". The table has separate 60, 120 and ∞ rows; use 120 or ∞ here.

Extension: BMI is the only outcome whose interval excludes 0 (p = 0.01). A claim that "the intervention reduced children's weight" is unsupported; the BMI difference is 0.38 units.

## 7. Paired t test (dependent samples)

**What:** two measurements that are linked: same people before and after, or matched pairs such as twins [L10 video part 2; L8 slide 14].

**How it works:** take the difference d for each pair, then run a one sample t test on the differences against 0.
```
t = d̄ / (s_d/√n),     ν = n − 1
```
d̄ mean of the differences; s_d their standard deviation; n number of **pairs**. H0: µd = 0. H1: µd ≠ 0. On the formula sheet.

**Why it helps:** each subject is its own control, so variation between subjects drops out, the SE shrinks and the test is more able to detect a difference.

The differences must be approximately Normal; the two original sets of measurements do not need to be [L10 video part 3].

### Lecture example: training programme [L10 video part 3]
11 people timed (seconds) on a task before and after training. d = before − after; d̄ = 2.4, s_d = 1.3091.
1. H0: µd = 0. 2. H1: µd ≠ 0. 3. Assume H0.
4. SE = 1.3091/√11 = 0.395; t = 2.4/0.395 = **6.08**, ν = 10.
5. **p < 0.001**: very strong evidence that the time differs before and after training; the data suggest training reduced it.

Recording slip: the standard error is heard as 0.847; 0.395 is what gives t = 6.08. With no control group, other causes of the improvement (for example practice) are not ruled out (our caveat).

### Sem7 Q2c: same data treated as paired [Sem7 Q2c; Sem7 slides 31 to 33]
**Question.** Use the Q2b data but treat them as related. Compare the two t values and discuss.

#### Solution
| A | 3 | 8 | 4 | 6 | 9 | 2 | 12 |
|---|---|---|---|---|---|---|---|
| B | 6 | 14 | 8 | 4 | 16 | 7 | 19 |
| d = A − B | −3 | −6 | −4 | 2 | −7 | −5 | −7 |

1. H0: µd = 0.  2. H1: µd ≠ 0.  3. Assume H0.
4. d̄ = −30/7 = −4.29. Sum of (d − d̄)² = 59.43; s_d = √(59.43/6) = 3.147. SE = 3.147/√7 = 1.190. t = −4.286/1.190 = **−3.60**, ν = 6.
   Row 6: 3.143 (0.01) < 3.60 < 3.707 (0.005), so **0.01 < p < 0.02** (Excel 0.0113).
5. Strong evidence that the mean difference is not zero. If these were before and after scores, we would conclude the intervention had had an effect.

Discrepancy: the official hand answer is t = −3.61 (from rounded inputs); Excel and exact arithmetic give −3.603.

**Discussion:** the independent test gave t = −1.68, p = 0.119 (not significant); the paired test gives t = −3.60, p = 0.011 (significant). If the data really are paired, the two sample test assumes independence, over-estimates the variability and is less likely to reject H0. The choice must follow the **study design**, decided before looking at p values.

Caution on "had an effect": a before and after comparison with no control group cannot by itself separate the intervention from other changes over time (our caveat).

### Sem7 Q4: paired or independent? [Sem7 Q4]
**Question.** a) Heights of twins, one in the experimental group and one in control. b) Exam marks of boys and girls in one year, to show one sex did better. c) Before and after scores from people who took part in an experiment once.

#### Solution
a) **Paired**: twins are related, so independence fails.
b) **Independent samples**: boys' and girls' marks are unrelated.
c) Official answer: "both can be appropriate depending on what is measured": if before and after can be viewed as independent use two sample; if they are correlated use paired. Paired tests are common when the same variable is measured over time, often with an intervention between.

Flag: the lecturer states that the same group measured before and after exercise is **not independent** and needs the paired test [L10 video part 2]. In the exam, answer "paired, because the same people are measured twice".

## 8. z test to compare two proportions

**What:** do two population proportions differ (large samples)?
```
z = (p1 − p2) / SE(p1 − p2)

SE(p1 − p2) = √[ p̂(1 − p̂) × (1/n1 + 1/n2) ]

p̂ = (n1 p1 + n2 p2) / (n1 + n2)      = total "yes" / total sample
```
p1, p2 sample proportions; n1, n2 sample sizes; p̂ pooled proportion. On the formula sheet (without continuity correction).

**Why pool:** step 3 assumes H0, under which both groups share one proportion, so the best estimate of it uses all the data together. (A confidence interval assumes no such thing, so its SE uses the sample proportion.)

**Compare z with the chi-squared test:** for a 2 × 2 table they are equivalent: z² = X², same p value [Sem8 Q3].

The z test can only be used with large samples; it is less commonly used than t and chi-squared tests [L8 slide 13].

### Lecture example: voting for proposition A [L11 video part 1]
30 of 75 men and 31 of 50 women said yes (independent samples).
1. H0: π1 = π2. 2. H1: π1 ≠ π2. 3. Assume H0.
4. p1 = 0.40, p2 = 0.62; p̂ = (30 + 31)/125 = 0.488; SE = √(0.488 × 0.512 × (1/75 + 1/50)) = 0.0912; z = (0.40 − 0.62)/0.0912 = **−2.41**.
5. Area left of 2.41 = 0.9920, so **p = 2 × 0.0080 = 0.016**: evidence that the proportion voting yes differs between men and women; more women said yes.

The sign of z depends only on the order of subtraction. Condition: large samples and proportions not close to 0 or 1, so p1 − p2 is approximately Normal (CLT). Recording slip: "30 out of 70" means 30 of 75.

### Sem8 Q2: breakfast cereal [Sem8 Q2; Sem8 slides 27 to 35]
**Question.** A random sample of 100 adults taste a new cereal. 40 of 57 women and 21 of 43 men say they like it.
a) Calculate both sample proportions to two decimal places.
b) Carry out a z test (5%, no continuity correction). Pooled estimate p̂ = 61/100 = 0.61 may be used.

#### Solution
a) Women 40/57 = **0.70**. Men 21/43 = **0.49**.

b) 1. H0: no difference in the proportion of women and men who like the cereal. 2. H1: there is a difference. 3. Assume H0.
4. p̂ = (40 + 21)/(57 + 43) = 0.61.
   SE = √(0.61 × 0.39 × (1/57 + 1/43)) = 0.09852.
   z = (40/57 − 21/43)/0.09852 = 0.2134/0.09852 = **2.17**.
   Φ(2.17) = 0.9850, one tail 0.015, **two tail p = 0.03**.
5. p < 0.05: evidence of a difference in the proportion of women and men who like the cereal. In the sample women liked it more (70% against 49%).

Trap: keep the unrounded fractions inside z. Using 0.70 and 0.49 gives z = 2.13.

### Sem8 Q3b: cancer screening uptake [Sem8 Q3; Sem8 slides 36 to 45]
**Question.** A study of breast and bowel screening uptake, England 2000 to 2002:

| Ethnicity | Both | Breast only | Bowel only | Neither | Total |
|---|---|---|---|---|---|
| South Asian | 1057 (29.9%) | 1430 (40.4%) | 143 (4.0%) | 909 (25.7%) | 3539 |
| Non-Asian | 40969 (59.4%) | 14091 (20.4%) | 4735 (6.9%) | 9232 (13.4%) | 69027 |

Compare the proportion of South Asian and non-Asian women who had **at least one** of the two screenings, using a z test in Excel, and check it matches the chi-squared test (part a, see the chi-squared topic).

#### Solution
"At least one" = total − neither: South Asian 2630/3539; non-Asian 59795/69027; overall 62425/72566.

1. H0: no difference in the two proportions. 2. H1: there is a difference. 3. Assume H0.
4. p1 = 0.7431, p2 = 0.8663, p̂ = 0.8603, p1 − p2 = −0.1231.
   SE = √(0.8603 × 0.1397 × (1/3539 + 1/69027)) = 0.0059759.
   z = −0.1231/0.0059759 = **−20.601**. z² = **424.387**, exactly the chi-squared statistic. p < 0.001.
5. **Very strong evidence** of a difference in uptake between the two groups.

Plain English: "About 74 in 100 South Asian women had at least one screening, against 87 in 100 other women, a gap of about 12 percentage points that is far too large to be explained by sampling chance."

Caveats: the huge samples make p tiny, so quote the 12 point gap as the measure of importance; an association does not show that ethnicity itself causes the difference. (The official solution file labels this question "Q4".)

## 9. The Cambridge admissions example: simulation and chi-squared [L8 slides 24 to 45]

Engineering applications, Cambridge, 1996:

| | Accepted | Not accepted | Total |
|---|---|---|---|
| Women | 52 | 112 | 164 |
| Men | 252 | 720 | 972 |
| Total | 304 | 832 | 1136 |

Acceptance rates: women 52/164 = 32%, men 252/972 = 26%, overall 27%. Difference about 6 percentage points (5.8 unrounded). Are women more likely to be accepted?

**Simulation method (shows what a p value is):**
1. H0: men and women are equally likely to be accepted (both 27%).
2. Generate 1,000 samples of 164 women and 972 men with acceptance probability 0.27.
3. Plot the differences (women − men). The histogram is centred on 0.
4. See where the observed 6% falls. It is away from the centre, but is it far enough?
5. **One-tailed p** (area to the right, H1: higher for women) = 0.056. **Two-tailed p** (both tails, H1: different from zero) = 0.11.

Excel tool used: Data, Data Analysis, Random Number Generation (Bernoulli with p = 0.27 and 164 or 972 numbers; or Binomial with p = 0.27 and 164 or 972 trials; 1,000 variables).

**Probability theory method:** simulation is one way to get the distribution of a statistic; theory is often more convenient, especially when variables have more than two levels.
- Expected counts under H0 (slide, using 0.27): women 44.28 and 119.72; men 262.44 and 709.56.
- X² = Σ(O − E)²/E = (52 − 44.28)²/44.28 + (112 − 119.72)²/119.72 + (252 − 262.44)²/262.44 + (720 − 709.56)²/709.56 = **2.41**, 1 degree of freedom, **p = 0.12** (close to the simulated 0.11).
- Conclusion: do **not** reject H0 that the proportions are the same.

Flag: with unrounded expected counts (43.89, 120.11, 260.11, 711.89) X² = 2.39, p = 0.12; the pooled z test gives z = 1.55, z² = 2.39. Same conclusion.

Why chi-squared [L8 slide 17]: each cell count is treated as Poisson; if E is not too small it is approximately Normal with mean E and SD √E; a sum of squared standard Normal values follows a chi-squared distribution.

## 10. Large comparison of means: statistical against practical significance

### Sem7 Q5: boys and girls [Sem7 Q5; Sem7 slides 45 to 49; data in the seminar workbook]
**Question.** Marks for 800 boys and 600 girls in a large mixed school. Are these boys better at the subject than these girls? Does the statistical result mean anything in the real world?

#### Solution
1. H0: µ_boys = µ_girls.
2. H1: µ_boys > µ_girls (one-tailed, as in the official solution).
3. Assume H0.
4. Boys: mean 48.49, variance 104.58, n = 800. Girls: mean 47.355, variance 117.69, n = 600.
   Pooled s = √((799 × 104.58 + 599 × 117.69)/1398) = 10.497.
   SE = 10.497 × √(1/800 + 1/600) = 0.5669.
   t = 1.134/0.5669 = **1.9998**, ν = 1398. **One-tailed p = 0.023**.
5. p < 0.05: some evidence that the mean mark is higher for boys.

**Practical significance:** the difference is about 1.1 marks (against a standard deviation of about 10.5). It is questionable whether this is a cause for concern. Significant does not mean meaningful.

Flags and extensions:
- The official solution is one-tailed, while the lecturer advises two-sided tests. Two-tailed p = 0.046, still below 5%, though only just.
- Our 95% CI for the difference: about 0.02 to 2.25 marks.
- "Boys are better at the subject" over-claims: it is one school, one assessment, an average, with heavily overlapping individual marks.

## 11. Exam-style question: two sample t test from a summary table [L8 slides 19 to 25, 2018/19 paper Q1d and f]

**Setting.** 325 technical employees. Group A (lower-level roles, n = 166): mean 71.48, median 73, min 26, max 98. Group B (higher-level roles, n = 159): mean 77.15, median 82, min 19, max 100. t = 2.984. 95% CI for the difference (1.9, 9.4).

**d) (7 marks)** State the test undertaken, obtain the p value and interpret it. Show all steps.

### Solution
- (1) A **two sample t test**. No mark for only writing "t test".
- (1) ν = 165 + 158 = 323.
- (1) From tables, 0.001 < p/2 < 0.005 (2.984 lies between 2.576 and 3.090 in the ∞ row, or 2.617 and 3.160 in the 120 row).
- (1) So 0.002 < p < 0.01 (exact 0.0031).
- (3) We have **strong evidence** (1) of **a difference** (1) **between the mean performance scores** of the two groups (1).

Marks require the doubling to be shown.

**f) (6 marks)** The analyst later feels the test may not be suitable. Using evidence from the table, discuss why.

### Solution
- (2) The t test assumes the data in both groups come from **Normal** populations.
- (1) In both groups the median exceeds the mean (substantially for B).
- (2) So both distributions may be **negatively skewed** (1 mark only if direction is omitted).
- (1) So the Normality assumption does not appear to be satisfied.

Note on a tension in the materials: with 166 and 159 observations the CLT makes the t test fairly robust, and a lecture slide says Normality "doesn't matter anymore" for large samples [L8 slide 15]. The marking scheme still wants the answer above; you may add the CLT point as a balancing sentence.

The related part (e), recovering the SE from the interval, is in `07-confidence-intervals.md`.

## 11b. One sample z tests

The flowchart lists them [L8 slides 9 to 13]. The one mean case is taught on video (cereal example, section 2b). The formula booklet has no formula, so put it in your notes. The proportion case is standard theory; the practice numbers below are made up.

| Test | Statistic | Use when |
|---|---|---|
| One mean | z = (x̄ − µ0) / (σ/√n) (use s for a large sample) | σ known, or n large |
| One proportion | z = (p̂ − π0) / √(π0(1 − π0)/n) | nπ0 > 5 and n(1 − π0) > 5 |

For a proportion the standard error uses π0, because the test assumes H0 is true. A confidence interval uses p̂.

**Mean.** H0: µ = 50, H1: µ ≠ 50; x̄ = 52, σ = 8, n = 64. SE = 1, z = 2.00, P = 2 × (1 − 0.9772) = 0.046. Reject at 5%: there is evidence the population mean differs from 50; the sample suggests it is higher.

**Proportion.** H0: π = 0.5, H1: π ≠ 0.5; 60 successes in 100. SE = √(0.25/100) = 0.05, z = (0.60 − 0.50)/0.05 = 2.00, P = 0.046. Same decision.

## 12. Excel skills

### Switch on the Analysis ToolPak [Sem7 slides 21 to 23]
File, Options, Add-ins, Manage "Excel Add-ins", Go, tick **Analysis ToolPak**, OK. A **Data Analysis** button appears on the Data tab.

### Built-in tool
Data, Data Analysis, **t-Test: Two-Sample Assuming Equal Variances**: give Variable 1 Range, Variable 2 Range, Hypothesized Mean Difference (0), Alpha (0.05), Output Range. The same list offers a paired two-sample t test and an unequal-variance version (the latter is outside the module).

### By formula (as in the seminar solutions workbooks)
```
Mean                 =AVERAGE(A3:A9)
Variance             =VAR(A3:A9)
Pooled variance      =((n1-1)*var1+(n2-1)*var2)/(n1+n2-2)
df                   =n1-1+n2-1
t                    =(mean1-mean2)/(SQRT(pooled)*SQRT(1/n1+1/n2))
one-tail p           =1-T.DIST(ABS(t),df,TRUE)     or  =T.DIST.RT(ABS(t),df)
two-tail p           = 2 * one-tail                or  =T.DIST.2T(ABS(t),df)
critical, one tail   =T.INV(0.95,df)
critical, two tail   =T.INV(0.975,df)

Paired: difference   =A18-B18 (copy down)
t                    =mean_d/(SQRT(var_d)/SQRT(n))
df                   =n-1

z for proportions    p1 =yes1/n1, p2 =yes2/n2, p_best =total_yes/total_n
SE                   =SQRT(p_best*(1-p_best)*((1/n1)+(1/n2)))
z                    =(p1-p2)/SE
two-tail p           =2*(1-NORM.DIST(ABS(z),0,1,TRUE))

Chi-squared p        =CHISQ.DIST.RT(X2,df)   or  =CHISQ.TEST(actual_range,expected_range)
```
Reading Excel output: "t Stat" is the test statistic; "P(T<=t) two-tail" is the p value to quote for a two-sided test; "t Critical two-tail" is the table value. A p shown as 2.7E-94 means p < 0.001.

(In the Sem7 solutions workbook the paired block still carries the heading "Two-Sample Assuming Equal Variances"; the calculations in it are paired.)

## 13. Interpreting and critiquing: paragraph templates

**Significant:** "We tested whether [population quantities] differ. In the sample, [group 1] averaged [x] and [group 2] [y], a difference of [d units]. If there were no real difference, a gap at least this large would be very unlikely (p [range]), so we have [strength] evidence of a difference. [Is d large enough to matter?] This assumes [assumptions]."

**Not significant:** "The sample shows a difference of [d], but differences of this size arise easily by chance when there is no real difference (p [range]). We therefore have no evidence of a difference. This does not show the two are the same; a larger study might detect a small effect."

**Checklist against over-claims:**
1. "Proves"? Tests give evidence, never proof.
2. "No difference" from p > 0.05? Say "no evidence of a difference".
3. Significant presented as important? Ask for the size and CI.
4. Cause claimed from a comparison of existing groups? Only association shown.
5. Sample representative of the population named?
6. Right test (paired or independent; means or proportions)?
7. Assumptions plausible (Normality from mean against median, equal variances from the SDs, sample size)?
8. One-tailed test chosen after seeing the data?

## 14. Common traps
- Sample symbols in hypotheses.
- Forgetting to double for two tails.
- Using n in place of n − 1 for ν; in paired tests n is the number of pairs.
- Adding standard deviations in place of pooling variances; forgetting to square s1 and s2.
- Treating a larger |t| as a larger p.
- Writing "accept H1 is proven" or "the probability H0 is true is 3%".
- Writing only "t test" when the type is required.
- Omitting step 3 or the conclusion in context.
