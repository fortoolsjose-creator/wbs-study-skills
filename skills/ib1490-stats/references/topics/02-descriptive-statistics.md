# Topic 02: Descriptive statistics (location, spread, skew, outliers, box plots)

Sources: [L3 pre] Lecture-3-pre-lecture slides 1-21 (PDF page numbers); [T-L3p1], [T-L3p2] transcripts of Lectures 3.1 and 3.2; [Sem3] Seminar 3 (questions, solutions, xlsx); [L1] slide 31.

"Lecturer:" marks points from the transcripts. "Tutor note:" marks checks or additions made here.

Contents
1. The big rule: shape first
2. Notation
3. Mean, median, mode
4. Effect of skew and outliers
5. Range, quartiles and IQR
6. Variance and standard deviation
7. Choosing summaries
8. Box plots and outliers
9. Jelly bean case study
10. Excel
11. Seminar 3 questions with solutions

---

## 1. The big rule: shape first

Descriptive statistics describe where the middle of the data is, how spread out they are and what shape they have [L1 slide 31]. The three questions for numerical data are shape, typical value and spread [L2p2 slide 5]. **Plot the data first**, because the shape of the frequency distribution decides which summaries are appropriate [L3 pre slide 3].

| Shape | Location | Spread |
|---|---|---|
| Roughly symmetric, no serious outliers | **mean** | **standard deviation** (or variance) |
| Skewed or with outliers | **median** | **IQR** |

[L3 pre slides 5-7, 14-15]. Report a matching pair.

## 2. Notation

| Symbol | Meaning |
|---|---|
| n | number of observations in the sample |
| x_i | the i-th observation |
| Σ | "add up" (sigma) |
| x̄ | sample mean ("x bar") |
| s, s² | sample standard deviation, sample variance |
| Q1, Q2, Q3 | lower quartile, median, upper quartile |
| IQR | Q3 - Q1 |

We almost always have a **sample** and hope to use it to make educated guesses about the **population** [T-L3p1].

## 3. Measures of location (central tendency)

They describe where data values are typically located.

### 3.1 Arithmetic mean
x̄ = (Σ x_i) / n = (x_1 + x_2 + ... + x_n) / n

- Intuition: the balance point; share the total equally.
- Use when the distribution is roughly symmetric.
- Lecturer: everyone understands it, it uses **all** the data, and many later methods are built on it. Do not use it for clearly skewed data, because extreme values drag it. [T-L3p1]
- Sentence: "Employees took 62 minutes on average to complete a claim." (Value for the expense data quoted in T-L3p2.)

### 3.2 Median
The value that splits the ordered data in half.

1. Sort from smallest to largest.
2. Position = (n + 1) / 2.
3. n odd: the single middle value. n even: the position ends in .5, so average the values at positions n/2 and n/2 + 1.

Examples: n = 5, position 3, median = x_3. n = 4, position 2.5, median = (x_2 + x_3) / 2.

- Use for skewed data or outliers; can also be used for **ordinal** data (especially with many ordered categories).
- Lecturer: it is barely affected by extreme values because it depends on the middle position. Downside: fewer statistical analyses are available for it. [T-L3p1]
- Trap: forgetting to sort; reporting the position (6.5) as the median.

### 3.3 Mode
The most frequently occurring value or category.
- Useful for categorical and discrete data.
- Continuous data rarely repeat exactly, so identify a **modal class** (in a histogram, the interval with the highest frequency).
- A data set may have no mode, one, or several.
- Lecturer: not very well behaved and not used much for numerical data. [T-L3p1]

### 3.4 Lecture example (16 observations) [T-L3p1, T-L3p2]
The full data list appears only in the lecture video, which is not among the materials. What the transcripts report: n = 16; values include two 16s, two 18s, two 22s and three 24s; minimum 10; maximum 40; mean 23; mode 24.
- Median position (16 + 1) / 2 = 8.5, so average the 8th and 9th ordered values. Part 1 gives 22.5 and part 2 gives 23.5.
- Quartiles: see section 5.2.
- s = 7.54.

