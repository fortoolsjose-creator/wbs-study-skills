# 11. Simple linear regression

Sources: Lecture 10 slides [L10 slide n], Lecture 9 slides [L9 slide n], videos L14 parts 1 to 4 [L14-1] to [L14-4] with the Excel file for part 4, Seminar 9 slides, sheet, solutions and Excel file [Sem9 Q4]. "Lecturer:" marks points added verbally.

## 1. What and why

Correlation gives one number for direction and strength. It gives **no equation**, so it cannot say how much y changes when x changes. Regression fits a straight line that does this and allows prediction [L14-1]. "A simple regression is a more sophisticated version of a correlation" [L10 slide 24].

Names (know them all) [L14-1; L10 slides 8-9]:
- **y**: response, outcome or **dependent** variable; vertical axis; the thing to predict.
- **x**: predictor, **explanatory** or **independent** variable; horizontal axis.

Questions regression answers [L14-1]: How much of the variation in y is explained by variation in x? Can y be predicted from x, and how accurately?

"Simple" means one x. Several x variables is multiple regression, outside this module.

Use it when both variables are numerical and the scatter plot shows a roughly straight-line pattern. Plot first [L14-1]. Do not use it for curved patterns or categorical outcomes.

## 2. The model

Theoretical (population) model [L10 slide 7]:

y = a + b x + error

- a = **intercept**: value of the line when x = 0.
- b = **slope**: change in y divided by change in x (dy/dx), the change in average y per one unit increase in x.
- a + bx = linear, **predictable** part; error = **unpredictable** part not explained by x [L14-1; L10 slide 11].

Fitted model: **ŷ = â + b̂ x**

Hats mean estimates from the sample; ŷ is the predicted (fitted) value. a and b are population parameters, estimated like a mean or proportion, so they carry standard errors and confidence intervals [L14-1; L14-2].

**Residual** = observed - predicted = y - ŷ [L10 slide 13]. Positive: the point is above the line.

## 3. Least squares

The best line **minimises the sum of the squared residuals**, Σ(y - ŷ)². Squaring stops positive and negative errors cancelling [L14-1; L10 slide 15].

**Slope** (equivalent forms)

b̂ = Σ(x - x̄)(y - ȳ) / Σ(x - x̄)² = cov(x, y)/var(x) = r x s_y/s_x

Computing form (easiest by hand) [Sem9 Q4]:

b̂ = [ Σxy - (Σx)(Σy)/n ] / [ Σx² - (Σx)²/n ]

**Intercept**: â = ȳ - b̂ x̄ (so the line passes through (x̄, ȳ)).

- The slope is r rescaled by the variability of the data; it equals r only if the two variances are equal [L10 slide 19].
- b̂ and r always have the same sign.
- Lecturer: no need to memorise these formulas; understand them and, above all, interpret them.
- The slope and intercept formulas are **not** in the exam booklet's list (the booklet has no regression section), so put them on your own notes. Lecturer: a formula missing from the booklet may still be needed [L10 slide 44].

## 4. Interpreting

**Slope:** "For each one unit increase in [x, with units], average [y] increases/decreases by b̂ [units]."
**Intercept:** "The predicted [y] when [x] is 0 is â." Check whether x = 0 is meaningful.
Always write the left-hand side as **predicted** or **average** y. Full marks require it [L10 slide 28].

Lecture example [L10 slides 18-22]: predicted babies = 1.63 + 0.038 x mortality. "An increase of 1 in child mortality (per 1000) means an average increase of 0.038 in fertility." R² = 0.747: roughly 75% of the variance of fertility can be predicted by child mortality. (The slide asks "do countries with higher child mortality tend to have higher fertility?")

Small data set in the video: advertising expenditure and sales, 13 companies. Scatter plot shows a strong positive linear pattern, r = 0.943, R² about 89% [L14-1]. The full data and calculation are in section 4b.

## 4b. Lecture worked example: advertising and sales [L14-3, L14-4]

y = sales (£000), x = advertising expenses (£000), 13 companies.

