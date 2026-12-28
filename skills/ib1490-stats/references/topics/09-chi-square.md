# 09. Chi-square test of independence (association between categorical variables)

Sources: Lecturer video L12 transcript (cited as [L12]), Seminar 8 slides, question sheet, solutions and Excel files (cited [Sem8 slide n], [Sem8 Qn]), Formulae and Statistical Tables booklet [Tables]. "Lecturer:" marks points added verbally.

## 1. What it is

A hypothesis test asking whether two **categorical** variables are associated, that is, whether the outcome of one is related to the outcome of the other [L12]. Examples: is gender related to voting preference (yes/no)? Is gender related to airline reservation method? Is survey response related to job grade?

- The data form a **contingency table** of **counts**: r rows (categories of one variable) by c columns (categories of the other). Each cell holds an observed frequency O. You have row totals, column totals and the sample size n [L12].
- Only two variables, but each may have any number of categories [L12].
- Lecturer: "association" is a clearer word than "relationship", because the test only assesses whether an association exists and says nothing about the nature of the relationship.
- For a 2x2 table, the test of independence is the same test as comparing two proportions [L12; Sem8 Q3].

### Uses of chi-squared [Sem8 slide 6]
- Compare two proportions.
- Determine independence between two variables.
- Assess goodness-of-fit (listed on the slide; no method or example is given in these materials).
- Chi-squared tests are for categorical variables. It is the most common test in the analysis of contingency tables.

### Z-test or chi-squared? [Sem8 slides 4-5]

When testing proportions:

| Question | Answer | Test |
|---|---|---|
| Do the variables have more than 2 levels? | Yes | Chi-squared |
| 2 levels only: is the sample large and the proportions not too extreme? | Yes | Z-test (chi-squared gives the equivalent result) |
| 2 levels only: otherwise | No | Chi-squared |

The z-test can be used to compare a sample mean with a hypothesised value, two sample means, a proportion with a hypothesised value, and two proportions, but **only with large samples**. It is less commonly used because t-tests and chi-squared tests are more common [Sem8 slide 5].

## 2. Why it works

If the two variables are independent, the split across columns should be the same in every row. That lets you work out the counts you would **expect** under H0. The test measures how far the observed counts are from these expected counts. Small gaps are consistent with chance; large gaps are evidence against independence [L12].

**Expected frequency**

E = (row total x column total) / n

Intuition [Sem8 slides 14-15]: in Seminar 8 Q1, 86 of 855 employees are managers (proportion 0.100585). Under H0 managers are the same proportion of every response group, so of the 208 who said "Better" we expect 0.100585 x 208 = 20.92 managers and 0.89941 x 208 = 187.08 others.

**Test statistic** (given in the booklet [Tables])

X² = Σ (O - E)² / E, summed over every cell

- O = observed count in a cell; E = expected count in that cell under H0; Σ = add over all r x c cells.
- Squaring stops positive and negative gaps cancelling. Dividing by E scales each gap to the size of the cell.
- X² is never negative. X² = 0 only if every O equals E.
- Lecturer: the fully written double-sum notation (over i rows and j columns) is for the mathematically minded and need not be memorised or derived.

**Degrees of freedom**

df = (r - 1) x (c - 1)

r = number of rows, c = number of columns (excluding totals). A 2x2 table has df = 1. Lecturer intuition: with the row and column totals fixed, once you know (r-1)(c-1) cells all the others can be deduced by subtraction. In a 3x2 table, calculating 2 expected values fixes the other 4.

(The L12 transcript says "number of rows minus number of columns minus"; this is a slip for (r - 1) times (c - 1).)

**P-value**

The chi-square distribution is a distribution of squared values, so it starts at 0 and only the **upper tail** is used [L12]. p = P(chi-square with df > X²). A bigger X² means a smaller p and stronger evidence against H0 (for a given df). H1 has no direction, so there is no "doubling" of the tail.

**Critical values at 5%** [Tables]: df 1: 3.841; df 2: 5.991; df 3: 7.815. Reject H0 if X² exceeds the critical value.

**Reading the table** [Sem8 Q1]: go to the df row and find the two entries either side of X². The column heading χ²_α means that area α lies to the right of that value, so you can bracket p. Keep moving right for a sharper bound [L12].

