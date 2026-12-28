# Topic 01: Data types, data presentation and graphs

Sources: [L1] L1-Introduction; [L2p1] L2 Visualising data part 1; [L2p2] L2 part 2; [W2] Lecture-2-week-2 (live lecture); [Sem1] Seminar 1 slides, xlsx and Excel exercises; [Sem2] Seminar 2 (questions, slides, solutions, xlsx); [T-L2p1], [T-L2p2] lecture transcripts. Slide numbers are PDF page numbers.

"Lecturer:" marks points taken from the transcripts. "Tutor note:" marks commentary or checks added here. Tutor notes are not part of the module slides.

Companion file: `02-descriptive-statistics.md` (location, spread, skew, outliers, box plots).

Contents
1. What statistics is for (PPDAC, uncertainty, Shipman)
2. Variables and data types
3. Frequencies, proportions, percentages
4. Contingency tables and row or column percentages
5. Simpson's paradox
6. Charts for categorical data
7. Histograms
8. Distribution shapes
9. Scatter plots and time series plots
10. Linear and log scales
11. Good and bad graphs
12. Excel skills
13. Seminar questions with solutions (Seminar 1 and Seminar 2)

---

## 1. What statistics is for

### 1.1 Definition and purpose [L1 slides 10-14]
Statistics is **using data to find answers and evidence**.

Examples from the slide: "Is bacon really killing me?" (what is the probability of getting cancer if I eat bacon every day?); "Is this a good salary?" (how does it compare with the UK average?); which marketing strategy better promotes a new smartphone (how much profit does each bring?); is the flipped classroom more engaging (is the average satisfaction score higher than for the traditional classroom?).

You are both a **consumer** of statistics (news, adverts, social media, academic papers) and a **producer** of them (adverts, financial reports, accounting information). Understanding statistics helps you make your life better (correct decisions about what to buy, where to live and work), avoid making it worse (avoid being a victim of information manipulation), and make others' lives better (decisions that save lives and bring justice).

### 1.2 Statistics deals with uncertainty [L1 slides 14-20]
"Statistics deals with uncertainty, not facts. It can provide evidence and suggest a conclusion with some level of confidence."

**Example: the suspicious doctor.** A doctor seems to sign too many death certificates.
- Figure [L1 slide 15]: a time series of death certificates per year. The suspicious GP's line is very jagged, usually well above the line for other GPs, and in the later years climbs above 30 while other GPs fall to very few.
- Should we go to the police yet? No: we need more evidence. A different pattern does not show he is a killer, since there may be other reasons [slide 16].
- Further evidence [slide 19]: time of death. The suspicious GP's patients show a sharp peak in the early afternoon (about 14% of deaths around 14:00), while other GPs stay fairly flat (a few per cent each hour).
- With two independent pieces of evidence it is probably time to go to the police [slide 20].

**Harold Shipman** [L1 slides 21-26]. The data are real. Between 1975 and 1998 he gave lethal doses of opiates to at least 215 people. He was caught because the daughter of his last victim raised the alarm when a new will appeared leaving everything to him.
- Slide 22: scatter of victim age against year of death, points distinguished by gender, with a histogram along each axis. Victims are mostly elderly and cluster in the 1990s.
- Slides 23-26: cumulative number of certificates signed by Shipman minus those of other GPs, 1978 to 1998. The line starts near zero and climbs to over 100. A statistical threshold ("the excess is too high") is crossed in 1984, so statistics could have caught him then.

Transferable point: a raw difference needs a benchmark (other GPs) and a rule for how large is "too large". An unusual pattern is evidence and needs further investigation before it proves a cause.

### 1.3 PPDAC cycle [L1 slides 28-34]

| Step | Questions and activities |
|---|---|
| **Problem** | What question are we trying to answer? |
| **Plan** | What information do we need? How can we measure it? |
| **Data** | Collection, management, cleaning |
| **Analysis** | Construct tables and figures, look for patterns, generate hypotheses |
| **Conclusion** | Interpretation, conclusions, communication |

The cycle then returns to Problem. **Danger at every step** [slide 29]: as a consumer, question whether the producer made errors or consciously manipulated the data at any step; as a producer, make sure you did neither, so that your case is solid.

The module concentrates on Data (sampling), Analysis and Conclusion (many exercises ask for a conclusion). Problem and Plan get less time but should be kept in mind.

### 1.4 Two types of statistics [L1 slide 31]
- **Descriptive statistics** describe the data: where the middle is, how spread out it is, what shape it has. (Labelled "easy".)
- **Inferential statistics** draw conclusions about things we do not know directly and test ideas: how likely is it that two data sets are the same? Does A correlate with B? Does A cause B? (Labelled "harder".)

### 1.5 The exam [L1 slide 7, Sem1 slide 4]
The 2-hour open book exam (80%) tests basic statistics knowledge, application of statistical techniques to data, and the ability to understand and interpret statistical results and information.

A figure shown in Lecture 1 [L1 slide 8], "Class test results by engagement", is useful reading practice:

Values below are read from the box plot and are approximate.

| Online engagement | n | min | Q1 | median | Q3 | max | Notes |
|---|---|---|---|---|---|---|---|
| < 50% | 344 | 0 | 33 | 50 | 67 | 92 | |
| 50% to 69% | 237 | 15 | 51 | 67 | 80 | 100 | |
| 70% or more | 24 | 40 (lower whisker) | 61 | 75 | 83 | 100 | one outlier about 4 |

Interpretation: students with higher online engagement tended to score higher (median about 50%, 67%, 75%). Tutor note on over-claiming: this shows an association. It does not show that engagement causes higher marks (motivation or prior knowledge could drive both), and the top group is small (n = 24).