| Company | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| x | 3.828 | 3.654 | 3.696 | 4.406 | 5.401 | 5.804 | 7.010 | 7.714 | 8.426 | 7.453 | 8.475 | 9.210 | 9.345 |
| y | 39.39 | 43.88 | 58.77 | 44.39 | 68.32 | 59.82 | 68.79 | 87.91 | 85.75 | 76.79 | 88.93 | 87.36 | 96.09 |

**By hand** (lecturer: you will not be asked to do the full fit by hand, Excel does it; understand the process).
n = 13, Σx = 84.422, Σy = 906.19, Σx² = 603.105, Σxy = 6351.54, Σy² = 67631.07.
b̂ = (6351.54 − 84.422 × 906.19/13) / (603.105 − 84.422²/13) = **8.51**
â = ȳ − b̂x̄ = 69.71 − 8.51 × 6.494 = **14.47**
**Predicted sales = 14.47 + 8.51 × advertising.**

**Slope in words:** "For every additional £1,000 spent on advertising, sales are expected to rise on average by £8,510."
**Intercept:** x observed only from about 3.65 to 9.35 (£3,650 to £9,350). x = 0 is outside that range and the relationship may not stay linear there, so the intercept has no practical meaning. It is still needed for the line to fit.

**Fit:** r = 0.943, R² = 0.89. About 89% of the variation in sales is explained by the linear relationship with advertising. (The part 4 transcript says "70%" once, a slip.)
**Why R² works:** with no regression, the baseline prediction for every company is mean sales. Total variation (observed − mean) splits into the regression part (fitted − mean) and the residual part (observed − fitted).

**Excel output**

| | df | SS | MS |
|---|---|---|---|
| Regression | 1 | 3970.36 | 3970.36 |
| Residual | 11 | 493.00 | 44.82 |
| Total | 12 | 4463.35 | |

F = 88.59, Significance F = 1.3E-06. The model predicts significantly better than using mean sales for every company.

| | Coefficient | SE | t | P-value | 95% CI |
|---|---|---|---|---|---|
| Intercept | 14.47 | 6.156 | 2.35 | 0.038 | 0.92 to 28.01 |
| Advertising | 8.507 | 0.904 | 9.41 | 1.3E-06 | 6.52 to 10.50 |

**Slope test, lecturer's steps:** define the significance level (5%). H0: b = 0 (population slope). H1: b ≠ 0. Assume H0. s_res = √44.82 = 6.695; S_xx = 54.87; SE = 6.695/√54.87 = **0.904** (the transcript says 0.990, a slip). t = 8.507/0.904 = 9.41 with n − 2 = 11 df (one-sample t for a mean uses n − 1). Table: 9.41 is beyond the largest 11 df value, 4.437 (one tail 0.0005), so two-sided p < 0.001. Strong evidence of a relationship; advertising is a significant predictor of sales.

**95% CI:** 8.507 ± 2.201 × 0.904 = (6.52, 10.50). "We are 95% confident the population slope lies between about 6.5 and 10.5."

**Checking assumptions [L14-4].** Excel: Data > Data Analysis > Regression; Input Y = sales, Input X = advertising, tick Labels, choose the output cell, tick Residuals, Residual Plots and Normal Probability Plots. Add the ToolPak if Data Analysis is missing.
- Histogram of residuals: centred near 0. With 13 points it has gaps and is of limited use.
- Normal probability plot: better for small samples; points close to the line means approximate Normality. Here they are close enough.
- Residuals against x: spread seems to shrink as x grows, mostly because of one large residual (+12.9, company 3), a possible outlier. With this sample size there is no clear problem; a bigger sample would be needed to judge.

**If an assumption fails** (the remedies go beyond the module): spread changing with x, try transforming y (for example log y); curvature, a different model is needed (for example adding an x² term).

## 5. R², coefficient of determination

R² = r² = proportion of variability in y explained by the linear relationship with x.

From sums of squares [Sem9 slides 46]:

- SS_total = Σy² - (Σy)²/n = Σ(y - ȳ)² (all the variation in y)
- SS_reg = (Σxy - Σx Σy/n)² / (Σx² - (Σx)²/n) (variation explained by the line)
- SS_residual = SS_total - SS_reg = Σ(y - ŷ)²
- **R² = SS_reg / SS_total**

