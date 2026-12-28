# 07. Confidence intervals

Sources: Lecture 7 slides [L7], Lecture 8 videos (two transcripts) [L8 video 1, L8 video 2], Lecture 10 video part 1 and 2 [L10 video], Seminar 6 [Sem6], Formulae and Statistical Tables. Slide numbers are PDF page numbers. "Lecturer:" marks points made on the videos.

Prerequisite: `06-sampling-distributions.md` (standard error, CLT).

## 1. What a confidence interval is

A **confidence interval (CI)** is a range of values within which we can be reasonably sure the value of the population quantity of interest lies [L7 slide 5]. It tells us how sure we should be about an estimate, especially when comparing groups [L7 slide 25].

- **Point estimate**: the single best guess (sample mean x̄, sample proportion p̂).
- **Interval estimate**: point estimate ± margin.

Lecturer: the standard error on its own is hard to interpret, because what counts as a "good" SE is unclear. A CI turns it into a range you can read [L8 video 1].

### General shape
```
estimate  ±  multiplier × SE(estimate)
```
| Part | Meaning |
|---|---|
| estimate | x̄, p̂, or a difference such as x̄1 − x̄2 |
| multiplier | z(α/2) or t(ν, α/2), set by the confidence level |
| SE | standard error of that estimate |
| α | significance level; confidence level = (1 − α) × 100% |
| α/2 | area left in **each** tail |
| ν | degrees of freedom (t only) |

### Why it works [L7 slides 17 to 22; L8 video 1]
By the CLT the sample mean is approximately Normal around µ with spread SE. So 95% of sample means fall within 1.96 SE of µ. Turn that round: in 95% of samples, µ is within 1.96 SE of the sample mean we got. So x̄ ± 1.96 SE captures µ in 95% of samples.

We call a 95% interval "approximate" because it assumes the sampling distribution is approximately Normal [L8 video 1].

## 2. The three formulas [L7 slide 7; Sem6 slide 3]

These are **not** on the exam formula sheet: learn them.

| Situation | (1 − α)100% CI | Conditions |
|---|---|---|
| Mean, large sample | x̄ ± z(α/2) × s/√n | n ≥ 30 |
| Proportion | p̂ ± z(α/2) × √(p̂(1 − p̂)/n) | n ≥ 30, proportion not close to 0 or 1; rule of thumb np > 5 and n(1 − p) > 5 |
| Mean, small sample | x̄ ± t(ν, α/2) × s/√n, with ν = n − 1 | n < 30, data from an (approximately) Normal population, σ unknown |

With a Normal population and **known** σ, use z and σ/√n even for small n [Sem6 Q2].

Difference between two means (independent samples) [L10 video part 2; L7 slide 30]:
```
(x̄1 − x̄2)  ±  t(ν, α/2) × SE(x̄1 − x̄2),     ν = n1 + n2 − 2
```
SE(x̄1 − x̄2) is the pooled formula in `08-hypothesis-tests.md`.

### Multipliers to memorise [L8 video 1 and 2]
| Confidence | α | α/2 | Left area to look up | z |
|---|---|---|---|---|
| 90% | 10% | 5% | 0.95 | 1.64 or 1.645 |
| 95% | 5% | 2.5% | 0.975 | **1.96** |
| 98% | 2% | 1% | 0.99 | 2.33 |
| 99% | 1% | 0.5% | 0.995 | 2.58 |

Beyond the basics [L8 part 2 slides]: the intervals here are **asymptotic** (estimate ± z × SE, rely on large samples). **Exact** intervals (Binomial, Poisson) suit small samples; **bootstrapping** is for complicated statistics and is not expected of beginners.

The Standard Normal table gives the area to the **left**, so for 95% you look up 0.975 inside the table and read z = 1.96. For 0.95 the table has no exact entry (it lies between 1.64 and 1.65); seminar work uses 1.64. (The transcript records "1.6" at one point; use 1.64 or 1.645.)

The t table gives **upper tail** areas: read the column α/2 and the row ν. Small samples have bigger multipliers because t has fatter tails, for example 2.262 at ν = 9 [L10 video part 1]. Large ν approaches 1.96.

Lecturer: the t method is what should have been used for the samples of four in Lecture 8; using z there was inaccurate [L10 video part 1].

## 3. Worked examples

### 3.1 Mean, large sample: women's heights [L8 video 1]
x̄ = 164.98 cm, s = 10.19 cm, n = 100.
1. SE = 10.19/√100 = 1.019.
2. Margin = 1.96 × 1.019 = 1.997.
3. Lower = 164.98 − 1.997 = 162.98. Upper = 164.98 + 1.997 = 166.98.
4. 95% CI: (162.98, 166.98), about 163 to 167 cm.

