# 2018/19 exam paper: Q1 and Q2 with the official marking

Source: lecture slides [L6, L7, L8, L9, L10], worked in class. The marks per step come from the slides, so this is the best evidence in the folder of how marks are awarded. Q1 part (c) is not in the materials. Model paragraphs labelled "written for this file" are not official.

Tutor rule: show the question, wait for the attempt, then reveal the solution.

## What the marking rewards
- Name the test in full ("two sample t test"); "t test" alone scores nothing.
- Show the doubling for a two-sided P value.
- Name the t multiplier in an interval, even when it is close to 1.96.
- Conclusion marks are split: strength of evidence, difference, variable and groups.
- "Predicted" or "average" on the left of a regression equation.
- Report questions carry style marks: plain language, coherent paragraphs, no bullet points.

---

# Question 1: IQ testing for technical staff

## Q1 a, b: IQ scores [L6 slides 26 to 35]

**Context.** A large technology company receives a huge number of applications and wants to sift candidates quickly for assessment centres, focusing on technical staff with at least a degree. An HR representative suggests an IQ test because she recalls that higher IQ is associated with better job performance in technical roles. Management want an in-house check first: a random sample of 325 technical employees took an IQ test.

**Figure 1.1 (histogram, bars 2.5 points wide, counts):**

| from | 80 | 85 | 90 | 92.5 | 95 | 97.5 | 100 | 102.5 | 105 | 107.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| count | 1 | 1 | 3 | 8 | 12 | 20 | 24 | 27 | 26 | 38 |

| from | 110 | 112.5 | 115 | 117.5 | 120 | 122.5 | 125 | 127.5 | 130 | 132.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| count | 34 | 46 | 30 | 13 | 15 | 9 | 8 | 3 | 3 | 4 |

The counts total 325 (160 below 110, 165 above).

#### a) (9 marks)
The IQ scores are clearly approximately Normal. Using Figure 1.1 and relevant properties of the Normal distribution, estimate the mean and standard deviation. Justify, state assumptions and show calculations. You must use distributional assumptions; do not compute them from scratch.

##### Solution
1. (1 mark) Approximately Normal, so the mean sits at the centre of the distribution. (1 mark) Mean ≈ **110**.
2. (2 marks) Then about 95% of values lie within 1.96 SDs of the mean (2 is acceptable).
3. (1 mark) 95% of 325 = 308.75 ≈ 309. (1 mark) Half is 154.5 ≈ 155 values on each side.
4. (1 mark) Count left from 110: 38, 64, 91, 115, 135, 147, 155. That reaches the 4th bar from the left (frequency 8), IQ ≈ 93.
5. (1 mark) 110 − 93 = 17 represents 1.96 SDs. (1 mark) SD ≈ 17/1.96 = **8.7**.

Right side check: 34, 80, 110, 123, 138, 147, 155 reaches the 4th bar from the right, IQ ≈ 127, so (127 − 110)/1.96 = 8.7. Markers accept sensible variation; the logic and the distributional assumption are what count.

#### b) (10 marks)
The analyst splits the 325 into Group A (lower-level technical roles: technicians, basic programmers) and Group B (higher-level: expert programmers, specialist engineers). Discuss the IQ scores using the box plots, pulling out statistics and comparing.

**Figure 1.2, values read from the plot:**

| | n | lowest point | lower whisker | Q1 | median | Q3 | upper whisker | highest point |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 166 | 81 (outlier) | 87 | 102 | 108 | 114 | 129 | 129 |
| B | 159 | 91 | 91 | 106.5 | 112 | 117 | 131 | 135 (outliers 134, 135) |

##### Solution
2 marks each for five relevant statements, for example:
- The median is higher in Group B (about 112) than in Group A (about 108).
- At least one very low score in A (about 81; the plot cannot show whether more than one person has it).
- At least two particularly high scores in B.
- Maximum about 135 in B against 129 in A.
- Minimum about 91 in B against 81 in A.
- The IQRs are fairly similar, perhaps slightly larger in A (about 12 against 10.5).
- Overall there seems to be a difference between the groups. Any other sensible comment.