"What is a good R²?" [L10 slide 23]
- It depends on the question; one rule of thumb is that R² > 0.25 is pretty good.
- It is not always useful for comparing models, because R² naturally rises with the number of independent variables; other statistics exist for that (Excel reports Adjusted R²).

## 6. Assumptions [L14-2; L10 slide 4]

| Assumption | Meaning | Check |
|---|---|---|
| Linearity | straight-line relationship between x and y | scatter plot; residual plot shows no curve |
| Normality | y is normally distributed **for each value of x** | histogram of residuals roughly bell shaped, centred on 0 |
| Constant (common) variance | spread of y is the same at every x | points and residuals keep a similar spread; no funnel |
| Independent errors | listed by the lecturer in the summary | residuals show no pattern |

- **x need not be normally distributed**, nor even random: in an experiment the researcher may choose the x values. Lecturer: students often forget this.
- y as a whole need not be checked as one lump; the requirement is about y at each x. The mean of that distribution changes with x.
- Normality is hard to judge from the scatter plot alone.

**Order of work:** quick look at the scatter plot, fit the model, then check thoroughly with **residuals** (you must fit before you can have residuals).

**Residual plots:** plot residuals against x or against fitted values ŷ. Good: random scatter, evenly spread around 0. Bad:
- spread changes with x (fan or funnel): constant variance (or normality) fails;
- a linear or curved pattern: something has been missed, either the relationship is not linear or other variables should be included (multiple regression) [L14-2].

## 7. Inference on the slope

If b = 0, x does not help predict y. Test and interval show whether the predictor significantly influences the outcome [L14-2].

**Residual standard deviation**: s_res = √[ Σ(y - ŷ)² / (n - 2) ], the typical distance of points from the line (y units). n - 2 because two parameters are estimated.

**S_xx** = Σ(x - x̄)²

**SE(b̂) = s_res / √S_xx**: smaller with less scatter, more spread in x and larger n.

**95% confidence interval:** b̂ ± t(n-2, 0.025) x SE(b̂)

**Test:** H0: b = 0; H1: b ≠ 0; assume H0; t = (b̂ - 0)/SE(b̂) = b̂/SE(b̂), with n - 2 df; two-sided p; conclude in context.

Rearrangement useful with partial output: SE(b̂) = b̂ / t.

A CI that excludes 0 agrees with p < 0.05.

## 8. Reading Excel output [Sem9 Q4 solutions file]

Data > Data Analysis (ToolPak) > Regression. Input Y Range = outcome; Input X Range = predictor; tick Labels; choose Output Range; tick Residuals and Residual Plots (and Normal Probability Plots) [Sem9 slides 42-44].

