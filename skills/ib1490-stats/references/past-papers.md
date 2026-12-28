# Past paper (January 2022) and mock paper, with worked solutions

No official solutions for these two papers were in the course folder (the 2018/19 paper, with official marking, is in `past-paper-2018-19.md`). These solutions were written for this skill and every number was recomputed in Python. Treat the wording of interpretations as a model to learn from, and check anything marked CHECK with the module forum.

Tutor rule: show a question first, wait for the student's attempt, then reveal the solution.

Time budget: 100 marks in 120 minutes is 1.2 minutes per mark. Keep about 10 minutes to check, so work at about 1.1 minutes per mark.

---

# MOCK PAPER (IB1490): Q1 45 marks, Q2 25 marks, Q3 30 marks

## Mock Q1: salary, gender, length of employment (45)
Scenario: Lucas, junior analyst. Random sample of 100 degree-educated employees not in senior management. Variables: annual salary (£000s), gender, length of employment (months).

**a) What type of variable is salary? (1)**
**Solution.** Numerical, continuous.

**Figure 1.1** box plots of salary by gender. Values read from the figure (approximate). Male (n=59): minimum 39, Q1 46, median 50.5, Q3 55.5, upper whisker 61.5, one outlier about 72. Female (n=41): minimum 34, Q1 42, median 48, Q3 52, maximum 66.

**b) (3) i. Estimate the percentage of female employees in the population. ii. State the approximate medians.**
**Solution.** i. 41/100 = 41% (the sample is random, so the sample percentage estimates the population one). ii. Male about £50,500. Female about £48,000.

**c) Write a paragraph on the box plots for a technical but non-statistical audience. (10)**
**Solution (model).** In this random sample of 100 degree-educated employees below senior management (59 men, 41 women), men tended to earn more than women. The middle (median) salary was about £50,500 for men and about £48,000 for women, a difference of roughly £2,500. The middle half of men earned between about £46,000 and £55,500, compared with about £42,000 to £52,000 for women, so the typical spread is similar while the female box sits lower. The lowest female salary (about £34,000) is below the lowest male salary (about £39,000). One man earns about £72,000, well above the other men. The highest female salary (about £66,000) is above all male salaries apart from that one. The two distributions overlap a great deal, so many women earn more than many men. These figures describe the sample and suggest a difference in the wider group of employees; the plot alone does not show why it exists.
Marking habits: centre, spread, shape or outliers, explicit comparison, numbers with units, context, plain words.

**Figure 1.2** scatter plot of salary against employment length, male (x) and female (dots). x from about 37 to 113 months, salary from about 34 to 72.

**d) Comment on the main features and estimate Pearson's r, with justification. (6)**
**Solution.** Positive, roughly linear but weak to moderate association: salary tends to rise with length of employment, with wide scatter around any line. Females are concentrated at shorter employment (about 37 to 90 months); males extend to about 113 months. One high point (about 113 months, £72,000). An estimate of r around 0.3 to 0.4 is reasonable: positive because the cloud slopes upwards, well below 1 because points are widely spread. Any value in that region with a matching justification is defensible.

**Fitted lines.** Males: salary = 43.704 + 0.096 × months. Females: salary = 38.830 + 0.153 × months.

**e) Interpret both lines and predict salary at 60 months for each. (7)**
**Solution.** Males: each extra month of employment is associated with an average rise of £96 in annual salary; the intercept £43,704 is the predicted salary at 0 months, which is outside the data (about 37 months upwards), so it should not be interpreted literally. Females: each extra month is associated with an average rise of £153; intercept £38,830, same caveat.
Male at 60: 43.704 + 0.096 × 60 = 49.464, that is £49,464.
Female at 60: 38.830 + 0.153 × 60 = 48.010, that is £48,010.
Gap at 60 months: £1,454. The female line is steeper, so the predicted gap narrows as employment lengthens (lines would cross near 85.5 months).

**f) State the assumptions of simple linear regression to be checked in both models and how to check them. (8)**
**Solution.** See topics/11-regression.md for the module wording. 1. Linear relationship between x and y: scatter plot of y against x. 2. Independent observations (errors): think about how data were collected (random sample, one record per person). 3. Residuals approximately Normal with mean zero: histogram of residuals. 4. Constant variance of residuals: plot residuals against x or fitted values and look for even scatter with no funnel or curve. Do each check separately for males and females.

**Table 1.1** two-sample t tests (male vs female), df 98. Salary: t = 2.421, P = 0.017. Employment length: t = 5.327, P < 0.001.