Tutor note: the two median values conflict and cannot be checked without the data. Part 2 also says "mean of 33", which should be 23 (the worked difference 10 - 23 = -13 confirms it). Use this example for method only.

## 4. Effect of skew and outliers [L3 pre slides 8-12, T-L3p1]

- Perfectly symmetric: mean = median. Roughly symmetric: mean ≈ median.
- **Right (positive) skew** or large outliers: the mean is pulled right, so typically mean > median.
- **Left (negative) skew** or very small outliers: the mean is pulled left, so typically mean < median.

Demonstration from the slides (five histograms of a variable "Data"):

| Histogram | Description | Mean | Median |
|---|---|---|---|
| 1 | Roughly symmetric, about 110 to 310, peak near 200 | 203.2 | 202.6 |
| 2 | Moderate right tail to 400 | 210.0 | 203.7 |
| 3 | Heavier right tail to 400 | 216.6 | 205.3 |
| 4 | A few values stretching to about 350 | 204.6 | 203.3 |
| 5 | A single extreme value far to the right (about 470) | 205.6 | 203.3 |

From histogram 1 to 3 the mean moves 13.4 while the median moves 2.7. One extreme value (5) moves the mean 2.4 and the median 0.7.

Exam sentence: "The distribution is positively skewed, so the mean is inflated by a few large values; the median is the better measure of a typical value."

Caveat: a gap between mean and median suggests skew or outliers. A small gap relative to the spread need not matter (see Sem3 Q3).

## 5. Measures of spread I: range and IQR

Spread (dispersion, variability): how much the values differ. A narrow distribution gives more certainty about a typical value than a wide one [T-L3p2].

### 5.1 Range
Range = maximum - minimum.
- Very simple, but uses only the two extremes, so it is very sensitive to outliers.
- Lecturer: it is often more informative to quote "from minimum to maximum" as the two end points. [T-L3p2] Sem3 Q1 does this too.

### 5.2 Quartiles and IQR
- Q1 (25th percentile): 25% of observations lie below it, 75% above.
- Q2: the median (50th percentile).
- Q3 (75th percentile): 75% below, 25% above.
- **IQR = Q3 - Q1**: the spread of the **middle 50%**.

**Module rule for positions** (use this one, even if your school used another):

position of the p-th percentile = (n + 1) x p / 100

so Q1 is at (n + 1)/4, the median at (n + 1)/2, Q3 at 3(n + 1)/4. For a fractional position, interpolate:

value = lower value + fraction x (upper value - lower value)

**Lecture example** (n = 16):
- Q1 position (16 + 1)/4 = 4.25. The 4th and 5th values are both 18, so Q1 = 18.
- Q3 position 3 x 17/4 = 12.75. The 12th value is 24 and the 13th is 26, so Q3 = 24 + 0.75 x (26 - 24) = 25.5.
- IQR = 25.5 - 18 = 7.5 (often written "18 to 25.5").

Lecturer: other courses or books may take 24, 26 or their average. In this module use the formula above. [T-L3p2]

- Use with the median for skewed data. It is not affected by extreme values. Slightly fiddly by hand.
- Sentence: "The middle half of lecturers spent between 15.2% and 27.6% of their week on administration."
- Traps: using position 0.25n; forgetting to sort; mixing up the position with the value.

## 6. Measures of spread II: variance and standard deviation

Variance: s² = Σ (x_i - x̄)² / (n - 1)

Standard deviation: s = √( Σ (x_i - x̄)² / (n - 1) )

**Why each step**
1. x_i - x̄ is each observation's distance from the mean.
2. Simply adding these gives zero, because negatives cancel positives.
3. Squaring removes the signs.
4. Divide by **n - 1** for a sample (your school may have used n; in this module use n - 1).
5. The square root returns to the **original units**. Variance is in squared units, which are hard to interpret, so SD is normally reported (often abbreviated SD).