---

## 2. Variables and data types

### 2.1 Why tables and graphs [L2p1 slides 3-4]
- **Explore:** start understanding the data; find unusual observations and errors (potential outliers); see trends and patterns.
- **Present:** aid decision making; communicate outcomes simply and meaningfully to clients, customers, boards, directors.

Lecturer: visualise first, because until you understand the data you cannot choose the analysis. Visualise again at the end to support decisions and communicate findings. [T-L2p1]

### 2.2 Variable and subject [L2p1 slide 5]
- **Variable:** a characteristic recorded about a sample of subjects, e.g. income, profit, hours worked, age, number of defects. It is called a variable because values vary from subject to subject.
- **Subject:** the thing measured, e.g. a person or a business.

### 2.3 Classification [L2p1 slide 6]

```
Variable
|-- Numerical (quantitative)
|     |-- Continuous
|     |-- Discrete
|-- Categorical (qualitative)
      |-- 2 categories: Binary
      |-- More than 2 categories:
            |-- Nominal (no order)
            |-- Ordinal (meaningful order)
```

| Type | Meaning | Slide examples |
|---|---|---|
| Continuous | Can take any value in a range, no gaps (measured) | profit, income, cost, length, temperature |
| Discrete | Counts, separate values | family size, daily phone calls, visitors, machine failures, heart beats per minute |
| Binary | Exactly two categories | male/female, alive/dead, success/fail, yes/no, profit/loss |
| Nominal | Three or more unordered categories | job sector, marital status, type of residence, ethnicity |
| Ordinal | Three or more ordered categories | agreement on a 5-point scale, productivity (low, medium, high) |

Lecturer: a continuous variable such as height can be 163.25 cm with any number of decimals; discrete counts have no decimals. Numbers used as codes (Female = 0, Male = 1) are labels only, so never average them or treat them as quantities. [T-L2p1]

**Why it matters** [slide 7]: the data type determines how you correctly **present**, **summarise** and **analyse** the data.

### 2.4 It is not always obvious [L2p1 slides 9-13]
"How old were you when you received your first bank card?"
- In theory age can be given to any accuracy, so it is **continuous**.
- In practice people state whole years, so we would get **discrete** data.
- If the options are "under 12, 12-14, 15-17, 18+", the data are **categorical** and, because the categories are ordered, **ordinal**.

So the type depends on how the question is framed and how data are collected.

Lecturer: treating continuous data as discrete (or the reverse) usually does not matter much, because the methods for numerical data are the same. [T-L2p1]

Common traps
- A numeric code does not make a variable numerical.
- Money is continuous in principle although recorded to the penny. The seminar accepts "continuous" or "discrete" for costs and bills if you explain why [Sem2 Q1].
- Grouping a numerical variable into bands turns it into ordinal data and loses detail.

---

## 3. Frequencies, proportions, percentages [L2p1 slides 15-23]

**Data set:** Higher Education Statistics Agency (HESA), 238,235 rows, variables Gender and degree Classification. Coding on the slide: Female = 0, Male = 1; First = 1, Upper second (2:1) = 2, Lower second (2:2) = 3, Third/pass = 4. (Tutor note: the audio transcript states the gender codes inconsistently; follow the slide.)

- **Frequency:** the number (count) in a category.
- **Proportion** (relative frequency) = f / n, where f is the category frequency and n the total sample size. It lies between 0 and 1.
- **Percentage** = 100 x f / n.

Why use them: raw counts depend on group size; proportions put groups on a common scale.

**Worked example**

| Gender | Frequency | Proportion | Percentage (%) |
|---|---|---|---|
| Female | 135,505 | 135,505 / 238,235 = 0.57 | 57 |
| Male | 102,730 | 102,730 / 238,235 = 0.43 | 43 |
| Total | 238,235 | 1.00 | 100 |

In a sentence: "Of the 238,235 graduates in the data, 57% (135,505) were female."