**g) Paragraph: "Is there a gender gap in annual salary and should we be concerned?" (10)**
**Solution (model).** There is evidence of a gender gap in average salary among degree-educated employees below senior management: the difference between men and women is statistically significant at the 5% level (t = 2.421, 98 degrees of freedom, P = 0.017), and the median is about £2,500 higher for men. Men in the sample had also worked at the company for significantly longer (t = 5.327, P < 0.001), and salary tends to rise with length of employment. Part of the raw gap may therefore reflect length of service. At the same length of service the picture still needs attention: at 60 months the fitted models predict £49,464 for a man and £48,010 for a woman, a gap of £1,454, although women's predicted pay rises faster with service (£153 against £96 a month). The data cannot show that gender causes the difference, since role, performance, degree subject and working hours were not examined, and the sample excludes senior management. The company should investigate further, for example by comparing people in similar roles with similar service, and should also ask why women in this sample have shorter service.

## Mock Q2: savoury popcorn (25)
125 adults: 75 women (60 like it), 50 men (37 like it).

**a) Sample proportions (2).** **Solution.** Women 60/75 = 0.80. Men 37/50 = 0.74.

**b) z test for difference in proportions at 5%, no continuity correction (12).**
**Solution.** Let π_W, π_M be the population proportions who like the popcorn.
H0: π_W = π_M. H1: π_W ≠ π_M.
Pooled p = (60 + 37)/(75 + 50) = 97/125 = 0.776.
SE = √[0.776 × 0.224 × (1/75 + 1/50)] = 0.0761.
z = (0.80 − 0.74)/0.0761 = 0.79.
From Normal tables P(Z < 0.79) = 0.7852, so two-sided P = 2 × (1 − 0.7852) = 0.43. Critical value 1.96.
Since |z| < 1.96 (P = 0.43 > 0.05), do not reject H0. There is no evidence at the 5% level of a difference between women and men in the target market in the proportion who like the popcorn. The sample difference of 6 percentage points is consistent with chance. (This does not prove the proportions are equal.)
Check conditions: all expected counts are well above 5.

**c) Value of the chi-squared statistic without continuity correction? (3)**
**Solution.** For a 2×2 table the chi-squared statistic equals z², so X² = 0.788² = 0.62, with 1 degree of freedom and the same P value.

**d) 95% CI for the combined proportion who like it (8).**
**Solution.** p = 0.776, n = 125. SE = √[p(1 − p)/n] = √(0.776 × 0.224/125) = 0.0373. CI = 0.776 ± 1.96 × 0.0373 = 0.776 ± 0.073 = (0.703, 0.849). We are 95% confident that between 70% and 85% of the target market like the popcorn, assuming a random sample. np and n(1 − p) are both large, so the Normal approximation is fine.

## Mock Q3: well-being (30)
78 GP surgery patients. Score 0 to 40; **0 = very happy, 40 = no sense of well-being** (lower is better). Figure 3.1: dot plot of score by sex, male n=32 (values about 3 to 35, spread fairly evenly), female n=46 (mostly 0 to 25, dense at low values, one point at 35).

**a) Comment on difference by sex and whether the plot is useful. (6)**
**Solution.** Males tend to have higher scores, meaning poorer well-being, than females. Male scores run from about 3 to 35; females mostly from 0 to 25 with one outlier near 35, and many females score very low. The ranges overlap considerably. The plot shows every value and the outlier, but points with the same score overprint (fewer dots are visible than there are people), so the concentration of data, the median and quartiles cannot be read, and the unequal group sizes are hard to judge.

**b) Another type of plot (2).** **Solution.** Side-by-side box plots (or two histograms on the same scale).

**c) 17 of 78 score below 5. Estimate the probability, 2 d.p. (2)** **Solution.** 17/78 = 0.22.

**d) 10 people selected, independent. i. Distribution (3). ii. P(exactly 2) (5). iii. P(at least 1) (4).**
**Solution.** i. X = number scoring below 5, X ~ Bin(n = 10, p = 0.22): fixed number of trials, two outcomes, constant p, independence.
ii. P(X=2) = [10!/(2! 8!)] × 0.22² × 0.78⁸ = 45 × 0.0484 × 0.13701 = 0.298.
iii. P(X≥1) = 1 − P(X=0) = 1 − 0.78¹⁰ = 1 − 0.0834 = 0.917.

**Table 3.1** age by score: ≤40: 7 below 5, 35 at 5 or more, total 42. >40: 10 below 5, 26 at 5 or more, total 36. Totals 17, 61, 78.