## 3. Method (show every step) [Sem8 Q1; L12]

1. H0: the two variables are independent (there is no association between them).
2. H1: the two variables are not independent (there is an association).
3. Assume H0 is true.
4. Compute each E, then (O - E)²/E for each cell, add to get X², state df, find p from the table.
5. Conclude in context, in plain English, mentioning the strength of evidence.

The default significance level is 5%. Lecturer: use 1% if you want stronger evidence before rejecting H0 (this reduces the risk of a Type I error), but only with a good reason.

Quick arithmetic checks:
- Expected counts have the same row and column totals as observed counts.
- Lecturer: E should be broadly similar in size to O. An expected value of 1,000 in a table like this signals a mistake.

## 4. When to use it, and when not

Use it for two categorical variables recorded as counts.

**Large-sample rule** (the test is an approximation) [L12]:
- at least 80% of cells must have **expected** frequencies greater than 5, and
- **all** cells must have expected frequencies greater than 1.

It is the **expected** counts that matter. If the rule fails, try **combining categories**. (Lecturer mentions a seminar example of this; no such example appears in Seminar 8.)

Do not use it for numerical variables (use correlation or regression, files 10 and 11).

## 5. Interpretation sentences

- Significant: "There is very strong evidence (X² = 28.81, df = 2, p < 0.005) that reservation method is associated with gender: men and women tend to book in different ways."
- Not significant: "These data give no evidence (X² = 5.22, df = 3, p = 0.16) that the response depends on employee classification."
- For a non-statistician, then quote the percentages that show **how** the groups differ. The test itself does not say which categories differ or how.

## 6. Common traps

- Using percentages in the formula. O and E must be counts.
- Applying the "greater than 5" rule to observed counts.
- df from the number of cells or including the Total row and column.
- "Fail to reject H0" written as "the variables are independent". It means there is insufficient evidence of an association. (The official Sem8 Q1 solution does say "therefore, that the two variables are independent"; in the exam, word it as lack of evidence.)
- Claiming causation from a significant association.
- Reading a huge X² or tiny p as a huge difference. It measures strength of evidence; with n in the tens of thousands even modest gaps give enormous X². Quote the proportions.
- Rounding E too hard before squaring the gap.

## 7. Lecture example: gender and reservation method [L12]

An airline surveys customers and records gender (2) and reservation method (3 categories, including booking through an agent and by phone). The table is called 3x2 (3 methods, 2 genders). Level of significance 5%.

1. H0: no association between gender and reservation method.
2. H1: there is an association (for example, men may prefer phone and women another method).
3. Assume H0.
4. Figures quoted aloud: 256 women booked through an agent; their expected count is 233.5; that cell contributes (256 - 233.5)²/233.5 = 2.166 (with unrounded E). Summing all six cells gives X² = 28.81. df = (3 - 1)(2 - 1) = 2. Critical value at 5% = 5.991.
5. 28.81 > 5.991, and it also exceeds the 0.5% value (10.597), so p < 0.005. Very strong evidence that gender and reservation method are not independent.

Limitation of the source: only the audio transcript is available, and the full observed table cannot be recovered from it. The sample size is heard as both 513 and 530 (530 is used in the calculations) and the female total is heard as 336, which does not reproduce E = 233.5. Do not reuse these as a practice table.

The same lecture opens with the 2x2 case (gender by vote for proposition A, carried over from the two-proportions lecture): H0 no relationship between gender and voting preference, H1 there is one [L12].

---

# Seminar 8 questions

## Sem8 Q1: business conditions survey (chi-square, 4x2)

**Question** (adapted from Siegel). Your firm is considering expansion to a nearby city. Employees there were asked "Will business conditions in this area get better, stay the same or get worse?"

| Response | Managers | Other employees | Total |
|---|---|---|---|
| Better | 23 ( %) | 185 ( %) | |
| Same | 37 ( %) | 336 ( %) | |
| Worse | 11 ( %) | 161 ( %) | |
| Not sure | 15 ( %) | 87 ( %) | |
| Total | ( %) | | |