Over-claim to avoid: the plots do not show that higher IQ causes better performance or a higher-level role, the boxes overlap heavily, and no test of the difference has been run.

---

## Q1 d: two sample t test [L8 slides 19 to 25, 2018/19 paper Q1d and f]

**Setting.** 325 technical employees. Group A (lower-level roles, n = 166): mean 71.48, median 73, min 26, max 98. Group B (higher-level roles, n = 159): mean 77.15, median 82, min 19, max 100. t = 2.984. 95% CI for the difference (1.9, 9.4).

**d) (7 marks)** State the test undertaken, obtain the p value and interpret it. Show all steps.

#### Solution
- (1) A **two sample t test**. No mark for only writing "t test".
- (1) ν = 165 + 158 = 323.
- (1) From tables, 0.001 < p/2 < 0.005 (2.984 lies between 2.576 and 3.090 in the ∞ row, or 2.617 and 3.160 in the 120 row).
- (1) So 0.002 < p < 0.01 (exact 0.0031).
- (3) We have **strong evidence** (1) of **a difference** (1) **between the mean performance scores** of the two groups (1).

Marks require the doubling to be shown.

## Q1 e: recover the SE from an interval [L7 slides 27 to 31, 2018/19 paper Q1e]

**Question (8 marks).** A company sampled 325 technical employees. Group A (lower-level roles, n = 166): mean performance 71.48, median 73, min 26, max 98. Group B (higher-level roles, n = 159): mean 77.15, median 82, min 19, max 100. Test statistic t = 2.984. 95% CI for the difference between means: (1.9, 9.4). Derive the standard error used to obtain the interval. Show all steps and state formulas.

#### Solution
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

## Q1 f: assumptions

**f) (6 marks)** The analyst later feels the test may not be suitable. Using evidence from the table, discuss why.

#### Solution
- (2) The t test assumes the data in both groups come from **Normal** populations.
- (1) In both groups the median exceeds the mean (substantially for B).
- (2) So both distributions may be **negatively skewed** (1 mark only if direction is omitted).
- (1) So the Normality assumption does not appear to be satisfied.

Note on a tension in the materials: with 166 and 159 observations the CLT makes the t test fairly robust, and a lecture slide says Normality "doesn't matter anymore" for large samples [L8 slide 15]. The marking scheme still wants the answer above; you may add the CLT point as a balancing sentence.

---

# Question 2: well-being at work

## Q2 a to f [L9 slides 30-35; L10 slides 25-38]

**Scenario.** Ryan Sinclair, a part-time MBA student and Database Manager at a multi-site organisation employing over 6000, researches factors affecting well-being at work. He asked all 124 members of his department to complete a questionnaire; 78 did. Score 0 (complete dissatisfaction) to 40 (complete well-being). He also recorded length of employment (years) and gender.

### a) Population and design (6 marks)
His stated aim: "The aim of this research is to investigate factors that affect a person's sense of well-being in the workplace." Deduce the population of interest, critically appraise the design and comment on generalisability.

#### Solution
- (1) Population: people who work / are employed.
- (5) Any five separate points: the aim is very vague; no restrictions stated (age, length of employment, gender, sector, full or part time); vagueness makes it hard to say who results generalise to; sample quite small; only willing participants, so risk of bias; not randomly sampled; representativeness unknown (aim ill-defined and sampling non-random); one department only; one site of a multi-site organisation; one industry sector; other sensible points.

### b) Reading the scatter plot (3 marks)
Figure 2.1 plots well-being score against length of employment (female n = 44, dots; male n = 34, stars) with separate fitted lines, both sloping down, the female line lower. Estimate the minimum and maximum scores for each gender.

#### Solution
Maximum 40 for both (must be exact). Minimum for men 5 (accept 4-6). Minimum for women 1 (accept 1-2). One mark each.