**e) i. Paragraph with percentages on association. ii. Critically appraise "We can see that well-being is definitely influenced by a person's age. It seems that older people are happier". (8)**
**Solution.** i. Among people over 40, 10 of 36 (27.8%) scored below 5, compared with 7 of 42 (16.7%) of those aged 40 or under. So in this sample a favourable score was about 11 percentage points more common in the older group. Overall 17 of 78 (21.8%) scored below 5.
ii. "Definitely" is far too strong: this is one small sample from one GP surgery, no hypothesis test is reported (a chi-squared test without correction gives X² = 1.40, df 1, P = 0.24, so no evidence of association at 5%). "Influenced" claims causation, which observational data cannot show; health or life circumstances may be involved. "Older people are happier" overgeneralises: most people in both groups scored 5 or more, the cut-off splits the data only at 5 and at age 40, and patients at one surgery may not represent the population. A fair sentence: "In this sample a higher percentage of over-40s had a strong sense of well-being (28% against 17%), but the difference could easily be due to chance."

---

# JANUARY 2022 PAPER: Q1 20 marks, Q2 40 marks, Q3 40 marks

## 2022 Q1: health insurance (20)
Table 1.1 (n=94). Under 40: 49 non-smokers, 7 smokers, total 56. 40 and over: 27 non-smokers, 11 smokers, total 38. Totals 76 non-smokers, 18 smokers.

**a) (7) Estimate i. P(<40) ii. P(smoker) iii. P(<40 and smoker) iv. P(<40 | smoker), 2 d.p.**
**Solution.** i. 56/94 = 0.60. ii. 18/94 = 0.19. iii. 7/94 = 0.07. iv. 7/18 = 0.39.

A two-sided test on whether mean house insurance cost differs between under-40s and 40+: t = −6.435, df = 92.

**b) Explain 'two-sided test' and why appropriate (3).**
**Solution.** The alternative hypothesis allows a difference in either direction (μ1 ≠ μ2). It is appropriate because the question is whether the mean costs differ, with no direction specified in advance.

**c) State which test and deduce the P value (7).**
**Solution.**
Test: independent two sample t test (two separate groups; df = n1 + n2 − 2 = 56 + 38 − 2 = 92).
H0: μ1 = μ2 (mean house insurance cost is the same for under-40s and 40 and over). H1: μ1 ≠ μ2.
P value: the booklet has no row for 92, so read the nearest rows, 60 and 120. |t| = 6.435 is beyond the largest column (α = 0.0005: 3.460 at df 60, 3.373 at df 120). So one tail is below 0.0005, and doubled, P < 0.001.
Conclusion: there is very strong evidence that mean house insurance cost differs between clients under 40 and those 40 and over. The negative sign means the first group in the calculation has the lower mean; if that is the under-40s, they pay less on average.

**d) Assumptions (3).**
**Solution.** Observations independent (within and between groups); the cost is approximately Normally distributed in each group (large samples help through the CLT); the two populations have equal variances.

## 2022 Q2: flipped classroom (40)
Table 2.1 (n=856). Dislike flipped: not interesting 29, interesting 111 (total 140). Like: not interesting 141, interesting 575 (total 716). Column totals 170 and 686.

**a) Chi-squared test of association at 5%, no continuity correction, all steps (18).**
**Solution.** H0: no association between liking the flipped classroom and finding the module interesting. H1: there is an association.
E = row total × column total / n.

| Cell | O | E | (O−E)²/E |
|---|---|---|---|
| No, No | 29 | 140×170/856 = 27.80 | 0.0515 |
| No, Yes | 111 | 140×686/856 = 112.20 | 0.0128 |
| Yes, No | 141 | 716×170/856 = 142.20 | 0.0101 |
| Yes, Yes | 575 | 716×686/856 = 573.80 | 0.0025 |

X² = 0.077. df = (2−1)(2−1) = 1. Critical value at 5% = 3.841. 0.077 < 3.841 (P = 0.78), so do not reject H0. No evidence of an association between liking the flipped classroom and finding the module interesting. All expected counts exceed 5.

Figure 2.1: histogram of 856 exam scores with a Normal curve, roughly bell shaped, slight negative skew, centred a little above 60, range about 0 to 98.

**b) X ~ N(62, 16.4²). Probability a student fails (score below 40), with interpretation (11).**
**Solution.** Z = (x − μ)/σ = (40 − 62)/16.4 = −1.34. P(X < 40) = P(Z < −1.34) = 1 − P(Z < 1.34) = 1 − 0.9099 = 0.0901. About 9%: we would expect roughly 9 in every 100 students to score below 40% and fail, if the Normal model holds (the histogram suggests it is reasonable with some skew).

Before the change: n = 764, mean 60, 95% CI (58.7, 61.3).