Tutor note (critique of the slide's wording): the slide asks "Are men or women more likely to obtain a degree?". This data set contains only people who obtained a degree, so it shows that more degree holders are women. It cannot give each gender's chance of obtaining a degree, which would need the numbers of men and women who could have obtained one.

**Caution (slide 22):** whenever you state percentages you **must** also give the corresponding frequency.

Lecturer: "75% of students are female" sounds dramatic, but it may be 3 out of 4. Always check the sample size; news sources often print it very small or omit it. [T-L2p1]

**Tips for showing percentages** [slide 23]
- Show numbers as well as percentages, or at least the total sample size.
- Arrange ordinal categories in order, so that any relationship is visible.
- Do not show too many decimal places:
  - same precision for all percentages in a table;
  - higher precision for smaller numbers (0.426% compared with 80.1%);
  - lower precision for small samples (4 out of 7 is 57%, not 57.143%).

---

## 4. Contingency tables (cross-tabulations)

### 4.1 What it is [L2p1 slides 24-29]
A table of joint counts for two categorical variables. Use it to ask whether the two are related. Also called cross-tab.

| Gender | 1st | 2:1 | 2:2 | 3rd | Total |
|---|---|---|---|---|---|
| Female | 18,525 | 72,545 | 37,710 | 6,725 | 135,505 |
| Male | 15,320 | 48,640 | 31,225 | 7,545 | 102,730 |
| Total | 33,845 | 121,185 | 68,935 | 14,270 | 238,235 |

Question 2 on the slides: "Do men and women differ in their degree performance?" Raw counts mislead because there are more women overall.

### 4.2 Row and column percentages
- **Row percentage** = 100 x cell / row total. Gives the breakdown of classifications **within each gender**.
- **Column percentage** = 100 x cell / column total. Gives the breakdown of genders **within each classification**.

Female 1st, row: 18,525 / 135,505 x 100 = **13.7%** ("13.7% of females achieved a 1st").
Female 1st, column: 18,525 / 33,845 x 100 = **54.7%** ("of those who obtained a 1st, 54.7% were female").

Full row percentages (computed):

| | 1st | 2:1 | 2:2 | 3rd |
|---|---|---|---|---|
| Female | 13.7 | 53.5 | 27.8 | 5.0 |
| Male | 14.9 | 47.4 | 30.4 | 7.3 |

Full column percentages for females (computed): 54.7, 59.9, 54.7, 47.1 (overall 56.9% female).

**Model answer to Question 2:** "Yes, the pattern differs a little. A slightly higher percentage of men than women obtained a first (14.9% of 102,730 men against 13.7% of 135,505 women), but women were more likely to obtain a 2:1 (53.5% against 47.4%) and less likely to obtain a 2:2 (27.8% against 30.4%) or a third (5.0% against 7.3%). Taking firsts and 2:1s together, 67.2% of women and 62.3% of men achieved one."

Lecturer: looking at firsts alone, men did better. For this question row percentages help and column percentages do not, because 54.7% female among firsts mostly reflects that about 57% of all graduates are female. Which to use depends on the question; if unsure, calculate both and see which answers it. [T-L2p1] (Tutor note: the transcript's spoken figures "0.7%" and "0.2%" are transcription errors for 13.7% and 14.9%.)

**Rule of thumb:** take percentages within the groups you want to compare.

### 4.3 Second example [W2 slides 6-7]: IQ and job performance

| IQ | Below required standard | Achieves required standard | Exceeds required standard | Total |
|---|---|---|---|---|
| Average | 32 (20.9%) | 61 (39.9%) | 60 (39.2%) | 153 (100%) |
| Superior | 37 (21.5%) | 56 (32.6%) | 79 (45.9%) | 172 (100%) |
| Total | 69 (21.2%) | 117 (36.0%) | 139 (42.8%) | 325 (100%) |

The percentages are row percentages (all verified). Reading: "45.9% of the 172 superior-IQ staff exceeded the standard, compared with 39.2% of the 153 average-IQ staff, while the percentages below standard were similar (21.5% and 20.9%)."

---

## 5. Simpson's paradox [W2 slides 16-23]

**Definition:** a trend that appears within groups disappears or reverses when the group data are combined. First described by Edward H. Simpson in 1951.

**Question:** is it harder to get into Cambridge if you are a woman? (1996 data)

| | Accepted | Applied | % |
|---|---|---|---|
| Women | 274 | 1,184 | 23% (23.1) |
| Men | 584 | 2,470 | 24% (23.6) |
| Total | 858 | 3,654 | 23.5% |

The overall acceptance rate is higher for men. The slide asks: gender discrimination?

Broken down by subject:

| Subject | Women accepted / applied | % | Men accepted / applied | % |
|---|---|---|---|---|
| Computer Science | 7 / 26 | 26.9 | 58 / 228 | 25.4 |
| Economics | 63 / 240 | 26.3 | 112 / 512 | 21.9 |
| Engineering | 52 / 164 | 31.7 | 252 / 972 | 25.9 |
| Medicine | 99 / 416 | 23.8 | 140 / 578 | 24.2 |
| Veterinary Science | 53 / 338 | 15.7 | 22 / 180 | 12.2 |

**Explanation** [slides 21-23]: the groups applied to different subjects.

| Subject | % of women's applications | % of men's applications |
|---|---|---|
| Computer Science | 2.2 | 9.2 (slide prints 10) |
| Economics | 20.3 | 20.7 |
| Engineering | 13.9 | 39.4 |
| Medicine | 35.1 | 23.4 |
| Veterinary Science | 28.5 | 7.3 |

Veterinary Science is the competitive subject (lowest acceptance rates). About 29% of women applied to it and 7% of men; about 71% of women and 93% of men applied to the other, less competitive subjects. Medicine was popular among women, Engineering among men. Men applied more to less competitive programmes, so the combined picture ends up more balanced (in fact slightly favouring men).

The slide on the paradox [slide 20] summarises: the departments "actually preferred women", while men were "slightly preferred overall". Tutor note: acceptance rates alone do not show anyone's preference, since applicant quality is not given.

**Why it works:** an overall rate is a weighted average of subject rates, with weights equal to the share of applications to each subject. Different weights can reverse the comparison. The lurking variable here is subject.

**Tutor note: discrepancies with the slides**
- Slide 19 says acceptance rates for women are higher "in EVERY subject" and marks Medicine as 24% against 24%. The exact figures are 23.8% for women and 24.2% for men, so men are slightly higher in Medicine. Women are higher in four of the five subjects and essentially level in Medicine. State it that way in an exam.
- Slide 21 gives 1,182 women applicants; the subject figures and slide 16 sum to 1,184.

**Interpretation sentence:** "Although men had a slightly higher acceptance rate overall (23.6% against 23.1%), women did as well or better within almost every subject; the overall gap arises because women more often applied to the hardest subject to enter."

**Trap:** an aggregate table can support a claim of discrimination that the detailed table does not. Ask what third variable differs between the groups.

---

## 6. Charts for categorical data [L2p1 slides 30-38]

| Chart | What it shows | Use when | Avoid when |
|---|---|---|---|
| Bar chart | One bar per category, height = frequency (or %) , gaps between bars | Comparing category sizes | Data are numerical and continuous (use a histogram) |
| Component (stacked) bar | Groups stacked within each category | Totals matter, with their make-up | You need to compare the upper segments precisely |
| Multiple (grouped) bar | Groups side by side within each category | Comparing groups | Very many groups or categories |
| Pareto diagram | Bars in descending order plus cumulative % line | Identifying the few biggest causes (quality control) | Categories have a natural order you must keep |
| Pie chart | Slice angle proportional to share | A quick impression with very few categories | Many categories, similar shares, fine detail |

### 6.1 Bar charts [slides 30-32]
- Figure 1: females only (n = 135,505). Frequencies in thousands: 1st about 19, 2:1 about 73, 2:2 about 38, 3rd about 7.
- Figure 2, component bar chart: the same four classes with female (lower, red) and male (upper, blue) stacked; totals about 34, 121, 69, 14 thousand.
- Figure 3, multiple bar chart: female and male bars side by side for each class.

Lecturer: the multiple bar chart is preferable for comparison, and would be better still showing proportions or percentages, since the groups differ in size. Bar charts are for categorical data and have gaps; histograms are for numerical data and have none. Do not mix them up. Titles with sample sizes belong on tables as well as figures. [T-L2p1]

### 6.2 Pareto diagram [slides 33-36]
A bar chart with categories in **descending order of frequency** and a **cumulative percentage polygon** on a second axis. It separates the "vital few" (the slide prints "vital view") from the "trivial many". Also known as the **80/20 rule**: approximately 80% of effects come from 20% of causes.

**Worked example:** 400 customer complaints to a clothing store. Original frequencies: clothing faded 23, poor store layout 45, limited range 30, sales representative rude 196, clothing shrank 20, poor lighting 86.

Method: sort from largest to smallest, accumulate, divide each running total by 400.

| Complaint | f | % | Cumulative f | Cumulative % |
|---|---|---|---|---|
| Sales rep rude | 196 | 49.0 | 196 | 49.0 |
| Poor lighting | 86 | 21.5 | 282 | 70.5 |
| Poor layout | 45 | 11.25 | 327 | 81.75 |
| Limited range | 30 | 7.5 | 357 | 89.25 |
| Clothing faded | 23 | 5.75 | 380 | 95.0 |
| Clothing shrank | 20 | 5.0 | 400 | 100.0 |

A line at 80% on the diagram is crossed at about the third category. **Interpretation:** "Three complaint types (rude sales staff, poor lighting and poor layout) account for 82% of the 400 complaints, so the store should tackle these first."

Lecturer: here it is 3 causes out of 6, which is 50% of causes, so the 80/20 rule is only approximate. Its value is telling you what to focus on first. [T-L2p1]

Trap: "80/20" is a heuristic. Do not claim it holds exactly in your data.

### 6.3 Pie charts [slides 37-38]
Each piece represents one category. Gives a quick overall impression but is poor for finer detail, easily becomes cluttered and is **generally not recommended**. You must still be able to read them.

Example: "Public sector spending 2026-27" (HM Treasury, Budget 2025, Chart D.2), in £ billion: social protection 400, health 294, education 145, debt interest 135, defence 90, transport 69, public order and safety 62, other 60, industry, agriculture and employment 56, personal social services 54, housing and environment 51 (total 1,416; social protection is 28%, health 21%). Eleven slices in similar shades with crowded labels.

Lecturer: the small slices make the labels messy and several colours are barely distinguishable. [T-L2p1]

### 6.4 BBC example [W2 slides 9-10]
"Change in proportion of public services budget spent on health": two pies, NHS 11.2% in 1955-56 and 29.7% in 2015-16. The lecture then recolours the second pie as Pac-Man ("YUM!"), a joke about how the graphic looks; the slide list says pie charts are for "if you really must" [W2 slide 8].
Tutor note: the message is one comparison of two numbers, which a sentence or two bars would show more directly. A share of a budget also says nothing about the budget's total size.

---

## 7. Histograms [L2p2 slides 4-21]

### 7.1 Three questions for numerical data [slides 5-7]
1. What is the **shape**? (this topic)
2. What is a typical or **average** value? (topic 02)
3. How **spread** out are the values? (topic 02)

Lecturer: answer the shape question first, because it decides how to answer the other two. [T-L2p2]

Motivating data [slide 4]: completion times (minutes) for expense claims, 56 of the 300 values shown; even these are hard to interpret.

```
91 67 76 35 58 69 96
72 59 64 75 49 74 76
74 91 66 50 81 21 73
59 99 55 59 55 71 81
90 57 45 38 59 50 90
85 92 43 64 59 60 58
42 45 59 84 35 48 82
71 73 76 34 52 66 75
```

### 7.2 Definition and features [slide 10]
- Displays numerical data.
- **No gaps** between bars.
- Shows the shape of the **frequency distribution**: how often each data value occurs in the sample.
- The **area** of each bar is proportional to (or equal to) frequency.

### 7.3 Construction [slides 12-14]
Group the raw data into intervals (classes, bins), count each, draw bars.

| Time (mins) | Frequency |
|---|---|
| 0-19 | 7 |
| 20-39 | 25 |
| 40-59 | 115 |
| 60-79 | 110 |
| 80-99 | 28 |
| 100-119 | 11 |
| 120-139 | 2 |
| 140-159 | 1 |
| 160-179 | 1 |
| Total | 300 |

**What can you deduce?** [slide 9] "The distribution of completion times is roughly symmetric around about an hour, with a slight tail to the right. Most employees take 40 to 79 minutes (225 of 300, 75%); a very few take over two hours."

Lecturer: the ranges "0-19, 20-39" treat time as discrete; for continuous time write "0 to under 20, 20 to under 40". Counting can be done by hand or with Excel functions. The long right values may be outliers. (The audio says "400 observations"; the table totals 300.) [T-L2p2]

### 7.4 How many intervals, how wide [slides 15-21]
- How many classes? How wide? Equal widths or not?
- Statistical packages (SPSS, Stata, Minitab, R, SAS) use equal widths by default.
- **Excel is not a good tool for drawing histograms** (slide 16; textbook pp. 42-43 is cited).

Lecturer: the choice is somewhat subjective and depends on sample size: more data can support more intervals. Equal widths are recommended. Try several; keep enough detail to show the shape without too much noise. Changing the bins does not change the underlying shape. [T-L2p2]

**Example** [slides 17-21]: 200 purchase values (£) at a retailer, drawn with widths 3, 5 and 8.
- Width 3: detailed and jagged, main peak around 18-21, a second bump around 24-27, roughly symmetric with a tail to about 47.
- Width 5: peak in 20-25 (79), then 15-20 (50); clear overall shape. Lecturer's preferred choice.
- Width 8: peak in 16-24 (about 105), least detail.

Tutor note: these three plots are the respiratory rate data from Seminar 2 relabelled as purchase values (the old axis text "Respiratory rate (breaths per minute)" still sits under the new label in the slide file). The teaching point is unaffected.

### 7.5 Unequal widths: frequency density [slide 15, Sem2 Q5]
If widths differ, the **area** (not the height) must be proportional to frequency.

**Frequency density = frequency / class width**

Then area = width x density = width x (f / width) = f, and the total area equals n.

Why: a wide class collects more observations simply because it is wide. Plotting raw frequency makes it look far more important than it is. Full worked example in Sem2 Q5 below.

Another histogram shown [W2 slide 13]: Injury Severity Score. Strongly **positively skewed**: most scores between 0 and 20 (tallest bar about 99 near 9 to 14), a smaller cluster around 25 to 30, and one isolated value near 75 to 80 (a potential outlier).

---

## 8. Distribution shapes [L2p2 slide 22, W2 slide 12]

| Shape | Picture | Also called | Lecturer's examples |
|---|---|---|---|
| Symmetric | Single central peak, matching tails | | height, weight |
| Uniform | Flat: all values equally frequent | | rarely used |
| Positively skewed | Peak on the left, long tail to the **right** | right skewed | annual salary: a few earn far more than most |
| Negatively skewed | Peak on the right, long tail to the **left** | left skewed | retirement age: most in their 60s, some much earlier |

**Skew is named after the direction of the long tail.** The trap is to name it after the side where the peak is.

Lecturer: you hardly ever see perfect symmetry; "roughly symmetric" is what matters. Symmetric is the shape used most in this module. [T-L2p2, T-L3p1]

---

## 9. Scatter plots and time series plots

### 9.1 Scatter plot [L2p2 slides 23-25, W2 slide 15]
Also called scatter diagram or scattergram. Shows the relationship between **two numerical variables**, one on each axis.

Example: a school uniform manufacturer records height (cm) and weight (kg) of 200 pupils aged 11-15. The points run upward from about (125 cm, 21 kg) to (172 cm, 82 kg): a **positive** relationship, taller pupils tend to be heavier. The spread of weights widens as height increases. A few points sit away from the rest (potential outliers).

Lecturer: a straight line could be drawn through the points; formal methods come later in the module. Comment on direction, spread and unusual points. [T-L2p2]

W2 slide 15: respiratory rate (breaths per minute) against heart rate (beats per minute). A wide cloud with at most a weak positive tendency, and horizontal bands because respiratory rates are recorded mostly as even numbers.

Trap: a relationship in a scatter plot does not by itself show that one variable causes the other [see L1 slide 31: correlation and causation are separate questions].

### 9.2 Time series plot [L2p2 slides 26-27, W2 slide 14]
A line chart of a variable over time: time on the horizontal axis, the variable on the vertical axis. It shows fluctuations and patterns.

Example: monthly sales (litres) of a brand of wine over 36 months. Sales rise from roughly 100-250 litres in the first year to roughly 400-700 in the third, an upward and somewhat curved trend with growing swings and recurring spikes (about months 11, 22, 34).

Lecturer: the spikes are probably just before the year end, perhaps Christmas buying. [T-L2p2] The module does not dwell on time series; they are covered in term 2 Business Analytics [W2 slide 14].

---

## 10. Linear and log scales [W2 slides 24-29]

**Question:** what is the trend of world population growth?

**Linear scale** (United Nations World Population Prospects 2017, about 1950 to 2015, millions). World rises from about 2,500 to 7,400; Asia from about 1,400 to 4,400. Europe, Africa, the Americas and Oceania are squashed together near the bottom. Reading: "population is clearly growing", but the small regions cannot be compared.

**Log scale** [slide 27]
- Equal distances represent equal **ratios**: the space from 100 to 1,000 equals that from 1,000 to 10,000.
- Allows comparison of data of different magnitudes (useful with a few very large numbers).
- Shows **percentage change**, i.e. how fast the data are changing.

On the log plot: World and Asia bend gently (flatten); Africa climbs most steeply and overtakes Europe (in the 1990s); Europe is nearly flat; South America catches up and North America grows modestly; Oceania (about 13 to 40 million) grows steadily.

**Conclusions** [slide 29]: the world population is growing but the growth is **slowing**; in 3 of 6 regions, representing most of the world's population, growth is slowing; the UN projects 10.9 billion by 2100, after which growth practically stops.

How to read a log plot: a straight line means a constant percentage growth rate; a flattening line means a falling growth rate, even while the absolute number still rises.

Trap: treating vertical gaps on a log scale as absolute differences. State in your answer that the axis is logarithmic.

---

## 11. Good and bad graphs

### 11.1 Rules [L2p2 slide 28] ("KEEP IT SIMPLE")
- Clearly label figures and tables.
  - State the units of measurement.
  - State the sample size in the title.
- Present data without distortion.
  - Avoid three-dimensional plots.
  - Be careful about the scale of the axes.
  - Avoid unnecessary use of colour.
- Ensure the chart type is appropriate for the data type.

Lecturer: the most important point is matching chart type to data type. Do not alter axis scales without a reason. [T-L2p2]

### 11.2 Critique checklist for an exam answer
1. Is the chart type right for the data type?
2. Title that says what, who and when? Sample size n?
3. Axis labels and units? Where does the axis start? Linear or log?
4. Frequencies or percentages shown, with the base they are percentages of?
5. Too many categories? Readable legend? Colours distinguishable, also in black and white?
6. 3-D or other decoration that distorts?
7. Does the wording claim more than the picture shows (cause, "every", "clearly")?
8. Could a third variable or aggregation hide something (Simpson)?

Write it as: feature, why it misleads, how to fix it. The worked pie chart critique is Sem2 Q4.

---

## 12. Excel skills

What the materials say: the module uses Excel because it is a good first tool for statistics [T-L2p2]; it is poor for histograms [L2p2 slide 16]; training videos are on Microsoft support [L1 slide 37]. Tasks required by the seminars: totals, averages, conditional counts, histogram, line charts, grouped and stacked bar charts, pie charts [Sem1]; bar chart, time series plot, histogram [Sem2]; summary statistics and box plot [Sem3].

Formulas that appear in the seminar workbooks: `=SUM(B1:B5)` and `=COUNTIFS(A2:A201, ">=5", A2:A201, "<10")` (returns 4) [Sem2 xlsx].

Tutor note (standard Excel, added so the tasks can be done). With store data in B2:E11 (Q1 to Q4):

| Task | Formula or menu |
|---|---|
| Store total / average | `=SUM(B2:E2)`, `=AVERAGE(B2:E2)`, fill down |
| Quarter total / average | `=SUM(B2:B11)`, `=AVERAGE(B2:B11)`, fill right |
| Q1 more than 100 | `=COUNTIF(B2:B11,">100")` |
| Q2 less than 100 | `=COUNTIF(C2:C11,"<100")` |
| Q3 more than 250 and less than 280 | `=COUNTIFS(D2:D11,">250",D2:D11,"<280")` |
| Histogram | select data, Insert > Statistic chart > Histogram; set bin width; check the bin labels |
| Line, bar, pie | select data, Insert > chosen chart; use Switch Row/Column to change what forms the series; add title, axis titles, units, n |

**Unequal-width histogram in Excel** (the method built into the Seminar 2 workbook, sheet Q5): for each class list the four corner points of its bar (left edge at 0, left edge at height h, right edge at h, right edge at 0), with h = frequency or frequency density, one column per class plus a dummy column of zeros, and plot those points as a connected outline. The solutions also link a video: https://www.youtube.com/watch?v=GYUcZO23jz8 [Sem2 solutions Q5].

---

## 13. Seminar questions with solutions

### Seminar 1: store sales [Sem1 slides 8-16, Excel exercises]
Number of sales in four quarters in ten local stores.

| Store | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| 1 | 108 | 118 | 235 | 55 |
| 2 | 98 | 135 | 270 | 105 |
| 3 | 104 | 175 | 246 | 89 |
| 4 | 90 | 135 | 205 | 120 |
| 5 | 120 | 149 | 292 | 132 |
| 6 | 102 | 153 | 263 | 123 |
| 7 | 104 | 92 | 280 | 90 |
| 8 | 109 | 181 | 258 | 64 |
| 9 | 108 | 129 | 365 | 81 |
| 10 | 97 | 189 | 298 | 58 |

Tasks: (1) total sales per store; (2) average quarterly sales per store; (3) total sales per quarter; (4) average sales per quarter; (5) number of stores with more than 100 sales in Q1; (6) fewer than 100 in Q2; (7) more than 250 and less than 280 in Q3; (8) histogram of Q1; (9) line chart of each store across quarters; (10) line chart of each quarter across stores; (11) multiple and component bar charts; (12) pie chart of average sales per quarter; (13) pie chart of total sales per store.

#### Solution
No numerical solution sheet is in the materials; values below are computed from the printed table.

| Store | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Total | 516 | 608 | 614 | 550 | 693 | 641 | 566 | 612 | 683 | 642 |
| Average | 129.0 | 152.0 | 153.5 | 137.5 | 173.25 | 160.25 | 141.5 | 153.0 | 170.75 | 160.5 |

| | Q1 | Q2 | Q3 | Q4 | All |
|---|---|---|---|---|---|
| Total | 1,040 | 1,456 | 2,712 | 917 | 6,125 |
| Average per store | 104.0 | 145.6 | 271.2 | 91.7 | 612.5 per store per year |
| Share of all sales | 17.0% | 23.8% | 44.3% | 15.0% | 100% |

(5) 7 stores (1, 3, 5, 6, 7, 8, 9). (6) 1 store (store 7, 92). (7) 3 stores (2, 6, 8; store 7 has 280, which is not less than 280).

Figures on the slides:
- (8) Histogram of Q1: bars labelled [90,100] = 3, (100,110] = 6, (110,120] = 0, (120,130] = 1. Tutor note: with the printed values, 120 belongs in (110,120]. The chart was drawn from the unrounded workbook values (store 5 is 119.69), and Excel's bins start at the minimum, 89.59, so the labels are rounded. From the printed integers with these bins the counts are 3, 6, 1.
- (9) Ten lines all peak in Q3 and fall in Q4; store 9 has the highest peak. The legend says "Series1" to "Series10" and should name the stores.
- (10) Four lines across stores: Q3 is far above the others at every store; Q1 is very steady (about 90 to 120); Q2 and Q4 vary more.
- (11) Grouped bars make quarters comparable within a store; stacked bars make store totals comparable (store 5 highest, store 1 lowest).
- (12) Pie "of the average sales for each quarter; n = 612": Q3 is the largest slice (44%).
- (13) Pie "of the total sales for each store; n = 6123": ten similar slices (8% to 11%), very hard to compare.

Tutor note: the titles' "n" values are totals of sales (from unrounded data: 612.3 and 6,122.9; printed data give 612.5 and 6,125). n normally means the number of observations (here 10 stores). The charts also lack axis titles and units; a sorted bar chart would be better than pie (13).

Possible summary paragraph: "Across ten stores, Q3 was by far the strongest quarter, with 2,712 sales (44% of the annual 6,125), and Q4 the weakest (917, 15%). Annual totals ranged from 516 (store 1) to 693 (store 5)."

### Seminar 2 Q1: identify variable types [Sem2 Q1]
State whether each is categorical or numerical. If categorical, give the level of measurement; if numerical, discrete or continuous.
a. Number of email messages sent daily by a publishing rep
b. Actual cost of a student's textbooks for a given term
c. Your monthly mobile phone bill
d. University department ranks (professor, associate professor, assistant professor, instructor)

#### Solution
a. Numerical, **discrete** (whole numbers only).
b. Numerical, **continuous** in theory. In practice money is recorded to a set accuracy, so "discrete" is also acceptable; for presentation and analysis treat it as continuous.
c. Numerical, continuous (same logic as b; discrete also accepted).
d. Categorical, **ordinal** (four categories with a clear order of seniority).

### Seminar 2 Q2: employee satisfaction table and bar chart [Sem2 Q2]
Responses from a random sample of employees: Very satisfied 30, Moderately satisfied 54, No opinion 6, Moderately dissatisfied 22, Very dissatisfied 7.
a. Add relative frequency and percentage. b. Improve the appearance for presentation. c. Draw a bar chart.

#### Solution
a and b. n = 30 + 54 + 6 + 22 + 7 = 119. Relative frequency = f / 119.

**Table 1: Employee satisfaction levels (n = 119)**

| Satisfaction level | Frequency | Relative frequency | Percent (%) |
|---|---|---|---|
| Very satisfied | 30 | 0.252 | 25.2 |
| Moderately satisfied | 54 | 0.454 | 45.4 |
| No opinion | 6 | 0.050 | 5.0 |
| Moderately dissatisfied | 22 | 0.185 | 18.5 |
| Very dissatisfied | 7 | 0.059 | 5.9 |
| Total | 119 | 1.000 | 100 |

Improvements: a title, sample size in brackets, column headings, ordinal categories in order, consistent precision.

c. Bar chart with gaps, frequency on the vertical axis (0 to 60), categories in order: V sat, Mod sat, No opinion, Mod dissat, V dissat; title with n = 119. Heights 30, 54, 6, 22, 7.

Interpretation: "About seven in ten of the 119 employees surveyed were satisfied (84, 70.6%), mostly moderately so, while 29 (24.4%) were dissatisfied."

Tutor notes
- The question sheet and presentation say satisfaction with "current job"; the solution (and slide table title) say "medical insurance". Same numbers; use the wording of the question you are given.
- The solution's plotted bars look about 30, 54.5, 5.5, 21 and 7, slightly different from the table's 54, 6, 22, 7. Plot the table values.

### Seminar 2 Q3: alumni donations time series [Sem2 Q3; taken from Newbold et al.]
Percentage of undergraduate alumni who donated: 2001 26.72, 2002 27.48, 2003 24.89, 2004 25.83, 2005 30.22. Draw a time series plot. What action could the school take?

#### Solution
Plot year on the horizontal axis, percent on the vertical, joined points. Shape: up slightly in 2002, dip to the low in 2003, small recovery in 2004, sharp rise in 2005.

Official interpretation: percentages are fairly low, between a quarter and a third; there was a dip in 2003 and a notable increase afterwards. The school could be more active in seeking donations to keep the increase going: contact alumni, include information in a university magazine, give worthwhile reasons to donate.

Changes year on year (computed): +0.76, -2.59, +0.94, +4.39 percentage points.

Tutor notes: 24.89% in 2003 is marginally below a quarter. The solution's vertical axis starts near 23 rather than 0, which makes the changes look larger. Five points (and one sharp final year) are thin evidence of a lasting trend, and no numbers of alumni are given.

### Seminar 2 Q4: critique a pie chart [Sem2 Q4]
A 3-D pie titled "Student Numbers in WBS 2008/9" is presented at a meeting. Legend of 11 groups: UG Acc & Fin, UG Mgt, UG Int Bus, UG Ger & Bus Stud, UG Law and Bus Stud, UG Jt Deg with Sci, Special MSc, MBA & MPA, PhD, Short course, Visiting/exchange. The two dominant slices are MBA & MPA (pale lavender, front) and Short course (bright magenta); the rest are thin slivers. No numbers or percentages appear. Critically appraise it: what would you improve, and what is done well?

#### Solution
Good: there is an attempt at a title. (The official solution finds little else.)

Bad:
- No sample size, so the title is not very informative.
- No frequencies or percentages on the slices.
- Too many groups: cluttered and hard to read.
- The 3-D effect distorts the data.
- The key is not useful without further explanation (abbreviations).
- Colours confuse: some are very similar (MBA & MPA and UG Acc & Fin), and in black and white the groups become nearly impossible to distinguish.
- Anything else sensible.

Improvement: a horizontal bar chart sorted by size, with counts, a total n, full category names and one colour (or a short table), possibly grouping small programmes.

### Seminar 2 Q5: exploring histograms [Sem2 Q5]
Respiratory rates (breaths per minute) of 200 injured people. Minimum 4, maximum 45. Full data as value (count):

4(1), 8(3), 9(1), 10(2), 12(7), 14(10), 15(2), 16(23), 17(4), 18(21), 19(1), 20(38), 22(18), 24(23), 25(4), 26(7), 27(3), 28(9), 30(6), 31(1), 32(4), 34(3), 35(2), 36(1), 40(5), 45(1).

- Step 1: group in width 5 (0-4, 5-9, ..., 45-49) and count.
- Step 2: sketch the histogram with frequencies.
- Step 3: for classes 0-10, 11-17, 18-20, 21-24, 25-28, 29-45, find width, frequency and frequency density.
- Step 4: sketch using frequency densities.
- Step 5: sketch the unequal classes using frequencies. Does it look correct?
- Step 6: compare the three histograms.

#### Solution
Step 1 (verified):

| Group | 0-4 | 5-9 | 10-14 | 15-19 | 20-24 | 25-29 | 30-34 | 35-39 | 40-44 | 45-49 |
|---|---|---|---|---|---|---|---|---|---|---|
| f | 1 | 4 | 19 | 51 | 79 | 23 | 14 | 3 | 5 | 1 |

Step 2: single peak at 20-24, roughly symmetric with a somewhat longer right tail.

Step 3 (verified; width counts the whole numbers in the class, e.g. 0 to 10 is 11):

| Class | Width | f | Density = f / width |
|---|---|---|---|
| 0-10 | 11 | 7 | 0.64 |
| 11-17 | 7 | 46 | 6.57 |
| 18-20 | 3 | 60 | 20.00 |
| 21-24 | 4 | 41 | 10.25 |
| 25-28 | 4 | 23 | 5.75 |
| 29-45 | 17 | 23 | 1.35 |

Step 4: density histogram with edges 0, 11, 18, 21, 25, 29, 45 (vertical axis 0 to 20). Same general shape as step 2: peak around 18-20, long right tail.

Step 5: plotting frequencies (heights 7, 46, 60, 41, 23, 23) gives a distorted picture: the wide 29-45 class forms a large block that exaggerates the right tail. **This histogram is incorrect.**

The seminar slides also overlay the unequal-width frequency bars on the step 2 histogram to show how badly they disagree.

Step 6: steps 2 and 4 look very similar; step 5 looks odd. With unequal widths use frequency density, so that **area = frequency** and the total area equals 200. Histograms 2 and 4 convey the true shape.

Tutor note: these class labels are for whole numbers. For continuous data use boundaries without gaps (e.g. 0 to under 5).

### Seminar 2 Q6: percentages in a 2 x 2 table (past exam question, QAM I summer 2015, 5 marks) [Sem2 Q6]
Dr Reznikova investigates whether test score and time taken are associated.

| Test score | < 45 minutes | 45 minutes or more | Total |
|---|---|---|---|
| < 70% | 31 | 29 | 60 (100%) |
| 70% or more | 264 | 107 | 371 (100%) |
| Total | 295 | 136 | 431 (100%) |

"By calculating, and thus stating, appropriate percentages, write a short report to discuss whether there appears to be a difference in the time taken to complete the test between students who achieved a mark greater than or equal to 70% and those who did not." No formal hypothesis test is required.

#### Solution
1. **Row or column?** Row percentages: the groups being compared are the score groups. A column percentage answers a different question, e.g. "of those who took under 45 minutes, 31/295 = 10.5% scored below 70%", which compares the time groups.

| | < 45 min | 45 min or more |
|---|---|---|
| < 70% (n = 60) | 31/60 = 51.7% | 29/60 = 48.3% |
| 70% or more (n = 371) | 264/371 = 71.2% | 107/371 = 28.8% |
| All (n = 431) | 68.4% | 31.6% |

2. **Is there a difference?** Yes, there appears to be. Say so explicitly: in the exam "no opinion = no marks"; many students talked around the question.
3. **Justification:** of the 60 who scored below 70%, 31 (52%) took less than 45 minutes, compared with 264 of 371 (71%) of those who scored 70% or more.
4. **Conclusion:** higher-scoring students appear to have taken less time.

Model report: "There appears to be a difference in completion time between the two score groups. 71% (264/371) of students who scored 70% or more finished in under 45 minutes, compared with 52% (31/60) of those who scored below 70%. Higher-scoring students therefore tended to be quicker. This is a description of this sample; it does not show that working quickly leads to a higher mark."

(The last sentence is a tutor addition.) The presentation's annotation shows 31/295 as 11% and 29/136 as 21% (column percentages, 10.5% and 21.3%), 60/431 = 14% and 371/431 = 86%.

**Learning point** [Sem2]: break the question into steps; if asked for an opinion, state one; summarising statistics in words is a skill people have performed badly on in past exams, so practise. Start with bullet points of the main information, then join them into coherent sentences. In short: choose the right percentages, form an opinion, justify it, summarise the conclusion.