| Output label | Meaning | Value in Sem9 Q4 |
|---|---|---|
| Multiple R | \|r\| (Pearson's correlation here) | 0.8342 |
| R Square | coefficient of determination | 0.6959 |
| Adjusted R Square | R² adjusted for model complexity | 0.6943 |
| Standard Error (top block) | s_res, residual standard deviation | 4.218 |
| Observations | n | 190 |

| ANOVA | df | SS | MS | F | Significance F |
|---|---|---|---|---|---|
| Regression | 1 | 7654.75 | 7654.75 | 430.26 | 1.75E-50 |
| Residual | 188 | 3344.73 | 17.79 | | |
| Total | 189 | 10999.48 | | | |

| | Coefficients | Standard Error | t Stat | P-value | Lower 95% | Upper 95% |
|---|---|---|---|---|---|---|
| Intercept | 64.352 | 0.661 | 97.32 | 9.0E-163 | 63.048 | 65.657 |
| X Variable 1 (age) | 0.69686 | 0.03360 | 20.74 | 1.75E-50 | 0.6306 | 0.7631 |

- MS = SS/df; residual MS = s_res² (17.79 = 4.218²). F = MS regression / MS residual; **Significance F** is its p-value. In simple regression F = t² for the slope (20.7426² = 430.26) and the two p-values are identical.
- R² = 7654.75/10999.48 = 0.696.
- E-50 means x 10⁻⁵⁰; report as p < 0.001.
- "X Variable 1" is the slope (it takes the variable name if labels are read).

Cell formulas used: `=(sumXY-(sumX*sumY)/n)/(sumX2-sumX^2/n)` slope; `=ybar-b*xbar` intercept; `=T.INV(0.975,n-2)`; `=SQRT(SUM(resid_sq)/(n-2))`; `=sres/SQRT(Sxx)`; `=T.DIST.2T(t,n-2)`.

## 8b. P value of the F test and the test for the intercept

On the official topic list [L10 slides]. The materials show the Excel output; the written steps below are standard theory set out for this skill.

**F test: does the model explain anything?**
- H0: there is no linear relationship (slope b = 0). H1: b ≠ 0.
- F = MS regression / MS residual, with df 1 and n − 2. MS = SS / df. A large F means the line explains much more variation than is left over.
- Read the P value from Excel as **Significance F**. The booklet has no F table, so you will not look it up.
- In simple regression F = t² of the slope and the two P values are equal.
- Example (Sem9 Q4): F = 7654.75 / 17.79 = 430.3, Significance F = 1.75E-50, so P < 0.001. "There is very strong evidence of a linear relationship between age and length."

**Intercept test**
- H0: intercept a = 0. H1: a ≠ 0. t = â / SE(â), df n − 2. Take SE(â) and the P value from the output.
- 2022 paper: t = −3.278 / 11.987 = −0.27, P = 0.79: no evidence the intercept differs from 0. This says nothing about whether x predicts y; the slope answers that. Interpret the intercept only if x = 0 makes sense.

**Check question:** Excel gives Significance F = 0.0011 in the 2022 output's model. What is the slope P value? (The same, 0.0011.)

## 9. Causation and limits [L10 slide 24; L9 slide 29]

- Being able to run a regression does not mean you have established causality.
- Establishing causality about real-world phenomena needs much more complex models, with multiple independent variables so that everything that might affect y is considered, and which account for patterns in the data.

## 10. Common traps
- Swapping x and y.
- Writing y = ... where ŷ (predicted/average) is meant.
- "Each unit of x increases y by b" stated as cause, or as true of every individual (it is an average).
- Using n - 1 in s_res or the t df (it is n - 2).
- Checking that x is normal.
- Confusing Excel's two "Standard Error"s: s_res (top) and SE of a coefficient (bottom table).
- A tiny p-value shows strong **evidence** of a non-zero slope; size of effect is b̂ and closeness of fit is R².
- High R² does not prove the assumptions hold.

---

# Sem9 Q4: infant age and length (full regression)

**Question.** Sheet 4 has lengths (cm) and ages (months) of 190 infants.
a) Use an appropriate plot to explore the relationship; describe it.
b) Calculate Pearson's r and the coefficient of determination; explain it.
c) Fit a simple linear regression. Is age a predictor of length? Write the fitted model and a plain sentence.
d) 95% confidence interval for the slope, using s_res = √[Σ(y - ŷ)²/(n - 2)].
e) Test whether the slope differs from 0.
f) Check with the Excel ToolPak.
g) Plot residuals against fitted values, residuals against x, and a histogram of residuals. Are the assumptions satisfied?

Summary sums (to work it by hand): n = 190, Σx = 3315, Σy = 14537, Σx² = 73601, Σxy = 264617, Σy² = 1123233, Σ(y - ŷ)² = 3344.733.

## Solution
**a)** Scatter plot, age on x, length on y. Positive, roughly linear relationship; ages 5 to 36 months, lengths 56 to 98 cm. One or two possible outliers, such as the child aged 35 months with length about 73 cm. Check that such points do not exert undue influence.

**b)** x̄ = 17.447, ȳ = 76.511, s_x = 9.1325, s_y = 7.6288, Σ(x - x̄)(y - ȳ) = 10984.605.
r = 10984.605/(189 x 9.1325 x 7.6288) = **0.834**. R² = 0.834² = **0.696**: roughly 70% of the variability in length is explained by its linear relationship with age. The other 30% is due to other things.