Sentence for a non-statistician: "Our best estimate of the average height of women aged 25 to 34 in England is about 165 cm; the true average could plausibly be as low as 163 cm or as high as 167 cm."

(The transcript's spoken figures "133", "103 to 107" are transcription errors.)

### 3.2 Very small samples [L8 video 2]
First sample of four women: mean 160.1, s = 2.3. SE = 2.3/√4 = 1.15. CI using z: 160.1 ± 1.96 × 1.15 = (157.8, 162.4). It is narrow yet **misses** the assumed true mean of 164.

Across four samples of size four, means ranged from 157.2 to 165.7 cm and standard deviations from 2.3 to 12.7 cm; three intervals contained 164 and one did not. (The individual data and the other sample figures were on screen and are not in the materials.)

Our addition for comparison: with t(3, 0.025) = 3.182, the same sample gives 160.1 ± 3.182 × 1.15 = (156.4, 163.8), wider and more honest, though it still just misses 164.

### 3.3 Repeated samples (100 intervals at each size) [L8 video 2]
| Sample size | Point estimates | Interval widths | Misses |
|---|---|---|---|
| 4 | very spread out | very variable (poor estimate of s, so poor SE) | a few |
| 20 | closer to 164 | similar to each other | a few |
| 100 | much closer | narrow and consistent | still a few, about 5 in 100 |

Lesson: a bigger sample gives **narrower** intervals. It does not raise the hit rate, which is fixed by the confidence level: about 5% of 95% intervals miss at any size.

The same demonstration on slides [L7 slides 23 to 24]: of 50 intervals only one missed the true mean (98% hit rate by chance); with 10,000 samples the proportion would be 95%.

## 4. What changes the width

| Change | Width | Why |
|---|---|---|
| Larger n | narrower | SE = s/√n falls; s is also estimated more reliably |
| More variable data (larger s) | wider | SE rises |
| Higher confidence (90% to 95% to 99%) | wider | multiplier rises: to be more certain you must include more values |
| Small n using t | wider | fatter tails |
| Proportion near 0.5 | widest for a given n | p(1 − p) is largest at 0.5 (follows from the formula) |

Sample size is especially important to remember when a large sample is impossible, for example studying minorities or rare diseases [L7 slide 25].

## 5. Interpretation: the part that earns or loses marks [L8 video 2]

**Informal (accepted in this module):** "The true value could be as low as A or as high as B." or "A range within which we can be reasonably certain the real value lies."

**Formal:** "If the study were repeated many times with samples of the same size, 95% of the 95% confidence intervals would include the true value."

**Also acceptable:** "A 95% confidence interval has a 95% chance of including the true value."

**Wrong:** "The true value has a 95% chance of lying in this interval." Lecturer: the true value is fixed, whether or not we know it. The interval is what varies from sample to sample.

**Picture to hold:** if a sample mean falls within 1.96 SE of µ (95% of the time) its interval covers µ. If it falls in either 2.5% tail, its interval misses µ. A sample mean exactly 1.96 SE away gives an interval whose end sits exactly on µ.

**Other traps** (consequences of the definitions above):
- A 95% CI for a mean is about the **average**. It does not say that 95% of individuals lie in the range.
- A narrow interval can still be wrong (example 3.2).
- A CI only reflects random sampling variation. It cannot repair an unrepresentative sample [L7 video 2].

## 6. Confidence intervals for proportions [L8 video 2]

```
p̂ ± z(α/2) × √( p̂(1 − p̂) / n )
```
The true SE uses the unknown p, so we estimate it with p̂. Use it when np > 5 and n(1 − p) > 5.

CIs can also be built for differences of statistics (risk differences, differences in means), for ratios (hazard ratios, risk ratios), medians, incidence rates and so on [L8 video 2].

### Polling example [L7 slides 9 to 15]
About 1,500 people were polled weekly (YouGov voting intentions, 2020), sampled randomly with possible biases accounted for. It is still a sample from a country of over 66 million. By late 2020 the point estimates put Labour ahead of the Conservatives. With 95% bands drawn using p̂ ± z × √(p̂(1 − p̂)/n), **the intervals overlap**, so it is possible that in reality more people would vote Conservative.

Our illustration with values read from the graph (Labour about 40%, Conservative about 38%, n = 1500):
- Labour: 0.40 ± 1.96 × √(0.40 × 0.60/1500) = (0.375, 0.425)
- Conservative: 0.38 ± 1.96 × √(0.38 × 0.62/1500) = (0.355, 0.405)

Over-claim to criticise: "Labour would win an election." Better: "Labour is slightly ahead in this sample, but the gap is within the sampling uncertainty."

## 7. Comparing intervals and linking to tests

- **Two separate intervals do not overlap:** some statistical evidence that the population values differ [Sem6 Q4].
- **Two separate intervals overlap:** it is possible the true values are equal or even ordered the other way [L7 slide 15]. Phrase this as "cannot rule out"; it does not prove they are equal. For a firm answer, look at a CI or test for the **difference**.
- **CI for a difference contains 0:** not significant at the matching level (95% CI matches the 5% two-sided test). Zero is the "null value" because we are subtracting [Sem7 Q3b].
- **CI for a difference excludes 0:** significant at that level [L10 video part 2].
- **One-sample version:** if the 95% CI for a mean excludes the hypothesised µ0, a two-sided 5% test rejects (same logic).
- A valid CI is built around its point estimate and must contain it [Sem7 Q3c].

Pizza example [L10 video part 2]: two outlets, ν = 20, t(20, 0.025) = 2.086 (bigger than 1.96). 95% CI for the difference in mean delivery time: 1.06 to 6.3 minutes. "We are 95% confident the difference in average delivery time is between about 1 and 6 minutes." Zero is outside, which agrees with the t test (t = 2.93, p < 0.01).

## 8. Exam-style question: recover the SE from an interval [L7 slides 27 to 31, 2018/19 paper Q1e]

**Question (8 marks).** A company sampled 325 technical employees. Group A (lower-level roles, n = 166): mean performance 71.48, median 73, min 26, max 98. Group B (higher-level roles, n = 159): mean 77.15, median 82, min 19, max 100. Test statistic t = 2.984. 95% CI for the difference between means: (1.9, 9.4). Derive the standard error used to obtain the interval. Show all steps and state formulas.

### Solution
Official marking:
1. (2 marks) Difference = 77.15 − 71.48 = 5.67.
2. (2 marks) 95% CI = estimate of difference ± t(ν, α/2) × SE(estimate of difference). You must name the **t** value even though it ends up close to 1.96.
3. (1 mark) ν = 165 + 158 = 323.
4. (1 mark) Multiplier from tables is between 1.96 and 1.98 (any value in the range accepted).
5. (1 mark) Upper bound: 9.4 = 5.67 + 1.96 × SE.
6. (1 mark) SE = (9.4 − 5.67)/1.96 = **1.903**.

Using the lower bound gives SE = 1.923; anything around 1.9 is accepted.

Check: the two bounds give slightly different answers because the interval is rounded to 1 decimal place (its midpoint is 5.65, against a difference of 5.67). Cross-check: SE = 5.67/2.984 = 1.900.

A shorter version of the same trick: SE = (upper − lower)/(2 × multiplier) = 7.5/3.92 = 1.91.

## 9. Seminar questions

### Sem6 Q2: MBA grade point averages [Sem6 Q2; Sem6 slides 14 to 24]
**Question.** Applicants' undergraduate grade point averages are Normal with standard deviation 0.45 (seven-point scale). A random sample of 25 applications has mean 2.90.
a) Find a 95% confidence interval for the population mean.
b) A statistician computes an interval from 2.81 to 2.99. What confidence level does it have?