a) Fill in the missing totals and percentages.
b) Undertake a chi-squared test of independence to investigate whether the response appears to be independent of employee classification. Interpret. Use the 5% level.

### Solution

**a)** Column percentages (the official solution):

| Response | Managers | Other employees | Total |
|---|---|---|---|
| Better | 23 (26.7%) | 185 (24.1%) | 208 |
| Same | 37 (43.0%) | 336 (43.7%) | 373 |
| Worse | 11 (12.8%) | 161 (20.9%) | 172 |
| Not sure | 15 (17.4%) | 87 (11.3%) | 102 |
| Total | 86 (100%) | 769 (100%) | 855 |

(The managers' column adds to 99.9% through rounding.)

The slides also show row percentages [Sem8 slide 10]: Better 11.1% / 88.9%; Same 9.9% / 90.1%; Worse 6.4% / 93.6%; Not sure 14.7% / 85.3%; Total 10.1% / 89.9%. Column percentages compare the answers of managers with those of others; row percentages show who makes up each answer. Say which you are using.

**b)**
1. H0: survey response is independent of employee classification.
2. H1: survey response is not independent of employee classification.
3. Assume H0 is true.
4. E = row total x column total / 855.

| Cell | O | E | O - E | (O - E)²/E |
|---|---|---|---|---|
| Better, manager | 23 | 208x86/855 = 20.92 | 2.08 | 0.206 |
| Same, manager | 37 | 373x86/855 = 37.52 | -0.52 | 0.007 |
| Worse, manager | 11 | 172x86/855 = 17.30 | -6.30 | 2.295 |
| Not sure, manager | 15 | 102x86/855 = 10.26 | 4.74 | 2.190 |
| Better, other | 185 | 208x769/855 = 187.08 | -2.08 | 0.023 |
| Same, other | 336 | 373x769/855 = 335.48 | 0.52 | 0.001 |
| Worse, other | 161 | 172x769/855 = 154.70 | 6.30 | 0.257 |
| Not sure, other | 87 | 102x769/855 = 91.74 | -4.74 | 0.245 |
| Sum | | | | **X² = 5.224** |

All E exceed 5, so the test is valid. df = (4 - 1)(2 - 1) = 3. From the df = 3 row: 0.584 (χ²_0.900) < 5.224 < 6.251 (χ²_0.100), so 0.1 < p < 0.9; it is enough to state p > 0.1. Software gives p = 0.156. Also 5.224 < 7.815.

5. p > 0.05, so we do not reject H0. There is no evidence from these data that survey response is related to employee classification.

Official wording adds "and, therefore, that the two variables are independent". That goes further than the test allows (see traps). The solution tables list E = 187.09 in one place and 187.08 in another; 187.08 is correct to 2 d.p.

Plain-English paragraph: "Managers and other staff gave broadly similar views. The largest gaps were that fewer managers expected conditions to get worse (13% against 21%) and more were unsure (17% against 11%), but differences of this size could easily arise by chance in a sample of this size."

## Sem8 Q2: breakfast cereal (z-test for two proportions)

**Question.** A food company asks a random sample of 100 adults (18+) to taste a new cereal and answer "Do you like this breakfast cereal?". The report says "40/57 women said that they like the new breakfast cereal compared to 21/43 men".
a) Calculate the two sample proportions, to 2 d.p., showing working.
b) Carry out a z-test comparing the proportions of women and men who like the cereal. Show all steps and interpret. 5% level, no continuity correction. Given: p̂ = (40+21)/(57+43) = 0.61.

### Solution

**a)** Women: 40/57 = 0.70. Men: 21/43 = 0.49.

**b)**
1. H0: there is no difference in the proportion of women and men who like the cereal.
2. H1: there is a difference.
3. Assume H0 is true.
4. z = (p1 - p2) / SE(p1 - p2), where SE(p1 - p2) = √[ p̂(1 - p̂)(1/n1 + 1/n2) ] and p̂ = (n1 p1 + n2 p2)/(n1 + n2).
   - p1, p2 = sample proportions; n1 = 57, n2 = 43; p̂ = pooled proportion, the best common estimate if H0 is true.
   - SE = √[0.61 x 0.39 x (1/57 + 1/43)] = 0.09852.
   - z = (40/57 - 21/43)/0.09852 = 2.17.
   - Table area to the left of 2.17 = 0.9850, so one tail = 0.015 and two-tailed p = 2 x 0.015 = 0.03.