### c) Male equation (2 marks)
Figure 2.2, male regression output, n = 34:

| | Coefficients | Standard Error | t Stat | P-value |
|---|---|---|---|---|
| Intercept | 31.62562617 | 2.847203739 | 11.10760911 | 1.63274E-12 |
| Length of employment | -1.0174546 | (blank) | -3.59134545 | (blank) |

Ryan would like multiple regression for gender and length together but is unsure how, so he fits one simple regression per gender.

#### Solution
**Predicted well-being score = 31.63 - 1.02 x length of employment.** The left side must say predicted/average. (Each extra year goes with an average score about 1 point lower for men.)

### d) Female equation by eye (4 marks)
Using c) and the figure, deduce the approximate female line, justifying the slope.

#### Solution
**Predicted score = 28.43 - 1.21 x length of employment.** (2 marks; accept intercept 27-29 and slope -1.04 to -1.4.) (2 marks) Justification: the female line appears very slightly steeper than the male line, so the slope is negative and slightly larger in size.

### e) 95% CI for the male slope (8 marks)
Show all steps and formulas.

#### Solution
- Formula: b̂ ± t(n-2, 0.025) SE(b̂)
- df = 34 - 2 = 32; t = 2.037 (accept 2.030 to 2.042, the table values for 35 and 30 df)
- SE(b̂) = b̂/t = -1.0174546/-3.591345 = 0.28331
- -1.0174546 ± 2.037 x 0.28331
- **(-1.595, -0.440)**

The interval excludes 0: evidence of a negative association (computed p = 0.001, the blank cell). "For men, each extra year of service goes with an average well-being score between about 0.4 and 1.6 points lower." This does not show that length of service causes lower well-being.

### f) Report on bullying (12 marks)
Each of the 78 was then asked whether they had experienced bullying at the company.

| Table 2.1 (n = 78) | Yes | No | Total |
|---|---|---|---|
| Male, n (%) | 10 (29.4%) | 24 (70.6%) | 34 |
| Female, n (%) | 18 (40.9%) | 26 (59.1%) | 44 |
| Male, years employed, mean (SD) | 9.9 (2.8) | 8.6 (5.3) | 9.0 (4.7) |
| Female, years employed, mean (SD) | 11.8 (4.7) | 9.0 (4.7) | 10.2 (4.8) |

Write a short report for an educated non-statistical audience on experiences of bullying by gender and length of employment. Link back to Ryan's assertion that well-being appears lower for women. Does the table provide any evidence to explain this?

#### Solution (mark scheme)
- 2 marks each for any two sensible observations: 40.9% of women against 29.4% of men report bullying, which on the face of it suggests women are more likely to experience it (or the equivalent about "not bullied"); bullied men averaged 9.9 years' service; bullied women 11.8 years; among those not bullied, average service of men and women is more similar.
- 2 marks: bullied women have longer average service, so it is hard to disentangle gender from length of employment (gender may not be the issue).
- 2 marks: link to well-being: gender may matter since more women report bullying, but length of employment may have a bigger effect; more exploration needed (multiple regression would help).
- 4 marks for style: not too statistical, well written and explained, table interpreted correctly, coherent paragraphs, no bullet points.

Model paragraph (written for this file): "In this department, about four in ten women (18 of 44) said they had been bullied, compared with about three in ten men (10 of 34). Those who reported bullying had also tended to work there longer, especially women (about 12 years on average, against 9 years for women who had not). This matters when looking at Ryan's observation that women seem to have lower well-being: bullying may be part of the story, but longer service also goes with lower well-being scores, and the table cannot separate the two. The difference in bullying rates comes from a small group of volunteers in one department and could be due to chance, so it should be treated as a lead to investigate and no more."

Check behind the last sentence (computed, beyond the mark scheme): chi-square on the 2x2 gender table gives X² = 1.10, df = 1, p = 0.29. The 11.5 point gap is not statistically significant. Note also that longer service gives more time in which to have experienced bullying, since the question covers the whole time employed.