Interpretation: roughly the typical ("mean") distance of observations from the mean; larger means more spread out. Lecturer: "If the average claim takes 60 minutes and the SD is 10 minutes, observations are typically about 10 minutes from the average." [T-L3p2] (Tutor note: "typical distance" is an intuition. Strictly the SD is the root of the average squared deviation, which differs from the average absolute distance.)

- Uses all the data; very widely reported.
- Affected by extreme values, so unsuitable for skewed data.

**Method by hand:** (1) compute x̄; (2) table with columns x, x - x̄, (x - x̄)²; (3) add the last column; (4) divide by n - 1; (5) square root. Check: the x - x̄ column sums to 0. Worked in full in Sem3 Q2.

### 6.1 Three assets example [T-L3p2]
Returns of assets A, B and C over eight years; all have mean 15.5 (the data and SD values are on a video slide that is not among the materials).
- B: values tightly grouped, smallest SD: least risky, since the return is more certain.
- A: values much more spread out, larger SD.
- C: largest SD, but the values sit in **two separate clusters**.

Lessons: equal means can hide very different risk; SD measures risk here; C's two clusters would be invisible without plotting, so perhaps analyse them as two groups. Always visualise first.

## 7. Choosing summaries

| Measure | Uses all data? | Affected by extremes? | Use for |
|---|---|---|---|
| Mean | yes | yes | symmetric numerical data |
| Median | middle position | hardly | skewed or outliers; ordinal |
| Mode | no | no | categorical, discrete |
| Range | only two values | very | quick sense of extent |
| SD / variance | yes | yes | with the mean |
| IQR | middle 50% | hardly | with the median |

Lecturer: choose one pair; do not report every measure. For the expense claims (mean 62, median slightly smaller, small right tail) the data are approximately symmetric, so report mean and SD. [T-L3p2]

"Which would you report and why?" answer pattern: name the shape, give the evidence (histogram or box plot, mean against median), name the pair, say what the rejected measure would do.

## 8. Box plots (box-and-whisker plots) and outliers [T-L3p2, Sem3]

**Five-number summary:** minimum, Q1, median, Q3, maximum [Sem3 Q3].

**Parts**
- Box from Q1 (bottom) to Q3 (top): the middle 50%; its height is the IQR.
- Line inside: the **median** (Q2), not the mean.
- Fences: lower = Q1 - 1.5 x IQR, upper = Q3 + 1.5 x IQR.
- Whiskers: extend from the box towards the fences. If the maximum is below the upper fence, the whisker stops at the maximum; if the minimum is above the lower fence, it stops at the minimum.
- Points beyond the fences are plotted individually as **potential outliers**.

Tutor note: statistical software ends a whisker at the most extreme observation inside the fence. When only summary figures are available the seminar places it at the fence value (Sem3 Q4). Software packages differ slightly in whisker and quartile rules.

**Reading shape** (vertical plot)
- Median central in the box, whiskers of similar length: roughly symmetric.
- Median near the bottom of the box and longer upper whisker or high outliers: positive skew.
- Median near the top and longer lower whisker or low outliers: negative skew.
- A couple of outliers beside an otherwise balanced plot: "roughly symmetric with outliers" (Sem3 Q5).

**When to use:** excellent for **comparing groups** side by side (e.g. male and female claim times, one lower and less variable than the other), easier than comparing two histograms [T-L3p2].

**Limitation:** a box plot can hide two clusters (compare asset C); check a histogram or dot plot.

**Outliers**: unusual values, possibly errors, possibly genuine [T-L2p1]. Investigate them; do not delete them just for being unusual (tutor note). They move the mean, SD and range much more than the median and IQR.

## 9. Jelly bean case study: wisdom of the crowd [L3 pre slides 16-21]

"How many jelly beans are in this jar?" Sir Francis Galton in 1907 collected guesses of the weight of an ox at a market and found the crowd fairly close to the truth. Data here were collected by James Grime and David Spiegelhalter (adopted from The Art of Statistics).

**How should the crowd's opinion be summarised?** Contenders: mean, median, mode.