5. p = 0.03 < 0.05: we have evidence of a difference between women and men in liking the new cereal (women higher in the sample).

Rounding warning: using the rounded 0.70 - 0.49 = 0.21 gives z = 2.13. Carry unrounded values to get 2.17.

Link to chi-square (tutor addition, computed): the same data as a 2x2 table give X² = 4.691 = z² (2.166²), df = 1, p = 0.030.

## Sem8 Q3: cancer screening by ethnicity (chi-square and z in Excel)

**Question.** Uptake of breast and bowel screening, England 2000-02 (data in the Excel file):

| Ethnicity | Breast and bowel | Breast only | Bowel only | Neither | Total |
|---|---|---|---|---|---|
| South Asian | 1057 (29.9%) | 1430 (40.4%) | 143 (4.0%) | 909 (25.7%) | 3539 |
| Non-Asian | 40969 (59.4%) | 14091 (20.4%) | 4735 (6.9%) | 9232 (13.4%) | 69027 |

a) Carry out a chi-squared test in Excel comparing the proportion of South Asian and non-Asian women who undertook "at least one of breast or bowel cancer screening".
b) Carry out a z-test in Excel for the same comparison and verify you obtain the same result.

### Solution

"At least one" = breast and bowel OR breast only OR bowel only = Total - Neither.

| Screened? | Asian O (E) | Non-Asian O (E) | Total |
|---|---|---|---|
| Yes | 2630 (3044.43) | 59795 (59380.57) | 62425 |
| No | 909 (494.57) | 9232 (9646.43) | 10141 |
| Total | 3539 | 69027 | 72566 |

Look at the proportions first: Asian 2630/3539 = 0.7431; non-Asian 59795/69027 = 0.8663.

**a)**
1. H0: no association between screening uptake and ethnicity (for a 2x2 table this is the same as saying the proportion screened is equal in the two groups).
2. H1: there is an association.
3. Assume H0.
4. Contributions (O - E)²/E: Yes/Asian 56.415; No/Asian 347.275; Yes/non-Asian 2.892; No/non-Asian 17.805. X² = **424.387**, df = 1.
5. p < 0.001 (Excel: 2.7 x 10⁻⁹⁴). Very strong evidence of a difference in screening uptake between South Asian and non-Asian women.

**b)**
1. H0: no difference in the proportion of Asian and non-Asian women undertaking at least one screening.
2. H1: there is a difference.
3. Assume H0.
4. p̂ = 62425/72566 = 0.8603. p1 - p2 = 0.7431 - 0.8663 = -0.1231 (unrounded values). SE = √[0.8603 x (1 - 0.8603) x (1/3539 + 1/69027)] = 0.0059759. z = -0.1231/0.0059759 = **-20.60**. P(|Z| > 20.60) is off the table, so p < 0.001.
5. Very strong evidence of a difference in the proportion undertaking at least one type of screening.

**Key connection:** z² = (-20.6007)² = 424.387 = X². The two tests are equivalent for a 2x2 table.

The official text prints z = -20.601; recomputation gives -20.6007. Immaterial. The solution document is headed "Seminar 7" and labels this question "Q4"; it is Seminar 8 Q3.

Excel formulas used [Sem8 Q3 solutions file]:
- Expected: `=(row total * column total)/grand total`, for example `=(D6*$B$8)/$D$8`
- Cell contribution: `=(B6-B14)^2/B14`, then `=SUM(...)` for X²
- P-value: `=CHISQ.DIST.RT(X2, df)` or directly `=CHISQ.TEST(observed_range, expected_range)`
- z p-value: `=2*(1-NORM.DIST(ABS(z),0,1,TRUE))`

Interpretation for a lay reader: "About 74 in 100 South Asian women had at least one of the two screenings, compared with about 87 in 100 other women. A gap this large in a study of over 72,000 women is very unlikely to be chance. The figures do not tell us why the gap exists."