**c)**
b̂ = (264617 - 3315 x 14537/190) / (73601 - 3315²/190) = 10984.605/15762.974 = **0.69686**
â = 76.511 - 0.69686 x 17.447 = **64.35**

**predicted length = 64.35 + 0.697 x age**

"A one month increase in age goes with an average increase in length of 0.697 cm." Age is a predictor of length (see d and e). Tutor note: 64.35 is the fitted length at age 0, which is outside the observed ages (5 to 36 months), so do not lean on it.

**d)** s_res = √(3344.733/188) = 4.218. S_xx = 15762.97. SE = 4.218/√15762.97 = 0.033596. df = 188, t(188, 0.025) = 1.9727.
CI = 0.69686 ± 1.9727 x 0.033596 = **(0.631, 0.763)** cm per month.
Sentence: "We are 95% confident that average length rises by between 0.63 and 0.76 cm for each extra month of age."

**Discrepancy:** the official solution text says "182 degrees of freedom". The correct value is 190 - 2 = **188**. Its multiplier 1.9727 is the 188 df value, so the interval (0.6305, 0.7631) is unaffected; recomputation gives (0.6306, 0.7631). With the printed table, use the nearest df row (not above 188 if rows are skipped) and say so.

**e)**
1. H0: b = 0.
2. H1: b ≠ 0.
3. Assume H0.
4. t = 0.69686/0.033596 = 20.74, df = 188, p = 1.75 x 10⁻⁵⁰.
5. p < 0.05, so reject H0. Very strong evidence that length is associated with age.

The slides leave step 5 as a question and then say there is "a strong relationship"; the solution says "strong evidence that age affects length". In your answer, let p speak for strength of evidence, and use b̂ and R² for the size and closeness of the relationship.

**f)** ToolPak output matches: see section 8.

**g)**
- Residuals vs fitted: random scatter centred on zero, no sign of the spread increasing or decreasing.
- Residuals vs age: no apparent relationship.
- Histogram: fairly symmetric, roughly bell shaped.
- One or two slightly extreme residuals worth checking (the largest are -15.7 at age 35, length 73 and -13.2 at age 7, length 56; residuals run from -15.7 to 11.3), not much cause for concern.
Conclusion: the assumptions appear to be satisfied.

---

# Past exam question worked in class: Q2 of the 2018/19 paper [L9 slides 30-35; L10 slides 25-38]

**Scenario.** Ryan Sinclair, a part-time MBA student and Database Manager at a multi-site organisation employing over 6000, researches factors affecting well-being at work. He asked all 124 members of his department to complete a questionnaire; 78 did. Score 0 (complete dissatisfaction) to 40 (complete well-being). He also recorded length of employment (years) and gender.

## a) Population and design (6 marks)
His stated aim: "The aim of this research is to investigate factors that affect a person's sense of well-being in the workplace." Deduce the population of interest, critically appraise the design and comment on generalisability.

### Solution
- (1) Population: people who work / are employed.
- (5) Any five separate points: the aim is very vague; no restrictions stated (age, length of employment, gender, sector, full or part time); vagueness makes it hard to say who results generalise to; sample quite small; only willing participants, so risk of bias; not randomly sampled; representativeness unknown (aim ill-defined and sampling non-random); one department only; one site of a multi-site organisation; one industry sector; other sensible points.

## b) Reading the scatter plot (3 marks)
Figure 2.1 plots well-being score against length of employment (female n = 44, dots; male n = 34, stars) with separate fitted lines, both sloping down, the female line lower. Estimate the minimum and maximum scores for each gender.

### Solution
Maximum 40 for both (must be exact). Minimum for men 5 (accept 4-6). Minimum for women 1 (accept 1-2). One mark each.

## c) Male equation (2 marks)
Figure 2.2, male regression output, n = 34:

| | Coefficients | Standard Error | t Stat | P-value |
|---|---|---|---|---|
| Intercept | 31.62562617 | 2.847203739 | 11.10760911 | 1.63274E-12 |
| Length of employment | -1.0174546 | (blank) | -3.59134545 | (blank) |