Figure: (a) a horizontal box plot with a very narrow box near the low end and a long string of outliers up to about 31,000; (b) a histogram strongly skewed to the right, most guesses between about 500 and 3,000, with a small spike at 10,000 (people like round big numbers?). The mean will be affected by the outliers and skew.

**How knowledgeable is the crowd, i.e. how good is a random member's guess?** Contenders: range, SD, IQR.
- Range: 219 to 31,337
- SD: 2,422
- IQR: 1,109 to 2,599 (width 1,490)

Range and SD are affected by the skew; the IQR is the more appropriate measure of spread.

Exam sentence: "Guesses were strongly positively skewed, so I summarise them with the median and IQR: the middle half of guesses lay between 1,109 and 2,599 beans."

## 10. Excel for descriptive statistics [Sem3 Q3]

The seminar asks for mean, range, median, IQR, mode, variance, SD, a five-number summary and a box plot in Excel.

Tutor note (standard Excel functions; data in A2:A201):

| Statistic | Formula |
|---|---|
| Mean | `=AVERAGE(A2:A201)` |
| Median | `=MEDIAN(A2:A201)` |
| Mode | `=MODE.SNGL(A2:A201)` |
| Range | `=MAX(A2:A201)-MIN(A2:A201)` |
| Q1, Q3 | `=QUARTILE.EXC(A2:A201,1)`, `=QUARTILE.EXC(A2:A201,3)` |
| IQR | Q3 cell minus Q1 cell |
| Sample variance | `=VAR.S(A2:A201)` |
| Sample SD | `=STDEV.S(A2:A201)` |
| Box plot | select data, Insert > Statistic chart > Box and Whisker |

`QUARTILE.EXC` uses the module's (n + 1)p position rule. `QUARTILE` / `QUARTILE.INC` use a different rule and can disagree with hand answers (for Sem3 Q1 they give 15.6 and 26.075 instead of 15.2 and 27.625). Use `VAR.S` / `STDEV.S` (divide by n - 1), not the `.P` versions.

---

## 11. Seminar 3 questions

### Q1: administrative time of 12 lecturers
Percentage of the week spent on administrative tasks:

15.8, 17.3, 28.4, 18.2, 15.0, 24.7, 13.1, 10.2, 29.3, 34.7, 16.9, 25.3

By hand: (a) sample median; (b) sample mean; (c) range; (d) interquartile range.

#### Solution
Ordered: 10.2, 13.1, 15.0, 15.8, 16.9, 17.3, 18.2, 24.7, 25.3, 28.4, 29.3, 34.7 (n = 12).

(a) Position (12 + 1)/2 = 6.5. Median = (17.3 + 18.2)/2 = **17.75%**.

(b) Σx = 248.9. x̄ = 248.9 / 12 = **20.74%** (2 dp).

(c) Range = 34.7 - 10.2 = **24.5** percentage points; often more insightful as "10.2 to 34.7".

(d) Q1 position (13)(0.25) = 3.25: Q1 = 15.0 + 0.25 x (15.8 - 15.0) = **15.2**.
Q3 position (13)(0.75) = 9.75: Q3 = 25.3 + 0.75 x (28.4 - 25.3) = **27.625**.
IQR = 27.625 - 15.2 = **12.425** (or stated as 15.2 to 27.625).

All values verified.

Tutor note: interpretation, "A typical (median) lecturer spent about 18% of the week on administration, and the middle half spent between 15% and 28%." Mean (20.7) above median (17.75) points to some positive skew, so median and IQR are the safer pair. Outlier check: fences -3.4 and 46.3, so none.

### Q2: variance and standard deviation
Sample: 4, 1, -1, 0, 6, 11.

#### Solution
x̄ = (4 + 1 - 1 + 0 + 6 + 11)/6 = 21/6 = 3.5

| x | x - x̄ | (x - x̄)² |
|---|---|---|
| 4 | 0.5 | 0.25 |
| 1 | -2.5 | 6.25 |
| -1 | -4.5 | 20.25 |
| 0 | -3.5 | 12.25 |
| 6 | 2.5 | 6.25 |
| 11 | 7.5 | 56.25 |
| Total | 0 | 101.50 |