**c) 95% CI for the flipped cohort: n=856, mean 62, s=16.4 (8).**
**Solution.** SE = s/√n = 16.4/√856 = 0.5605. CI = 62 ± 1.96 × 0.5605 = 62 ± 1.10 = (60.9, 63.1). n is large, so the CLT applies and 1.96 is appropriate. We are 95% confident the population mean score under the flipped approach is between 60.9% and 63.1%.

**d) Compare the intervals: evidence of change at 5%? (3)**
**Solution (module method, as in Sem6 and L7).** The intervals (58.7, 61.3) and (60.9, 63.1) overlap between 60.9 and 61.3, so both population means could plausibly take the same value: comparing the intervals gives no clear evidence of a change.
**CHECK.** Overlap of two 95% intervals is a rough guide and is weaker than a test. A two-sample comparison from the same figures (SE of the difference about 0.87, difference 2) gives a statistic of about 2.3 and P about 0.02, which would indicate a change. The question asks for the interval comparison, so answer with it, and you may add one sentence saying a formal test is needed to settle a small overlap. Ask the module forum which answer they credit.

## 2022 Q3: satisfaction and productivity (40)
12 employees. Satisfaction X: 37, 29, 44, 56, 61, 83, 37, 52, 26, 67, 46, 63. Productivity Y: 41, 37, 29, 60, 47, 85, 29, 29, 20, 62, 60, 80.

**a) Mean and median of satisfaction; skew or outliers? (7)**
**Solution.** Mean = Σx/n = 601/12 = 50.08. Ordered: 26, 29, 37, 37, 44, 46, 52, 56, 61, 63, 67, 83. Median = (46 + 52)/2 = 49. Mean and median are close (mean slightly higher), so there is little suggestion of strong skew or influential outliers; 83 is the highest value and might account for the small difference. With n = 12 this is weak evidence either way.

**b) Features of the scatter plot; is Pearson sensible? (6)**
**Solution.** Positive, roughly linear, moderately strong association; no obvious curve; no extreme outlier (the point near (83, 85) follows the pattern). Both variables are numerical and the pattern is linear, so Pearson's r is sensible. Caveats: only 12 points, scores assigned by Robert after reviewing records.

**c) Compute r and r² and interpret. Given s_x = 16.83, s_y = 21.14, Σ(x−x̄)(y−ȳ) = 3204.75 (10).**
**Solution.** r = Σ(x−x̄)(y−ȳ) / [(n−1) s_x s_y] = 3204.75 / (11 × 16.83 × 21.14) = 3204.75/3913.6 = 0.819. r² = 0.671. About 67% of the variation in productivity is explained by the linear relationship with satisfaction; about 33% is due to other factors. This is association and does not show that satisfaction causes productivity.

Figure 3.2 Excel output: Intercept −3.2777 (SE 11.987, t −0.273, P 0.790). Satisfaction 1.0288 (SE 0.2278, t 4.515, P 0.0011).

**d) Write and interpret the fitted model (7).**
**Solution.** Predicted productivity = −3.28 + 1.03 × satisfaction. Slope: each extra percentage point of satisfaction is associated with an average increase of 1.03 points in productivity; P = 0.001 < 0.05, so there is evidence the population slope is not zero. Intercept: predicted productivity at 0% satisfaction is −3.28, which is impossible and far outside the data (26 to 83), so do not interpret it; its P value (0.79) shows it is not distinguishable from zero.

**e) Critically appraise: "Productivity in this organisation is almost certainly being hindered by overall low satisfaction, as proven in this analysis. The scatter plot in Figure 3.1 clearly shows a direct link between the two. In particular, the fitted regression model output in Figure 3.2 displays a P value of 0.001 associated with satisfaction, which is very low." (10)**
**Solution.** "Proven": statistics gives evidence, never proof. "Hindered by": causal claim from observational data; reverse causation (productive staff feel more satisfied) or a third factor (pay, management, workload) are possible. "Overall low satisfaction": the mean is about 50%, with no benchmark saying this is low, and 12 people cannot describe a global company. Sampling: 12 employees, no random selection stated, chosen by a time-pressed senior manager; possible selection bias. Measurement: staff may not answer honestly to a senior manager; he reviewed records and assigned productivity before asking, and knowing the identities may bias results. "Direct link": the plot shows a linear association only. P = 0.001: it is evidence that the population slope is not zero under the model assumptions; it says nothing about causation or the size of the effect, and the assumptions (linearity, Normal residuals, constant variance, independence) have not been checked and are hard to check with n = 12. Better wording: "In a small sample of 12 employees, higher satisfaction was associated with higher productivity (r = 0.82). This is worth investigating with a larger random, anonymous survey."