#### Solution
(The printed solution labels these parts b and c.)

a) Normal population with known σ, so X̄ is Normal. SE = 0.45/√25 = 0.09. 2.90 ± 1.96 × 0.09 = **(2.7236, 3.0764)**, about 2.72 to 3.08.
Sentence: "The average grade across all applicants could be as low as 2.72 or as high as 3.08."

b) The interval is symmetric, so use one end: 2.90 + z × 0.09 = 2.99, giving z = 1. Table: P(Z ≤ 1) = 0.8413, so each tail is 0.1587 and α = 0.3174. Confidence level = 1 − α = **68.26%** (68.27% unrounded). It would be a strange level to choose.

Method to remember (reverse problem): find z from the margin, find the left area, double the upper tail, subtract from 1.

### Sem6 Q3: paying the gas bill [Sem6 Q3; Sem6 slides 28 to 31]
**Question.** Of a random sample of 500 consumers in a UK region, 200 paid online by monthly direct debit, 160 paid online after receiving a bill, and the rest used offline methods (cheque, official pay point, telephone and so on).
a) Estimate the proportion of the UK population paying by an offline method, with a 90% CI.
b) Estimate the proportion paying by monthly direct debit, with a 95% CI.

#### Solution
a) Offline = 500 − (200 + 160) = 140, so p̂ = 140/500 = 0.28. np̂ = 140 and n(1 − p̂) = 360, both above 5.
SE = √(0.28 × 0.72/500) = 0.02008. 0.28 ± 1.64 × 0.02008 = **(0.2471, 0.3129)**, 24.7% to 31.3%. With z = 1.645: (0.2470, 0.3130).