s² = 101.5 / (6 - 1) = **20.3**. s = √20.3 = **4.5** (4.506). Verified.

### Q3: respiratory rates in Excel (n = 200)
Data as value (count): 4(1), 8(3), 9(1), 10(2), 12(7), 14(10), 15(2), 16(23), 17(4), 18(21), 19(1), 20(38), 22(18), 24(23), 25(4), 26(7), 27(3), 28(9), 30(6), 31(1), 32(4), 34(3), 35(2), 36(1), 40(5), 45(1). Units: breaths per minute.

a. Calculate mean, range, median, IQR, mode, variance, SD.
b. Which statistics would you choose for location and dispersion, and why?
c. Write a five-number summary, create a box plot and comment on shape.

#### Solution
a. Mean **21.295**; range **41** (4 to 45); median **20**; IQR **7** (17 to 24); mode **20**; variance **43.98**; SD **6.63**. All verified.

b. Official answer: the mean is slightly above the median, suggesting inflation by positive skew or one or two outliers, but the difference is not enough to cause concern. The range against the IQR also hints at slight positive skew, not serious. Report **mean and SD**; other statistics (such as the range) can be added if they help the reader.

c.

| Min | Q1 | Median | Q3 | Max |
|---|---|---|---|---|
| 4 | 17 | 20 | 24 | 45 |

The box plot shows a hint of positive skew, with a longer tail at the top, but the distribution is not far from symmetric.

Tutor note: with the 1.5 x IQR rule the fences are 17 - 10.5 = 6.5 and 24 + 10.5 = 34.5. So 10 observations are potential outliers: 4, 35 (twice), 36, 40 (five times), 45. Whiskers reach 8 and 34. The official answer does not list them; mention them in an exam. Skewness is visible on the high side, and a case for median 20 with IQR 17 to 24 can also be argued if you justify it.

### Q4: exam results over five years
A core module taught to separate cohorts; content essentially unchanged, teaching method updated in 2016. Marks are percentages.

Table 1

| Year | n | Mean | SD |
|---|---|---|---|
| 2014 | 469 | 62.2 | 16.1 |
| 2015 | 429 | 69.2 | 15.9 |
| 2016 | 544 | 63.3 | 14.3 |
| 2017 | 581 | 59.2 | 17.4 |
| 2018 | 550 | 62.0 | 14.3 |

Table 2

| Year | Min | Q1 | Median | Q3 | Max |
|---|---|---|---|---|---|
| 2014 | 18 | 54 | 65 | 75 | 94 |
| 2015 | 4 | 60 | 72 | 81 | 97 |
| 2016 | 11 | 56 | 66 | 75 | 90 |
| 2017 | 2 | 44 | 60 | 72 | 94 |
| 2018 | 14.5 | 52 | 64 | 73 | 91 |

a. Which table is most informative and why? Is there value in combining them? Pros and cons.
b. Using Table 2, sketch box plots for 2016, 2017 and 2018 side by side. (Lower whisker positions must be estimated.)
c. Presenting to senior members of the department, summarise performance over the five years in a couple of sentences.
d. A colleague says the results show the teaching differs slightly from year to year. Explain why this is misguided.

#### Solution
**(a)**
- On the face of it Table 2 is more informative, giving more statistics. It has a serious omission: no cohort sizes. A table should show sample size where possible so readers can judge reliability.
- In every year the mean is below the median, suggesting negative skew, so the Table 2 statistics are preferable. This makes sense: most students do fairly well and a few struggle each year.
- If combining, definitely add n to Table 2.
- People tend not to report two measures of average and spread because it confuses general readers. Here adding the means could help show how shape differs by year: 2017 is still slightly negatively skewed, more spread out than other years, with mean and median close together.
- Do not report both SD and IQR; choose one. Here the IQR, because of the skew.