Ryan would like multiple regression for gender and length together but is unsure how, so he fits one simple regression per gender.

### Solution
**Predicted well-being score = 31.63 - 1.02 x length of employment.** The left side must say predicted/average. (Each extra year goes with an average score about 1 point lower for men.)

## d) Female equation by eye (4 marks)
Using c) and the figure, deduce the approximate female line, justifying the slope.

### Solution
**Predicted score = 28.43 - 1.21 x length of employment.** (2 marks; accept intercept 27-29 and slope -1.04 to -1.4.) (2 marks) Justification: the female line appears very slightly steeper than the male line, so the slope is negative and slightly larger in size.

## e) 95% CI for the male slope (8 marks)
Show all steps and formulas.

### Solution
- Formula: b̂ ± t(n-2, 0.025) SE(b̂)
- df = 34 - 2 = 32; t = 2.037 (accept 2.030 to 2.042, the table values for 35 and 30 df)
- SE(b̂) = b̂/t = -1.0174546/-3.591345 = 0.28331
- -1.0174546 ± 2.037 x 0.28331
- **(-1.595, -0.440)**

The interval excludes 0: evidence of a negative association (computed p = 0.001, the blank cell). "For men, each extra year of service goes with an average well-being score between about 0.4 and 1.6 points lower." This does not show that length of service causes lower well-being.

## f) Report on bullying (12 marks)
Each of the 78 was then asked whether they had experienced bullying at the company.

| Table 2.1 (n = 78) | Yes | No | Total |
|---|---|---|---|
| Male, n (%) | 10 (29.4%) | 24 (70.6%) | 34 |
| Female, n (%) | 18 (40.9%) | 26 (59.1%) | 44 |
| Male, years employed, mean (SD) | 9.9 (2.8) | 8.6 (5.3) | 9.0 (4.7) |
| Female, years employed, mean (SD) | 11.8 (4.7) | 9.0 (4.7) | 10.2 (4.8) |

Write a short report for an educated non-statistical audience on experiences of bullying by gender and length of employment. Link back to Ryan's assertion that well-being appears lower for women. Does the table provide any evidence to explain this?

### Solution (mark scheme)
- 2 marks each for any two sensible observations: 40.9% of women against 29.4% of men report bullying, which on the face of it suggests women are more likely to experience it (or the equivalent about "not bullied"); bullied men averaged 9.9 years' service; bullied women 11.8 years; among those not bullied, average service of men and women is more similar.
- 2 marks: bullied women have longer average service, so it is hard to disentangle gender from length of employment (gender may not be the issue).
- 2 marks: link to well-being: gender may matter since more women report bullying, but length of employment may have a bigger effect; more exploration needed (multiple regression would help).
- 4 marks for style: not too statistical, well written and explained, table interpreted correctly, coherent paragraphs, no bullet points.

Model paragraph (written for this file): "In this department, about four in ten women (18 of 44) said they had been bullied, compared with about three in ten men (10 of 34). Those who reported bullying had also tended to work there longer, especially women (about 12 years on average, against 9 years for women who had not). This matters when looking at Ryan's observation that women seem to have lower well-being: bullying may be part of the story, but longer service also goes with lower well-being scores, and the table cannot separate the two. The difference in bullying rates comes from a small group of volunteers in one department and could be due to chance, so it should be treated as a lead to investigate and no more."

Check behind the last sentence (computed, beyond the mark scheme): chi-square on the 2x2 gender table gives X² = 1.10, df = 1, p = 0.29. The 11.5 point gap is not statistically significant. Note also that longer service gives more time in which to have experienced bullying, since the question covers the whole time employed.

---

## Exam reminders from Lecture 10 that apply here [L10 slides 42-45]
- Follow instructions to the letter and show all working, formulas and reasoning, even if the calculator gives the answer.
- Overriding focus on understanding and interpretation; some questions test statistical definitions.
- Module topic list for this area: Pearson, Spearman, linear regression model, t-test for coefficients, R² measure of fit, P-value of an F-test.