b) p̂ = 200/500 = 0.40. SE = √(0.4 × 0.6/500) = 0.02191. 0.40 ± 1.96 × 0.02191 = **(0.3571, 0.4429)**, 35.7% to 44.3%.

Flags:
- The official write-up of (a) ends by describing these people as paying "in person at an official pay-point". That is wrong: the 28% covers **all** offline methods.
- The sample came from one region while the question asks about the UK. Say that generalising to the UK assumes the region is representative.

### Sem6 Q4: ambulance triage study [Sem6 Q4; Sem6 slides 32 to 36]
**Question.** A study (Fullerton and others, Modified Early Warning Score) reports patient characteristics by outcome, n = 3057.

| Characteristic | Adverse event (n = 76) | No adverse event (n = 2981) |
|---|---|---|
| Age (years), mean (SD) | 66.3 (19.3) | 54.7 (23.8) |
| Sex: male, n (%) | 47 (61.8) | 1465 (49.2) |
| Respiratory rate, mean (SD) | 22.4 (11.0) | 19.2 (4.9) |
| Heart rate (bpm), mean (SD) | 101.5 (43.5) | 88.7 (20.8) |
| Temperature (°C), mean (SD) | 36.5 (1.0) | 36.7 (0.8) |
| Systolic blood pressure (mmHg), mean (SD) | 117.8 (36.6) | 134.5 (24.7) |
| Oxygen saturation, median (IQR) | 96 (6) | 98 (3) |
| AVPU: Alert, N (%) | 50 (65.8) | 2855 (95.8) |
| AVPU: Voice | 9 (11.8) | 103 (3.5) |
| AVPU: Pain | 8 (10.5) | 14 (0.5) |
| AVPU: Unresponsive | 9 (11.8) | 9 (0.3) |

a) Calculate a 95% CI for mean age in each group. Do they overlap?
b) Identify the variable type of each variable.
c) Write a few sentences comparing the groups for a lay reader.

#### Solution
a) Adverse event: n = 76 is fairly large. 66.3 ± 1.96 × 19.3/√76 = 66.3 ± 4.34 = **(62.0, 70.6)**.
No adverse event: 54.7 ± 1.96 × 23.8/√2981 = 54.7 ± 0.85 = **(53.8, 55.6)** (upper value 55.55, rounded as in the solution).
The second is much narrower because n is much larger. **They do not overlap**, which is statistical evidence that mean age is higher in the population who suffer an adverse event.

b) Age, respiratory rate, heart rate, temperature, systolic blood pressure, oxygen saturation: numerical, continuous. Sex: categorical, binary. AVPU (level of consciousness, four categories from most to least alert): categorical, ordinal.
Reading clues: mean (SD) or median (IQR) signals numerical data; frequency (%) signals categorical data. Median and IQR only for oxygen saturation suggests it is skewed, while the others are roughly symmetric.

c) Model answer (official): men appear more likely to suffer an adverse event (47/76 = 61.8% of that group were male). Patients with an adverse event were older on average (66.3 against 54.7 years). Unsurprisingly, average breathing rate and heart rate were higher in that group. There does not appear to be a difference in median oxygen saturation (96 against 98) or mean temperature (36.5 against 36.7 °C). Only 65.8% of the adverse event group were "Alert", against 95.8% of the others.

Critical points you could add (our calculations from the table):
- "Men more likely": compare rates within each sex. Men 47/1512 = 3.1%, women 29/1545 = 1.9%.
- "No difference" in saturation and temperature is a descriptive judgement; no test or interval is reported for them.
- These are associations. They do not show that age or sex causes adverse events.

## 10. Excel for intervals
The materials show no dedicated CI function. Build the interval from cells using functions that appear in the seminar files:
```
mean:           =AVERAGE(range)
variance:       =VAR(range)
SE of mean:     =SQRT(VAR(range)/n)
95% z multiplier: 1.96
95% t multiplier: =T.INV(0.975, n-1)
lower / upper:  =mean - multiplier*SE   /   =mean + multiplier*SE
```

## 11. Writing template
"We estimate that [quantity in context] is [point estimate]. Allowing for sampling variation, the 95% confidence interval runs from [low] to [high] [units], so the true [average/proportion] for [population] could plausibly be anywhere in that range. [Comparison with the benchmark or other group]. This assumes the sample is representative of [population]."