**(b)** Steps:
1. Draw lines at Q1, median and Q3.
2. Compute Q3 + 1.5 x IQR. In all cases it exceeds the maximum, so the upper whisker goes to the maximum.
3. Compute Q1 - 1.5 x IQR. Without individual data, put the lower whisker at this value (for 2017 it equals the minimum).
4. Mark the minimum with a circle in each cohort except 2017.

| Year | IQR | Lower fence | Upper fence | Lower whisker | Upper whisker | Point |
|---|---|---|---|---|---|---|
| 2016 | 19 | 27.5 | 103.5 | 27.5 | 90 | 11 |
| 2017 | 28 | 2 | 114 | 2 | 94 | none |
| 2018 | 21 | 20.5 | 104.5 | 20.5 | 91 | 14.5 |

For completeness: 2014 IQR 21, fences 22.5 and 106.5; 2015 IQR 21, fences 28.5 and 112.5.

Picture: the 2017 box is the tallest and lowest, with a very long lower whisker to 2; 2016 and 2018 are tighter and similar.

**(c)** Points from the official solution:
- Every year some students excel (marks in the 90s) and others really struggle.
- Judged by IQR, variability looks higher in 2017 than in 2016 and 2018.
- 2015 performed particularly well (median 72%).
- 2014, 2016 and 2018 are very similar (medians 65%, 66%, 64%).
- Overall performance is not too dissimilar year on year, despite some variability.

Model sentence pair: "Performance was broadly stable, with median marks between 60% and 66% in four of the five years; 2015 stood out with a median of 72%. 2017 was the weakest and most variable cohort (median 60%, middle half 44% to 72%, n = 581), and every year contained both very high and very low marks."

Tutor note: the official solution says 2016 and 2018 are "grouped together as they had the same teaching method". The question says the method was updated in 2016, which would put 2017 under the same method too. Do not attribute the 2017 difference to teaching.

**(d)** Misguided because:
- Some year-to-year variation is expected even with unchanged teaching, because different people take the assessment.
- Many other factors may differ between cohorts: gender mix, ethnic mix, engagement and attendance, prior relevant training, age, degree programme. For example, a cohort with more previously trained students might score higher.
- Be extremely careful about claims of cause and effect.

### Q5: salary box plot
Simon, a junior analyst, explores salary per annum (£000s) for a random sample of 150 employees.
**Figure 1.1** (vertical box plot, axis about 30 to 100): lower whisker about 34, box from about 45 (arrow C) to about 54.5 (arrow A), line inside at about 50 (arrow B), upper whisker about 63, and two separate stars at about 93 and 96.

a. What type of variable is salary?
b. Name and briefly define A, B and C.
c. Describe the shape of the distribution, justifying your answer.

#### Solution
**(a)** Numerical, **continuous** (measurable to any accuracy); since it is usually recorded discretely it could be regarded as discrete.

**(b)**
- A = upper quartile: 75% of observations below it, 25% above.
- B = median: the middle of the ranked data, 50% below and 50% above.
- C = lower quartile: 25% below, 75% above.

**(c)** Roughly symmetric with two high outliers; no evidence of skew. This is clearest if you cover the two extreme values and look at what remains: the median is near the middle of the box and the whiskers are similar in length.

Tutor notes
- The official wording also calls A "the middle point between the median and the largest observation" (and C similarly). That means the middle by rank (count of observations), not the halfway value.
- Check: IQR ≈ 9.5, upper fence ≈ 54.5 + 14.25 ≈ 69, so values in the 90s are outliers.
- Given the outliers, median and IQR are the safer summaries of salary; the mean would be pulled upwards.

---

## 12. Quick traps checklist
- Sort before finding the median or quartiles.
- (n + 1)p gives a **position**; then read or interpolate the value.
- Divide by n - 1; take the square root for SD; state units (variance has squared units).
- The line in a box plot is the median.
- Whiskers do not always reach the minimum and maximum.
- Positive skew = long tail to the right = mean typically above median.
- Quote n alongside any summary.
- A difference between groups in descriptive statistics does not by itself show cause, or even that the difference is more than sampling variation (tutor note).
