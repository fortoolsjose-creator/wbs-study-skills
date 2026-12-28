# Random variables and distributions: Binomial, Poisson, Normal

Sources: [L5] Lecture 5, [L6] Lecture 6 (exam question), [Sem5] Week 6 seminar questions, solutions and slides, [Tables] formula booklet. "Slide n" means the PDF page. Numbers recomputed in Python. Tables are in 00-statistical-tables.md.

Contents: 1 Random variables · 2 Choosing · 3 Binomial · 4 Poisson · 5 Normal · 6 Past exam question (IQ) · 7 Seminar 5

## 1. Random variables and probability distributions [L5 slide 6]
- A **random variable** is the numerical quantity whose value depends on chance, for example "number of people out of six who give up". Define it in words first: "Let X be ...".
- A **probability distribution** gives the probability of occurrence for each value of a random variable.
- **Discrete** random variable (countable values: 0, 1, 2, ...): discrete distribution (Binomial, Poisson). Probabilities of single values make sense and all of them sum to 1.
- **Continuous** random variable (any value in a range: weight, cost): continuous distribution (Normal). Probability is the area under the curve over a range; the total area is 1. A single exact value has probability 0, so P(X < a) = P(X ≤ a).
- Trap: for discrete X, P(X < 2) and P(X ≤ 2) differ.

## 2. The three distributions [L5 slides 7, 19; Sem5 slide 3]

| | Normal | Binomial | Poisson |
| --- | --- | --- | --- |
| Type | continuous | discrete | discrete |
| Describes | symmetric bell-shaped measurements | number of successes in n independent trials | number of events in an interval of time or space |
| Parameters | mean μ, standard deviation σ | n, p | λ (average number of events) |
| Values | any number | 0 to n | 0, 1, 2, ... with no upper limit |
| Slide examples | height, weight, blood pressure | COVID cases among 170 pupils | guests per day, mail per week, neuron firings per second |

**Choosing:** measurement that is roughly bell-shaped: Normal. Count of successes out of a fixed number of yes/no trials: Binomial. Count with a known average rate and no fixed number of trials: Poisson.

**Wording**

| Phrase | Means | Quick route |
| --- | --- | --- |
| fewer than 2 | X ≤ 1 | P(0) + P(1) |
| at most 4 / no more than 4 | X ≤ 4 | 1 − P(X ≥ 5) |
| more than 4 | X ≥ 5 | 1 − P(X ≤ 4) |
| at least 2 | X ≥ 2 | 1 − P(0) − P(1) |

### Frequency and probability distributions [videos L5.1, L5.2]
Lecturer: a **frequency distribution** (also empirical or sample distribution) is the pattern in the sample, shown by a histogram, and is rarely neat. A **probability distribution** is its theoretical counterpart: what we would expect with data from the whole population, which we rarely have. We look at the sample's shape, pick a suitable theoretical model, and use it to estimate probabilities of outcomes, including ones beyond what we observed. For a continuous variable it is called a **probability density function**: density is probability per unit of the variable, so area (width × density) is probability and the total area is 1.

## 3. Binomial distribution

**What:** the distribution of the number of successes r in a sequence of n independent experiments (trials) when the probability of success in each is p [L5 slide 19].

**Formula** [L5 slide 20; Tables p1], X ~ Bin(n, p), r = 0, 1, ..., n:

**P(X = r) = [ n! / (r! (n − r)!) ] × p^r × (1 − p)^(n − r)**

- n: number of trials; r: number of successes; p: probability of success on one trial; 1 − p: probability of failure.
- n! = n × (n − 1) × ... × 1, with 0! = 1.
- Why: p^r (1 − p)^(n−r) is the probability of one particular order with r successes (multiplication rule for independent trials). The factorial fraction counts how many orders there are; they are mutually exclusive, so their probabilities add.

**Use when:** n fixed; each trial has two outcomes (binary); trials independent; same p for every trial [Sem5 Q1 solution; L5 slide 20].
**Do not use when:** no fixed n, trials influence each other, or p differs between trials.
"Success" is just the outcome you count; it can be a bad thing (giving up).

### Worked example: school COVID cases [L5 slides 18, 20 to 22]
A primary school in Coventry wants to know how much teaching resource to put into remote learning for pupils who must self-isolate. 170 pupils; UK population 66,000,000; UK daily new cases 50,000. X = new cases among the pupils in a day.
Assumption on the slide: every pupil has the same chance. n = 170, p = 50,000/66,000,000 = 0.000758.

P(X = 0) = (1 − p)^170 = 0.879
P(X = 1) = 170 × p × (1 − p)^169 = 0.113
P(X = 2) = (170 × 169 / 2) × p² × (1 − p)^168 = 0.007

With 100,000 daily cases, p = 0.001515:

| cases | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| 50,000 a day | 0.879 | 0.113 | 0.007 | 0.0003 |
| 100,000 a day | 0.773 | 0.199 | 0.026 | 0.002 |

In a sentence: "On about 88 days in 100 there would be no new case in the school; if national cases double, that falls to about 77 in 100."
Caveats to raise (critical reasoning): infections spread within a school, so independence is doubtful; a national average may not match local or age-specific risk.

### Lecture videos on the Binomial [video L6.1]
Lecturer: "success" means the outcome of interest, even a bad one such as death. Conditions: **identical** trials, **two outcomes** each (a Bernoulli trial), **same** probability of success, **independent** trials. The formula is for small to medium n; with large n there are too many terms to add.

**Mean = np. Variance = np(1 − p)**, also written npq with q = 1 − p. SD = √variance.

**Worked example: claustrophobia.** About 10% of people may experience it. Ask two people. Outcomes: yes/yes 0.1 × 0.1 = 0.01; yes/no 0.09; no/yes 0.09; no/no 0.81. So P(X = 0) = 0.81, P(X = 1) = 0.18, P(X = 2) = 0.01, total 1. Mean 0.2, variance 0.18.
P(at least one) = 1 − P(X = 0) = 1 − 0.81 = **0.19** (the transcript says 0.9, a slip). Lecturer: prefer "1 minus P(none)" when n is large. Write down what you know in symbols first: X ~ Bin(2, 0.1), find P(X ≥ 1).

**Shape.** n = 20, p = 0.5: symmetric, mean 10. n = 20, p = 0.8: left skewed, mean 16. n = 50, p = 0.1: right skewed, mean 5, though the bulk still looks fairly Normal. Larger n, or p near 0.5, makes the shape more symmetric and closer to a Normal.

## 4. Poisson distribution

**What:** the distribution of the number of discrete events k occurring over an interval of time (or space), given the average number of times the event occurs, λ [L5 slide 19].

**Formula** [L5 slide 27; Tables p1], X ~ Pois(λ), k = 0, 1, 2, ...:

**P(X = k) = e^(−λ) × λ^k / k!**

- λ: mean (expected) number of events per interval; λ is also the variance, so SD = √λ.
- k: the count; e ≈ 2.71828; 0! = 1; λ⁰ = 1, so P(X = 0) = e^(−λ).
- Shortcut: P(k) = P(k − 1) × λ / k.
- Intuition from the slide graph: small λ gives a right-skewed shape piled near 0; larger λ moves the peak right and looks more symmetric.

**Use when:** counting events in a stated interval with a known average rate. Using one λ assumes the same average rate applies to every interval counted.
**Do not use when:** there is a fixed number of trials with a sizeable p (Binomial), or the quantity is a measurement.
**Trap:** λ must match the interval asked about (per day with per day).

### Worked example: homicides in England and Wales [L5 slides 23 to 32]
Three years (1,095 days), April 2013 to March 2016: 1,545 homicide incidents, 1.41 per day. No day had seven or more. Is seven or more possible?
X = homicide incidents per day, X ~ Pois(1.41). Expected days = probability × 1095.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P(X = k) | 0.2441 | 0.3442 | 0.2427 | 0.1141 | 0.0402 | 0.01134 | 0.0027 | 0.00065 |
| Expected days | 267.3 | 376.9 | 265.7 | 124.9 | 44.0 | 12.4 | 2.9 | 0.71 |
| Observed days (read from chart, approximate; 5 is labelled 13) | 259 | 387 | 261 | 131 | 40 | 13 | 3 | 0 |

- P(X = 5) = e^(−1.41) × 1.41⁵ / 5! = 0.01134; × 1095 = 12.42 days, against 13 observed.
- P(X ≥ 7) = 1 − [P(0) + ... + P(6)] = 0.00065 (0.065%); × 1095 = 0.71 days; about 1 day in every 1,542.

In a sentence: "The Poisson model matches the observed pattern closely; a day with seven or more incidents is improbable but possible, expected about once in roughly four years, so seeing none in three years is unsurprising."
**Slide typo:** slide 31 shows "0.000065 × 1542 days = 1"; it should be 0.00065 × 1542 = 1.
Trap: "never observed" does not mean "impossible".

### Lecture videos on the Poisson [video L6.2]
Lecturer: used for **rare events** (for example a rare disease per 100,000 people) and, more often, for counts over an interval of time or space. Assumptions: counts in non-overlapping intervals are independent; counts run 0, 1, 2, ...; the mean rate is the same in every interval over the study period; events occur independently and at random. Uses: arrivals at a store on weekday mornings, telephone calls per minute, queueing theory.
λ is both the mean and the variance, and the only parameter.

**Worked example.** A small business sells high-end items, 3 a day on average. P(5 sales in a day) = e^(−3) × 3^5 / 5! = **0.10**. "The probability that the business sells exactly five items in a day is about 10%, which is not very high."
**Shape.** λ = 1 and λ = 4 are right skewed; λ = 10 is close to symmetric.
**Exam warning (lecturer):** always interpret the number in words. A bare 0.1 loses marks.

## 5. Normal distribution

**What:** the "bell curve": symmetric, with mean = median = mode [L5 slide 7]. Set by μ (centre) and σ (spread).
**Use when:** data are approximately bell-shaped (check a histogram). **Do not use** for clearly skewed data or data with marked outliers. (Sample means are a separate case: see the Central Limit Theorem in 05-data-collection.md.)

### 5.1 Standardising
**z = (x − μ) / σ**: the number of standard deviations x lies from the mean [L5 slide 14]. x: the value; μ: mean; σ: SD. z is negative below the mean. Why it works: every Normal curve has the same shape once measured in SDs from its mean, so one table (mean 0, SD 1) serves them all.

**Forward recipe (value to probability):** define X; write the probability wanted; sketch and shade; compute z; use the table with symmetry or subtraction; answer in context.
**Inverse recipe (probability to value):** sketch; find the area to the LEFT; find z in the body of the table (negate if the left area is below 0.5); x = μ + z σ.

**Facts:** 95% of values lie within μ ± 1.96σ (2.5% in each tail) [Sem5 Q4c; L6 slide 30, which allows 2 as an approximation]. From the table, about 68% lie within ± 1σ (2 × 0.8413 − 1). The shortest interval holding a given probability is centred on the mean.

### 5.2 Worked example: is a 2.91 kg baby unusually light? [L5 slides 8 to 17]
A family friend's baby weighs 2.91 kg and they were told it is underweight. Should they be really concerned? How can we assess whether one observation is extraordinary?
Data: 1,096,277 full-term births to non-Hispanic white women in the USA in 2013 (CDC, via Spiegelhalter, The Art of Statistics). The histogram is close to a Normal curve.
- 2.91 kg is more than 1 SD below the mean.
- P(weight < 2.91 kg) = 11%.
- P(weight < 2.5 kg) = 1.7%.

The slides give no mean or SD. A curve with mean about 3.48 kg and SD about 0.46 kg (approximate values matching the graph, supplied here) gives z = (2.91 − 3.48)/0.46 = −1.23, area 0.11.

The slide concludes that the parents should be concerned and monitor the weight. A balanced reading: about 1 full-term baby in 9 is this light or lighter, and it is well above the 2.5 kg point the graph marks (1.7% fall below it). Monitoring is sensible; "extraordinary" would overstate it. The reference group is one US population, which may not suit another baby.

### 5.3 Lecture videos on the Normal and Z tables [videos L5.1, L5.2]
**Properties.** Also called Gaussian or bell curve; symmetric, one peak; mean = median = mode; tails approach the axis and never touch it; fixed by µ and σ (population values). Smaller σ: narrower and taller (mean 100, σ from 15 to 10). Larger σ: flatter and wider (σ = 25). Total area stays 1. Changing µ moves the curve without changing its shape.
**Why assume Normality:** with µ and σ we know the whole curve and can answer "what proportion is above, below or between" more generally than with sample relative frequencies. µ and σ are estimated from the sample.
**Standardising** shifts the mean to 0 (x − µ) and rescales the SD to 1 (divide by σ). Example: µ = 5, σ = 2, x = 4 gives z = −0.5.
**Key z values:** 90% of values within ±1.64 SDs of the mean, 95% within ±1.96 (people often round to 2), 99% within ±2.58.

**Reading the module's Z table (area to the LEFT).** Lecturer: other books tabulate other areas; this module uses the left area, and the table is provided in the exam. Row = z to one decimal, column = second decimal.
- P(Z < 0.82) = 0.7939.
- P(Z > 0.82) = 1 − 0.7939 = 0.2061.
- P(0.82 < Z < 1.46) = 0.9279 − 0.7939 = 0.1340.
- For continuous variables P(Z ≤ a) = P(Z < a).
- Negative z is not tabulated: use symmetry, P(Z < −a) = 1 − P(Z < a).

**Worked example: height of 12-year-old girls.** A children's clothing company samples heights (roughly symmetric histogram). Assume Normal with µ = 147 cm, σ = 7.7 cm (estimated from the sample). How unusual is 140 cm or less?
1. Sketch the curve and shade the left of 140.
2. z = (140 − 147)/7.7 = −0.91.
3. P(Z < −0.91) = 1 − P(Z < 0.91) = 1 − 0.8186 = 0.1814.
4. State the assumption and interpret: "If height is Normally distributed with mean 147 cm and SD 7.7 cm, about 18% of 12-year-old girls are shorter than 140 cm."

Lecturer: **always sketch the curve**, and never stop at the calculation.

## Normal approximation to the Binomial and the Poisson

On the module topic list [L10 slides, "Topics covered"]. The slides in the folder give little detail, so the source of each line is marked. Lecturer [video L6.1]: a Binomial looks Normal when n is large and p is around 0.5, to be discussed later in the module.

**Why it works.** A Binomial count is a sum of n values of 0 or 1, so for large samples the CLT makes it roughly bell shaped [Sem6 slide 2]. A Poisson count with a large enough mean is also roughly bell shaped [L8, chi-squared slides].

| Count | Approximating Normal | When it is reasonable |
|---|---|---|
| X ~ Bin(n, p) | mean np, variance np(1 − p) | np > 5 and n(1 − p) > 5 [rule used in the module for proportions] |
| X ~ Pois(λ) | mean λ, variance λ (SD √λ) [L8] | λ "not too small" [L8]; above 5 is a common rule of thumb (outside the materials) |

**Steps:** check the condition; write the Normal; standardise z = (x − mean)/SD; read the table.

**Continuity correction (standard theory, outside the module materials).** A count jumps in whole numbers and the Normal is continuous, so half a unit improves accuracy: P(X ≤ k) uses k + 0.5; P(X > k) uses k + 0.5; P(X ≥ k) uses k − 0.5; P(X < k) uses k − 0.5. Use it if the question or lecturer asks. If you use it, say so. Follow the exam instruction first.

**Binomial example.** X ~ Bin(100, 0.75), find P(X > 80). np = 75 and n(1 − p) = 25, both above 5. Mean 75, SD = √(100 × 0.75 × 0.25) = 4.330. Without correction: z = (80 − 75)/4.330 = 1.15, P = 1 − 0.8749 = 0.125 (matches the proportion method in Sem6 Q1). With correction: z = 1.27, P = 0.102. Exact Binomial: 0.0995.

**Poisson example (made up for practice).** X ~ Pois(25), find P(X ≤ 30). SD = 5. Without correction: z = 1.00, P = 0.841. With correction: z = 1.10, P = 0.864. Exact: 0.863.

**Practise (made up; try before reading the answers).** (1) X ~ Bin(200, 0.4): P(X < 70)? (2) X ~ Pois(36): P(X > 45)?
Answers without correction: (1) mean 80, SD 6.93, z = −1.44, P = 0.075. (2) mean 36, SD 6, z = 1.50, P = 0.067.

**Trap:** the SD is √(np(1 − p)) or √λ. Do not divide by √n for a count.

---

## 6. Past exam question on the Normal distribution (2018/19 Q1) [L6 slides 26 to 35]

**Context.** A large technology company receives a huge number of applications and wants to sift candidates quickly for assessment centres, focusing on technical staff with at least a degree. An HR representative suggests an IQ test because she recalls that higher IQ is associated with better job performance in technical roles. Management want an in-house check first: a random sample of 325 technical employees took an IQ test.

**Figure 1.1 (histogram, bars 2.5 points wide, counts):**

| from | 80 | 85 | 90 | 92.5 | 95 | 97.5 | 100 | 102.5 | 105 | 107.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| count | 1 | 1 | 3 | 8 | 12 | 20 | 24 | 27 | 26 | 38 |

| from | 110 | 112.5 | 115 | 117.5 | 120 | 122.5 | 125 | 127.5 | 130 | 132.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| count | 34 | 46 | 30 | 13 | 15 | 9 | 8 | 3 | 3 | 4 |

The counts total 325 (160 below 110, 165 above).

### a) (9 marks)
The IQ scores are clearly approximately Normal. Using Figure 1.1 and relevant properties of the Normal distribution, estimate the mean and standard deviation. Justify, state assumptions and show calculations. You must use distributional assumptions; do not compute them from scratch.

#### Solution
1. (1 mark) Approximately Normal, so the mean sits at the centre of the distribution. (1 mark) Mean ≈ **110**.
2. (2 marks) Then about 95% of values lie within 1.96 SDs of the mean (2 is acceptable).
3. (1 mark) 95% of 325 = 308.75 ≈ 309. (1 mark) Half is 154.5 ≈ 155 values on each side.
4. (1 mark) Count left from 110: 38, 64, 91, 115, 135, 147, 155. That reaches the 4th bar from the left (frequency 8), IQ ≈ 93.
5. (1 mark) 110 − 93 = 17 represents 1.96 SDs. (1 mark) SD ≈ 17/1.96 = **8.7**.

Right side check: 34, 80, 110, 123, 138, 147, 155 reaches the 4th bar from the right, IQ ≈ 127, so (127 − 110)/1.96 = 8.7. Markers accept sensible variation; the logic and the distributional assumption are what count.

### b) (10 marks)
The analyst splits the 325 into Group A (lower-level technical roles: technicians, basic programmers) and Group B (higher-level: expert programmers, specialist engineers). Discuss the IQ scores using the box plots, pulling out statistics and comparing.

**Figure 1.2, values read from the plot:**

| | n | lowest point | lower whisker | Q1 | median | Q3 | upper whisker | highest point |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 166 | 81 (outlier) | 87 | 102 | 108 | 114 | 129 | 129 |
| B | 159 | 91 | 91 | 106.5 | 112 | 117 | 131 | 135 (outliers 134, 135) |

#### Solution
2 marks each for five relevant statements, for example:
- The median is higher in Group B (about 112) than in Group A (about 108).
- At least one very low score in A (about 81; the plot cannot show whether more than one person has it).
- At least two particularly high scores in B.
- Maximum about 135 in B against 129 in A.
- Minimum about 91 in B against 81 in A.
- The IQRs are fairly similar, perhaps slightly larger in A (about 12 against 10.5).
- Overall there seems to be a difference between the groups. Any other sensible comment.

Over-claim to avoid: the plots do not show that higher IQ causes better performance or a higher-level role, the boxes overlap heavily, and no test of the difference has been run.

## 7. Seminar 5 (Week 6) questions

### Q1 Fit Camp [Sem5 Q1]
Fit Camp is an intensive month-long programme of diet and exercise. People who register and complete it see very satisfactory results, but it is gruelling and 70% of registrants give up in the first 2 weeks. On one day six people register (treat as a random sample).
a) P(at least two of the six give up in the first 2 weeks)?
b) P(at least two of the six do not give up in the first 2 weeks)?

#### Solution
X = number who give up in the first two weeks. Binary outcome and independent people, so X ~ Bin(6, 0.7).

| r | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P(X = r) | 0.000729 | 0.010206 | 0.059535 | 0.185220 | 0.324135 | 0.302526 | 0.117649 |

a) P(X ≥ 2) = 1 − [P(0) + P(1)].
P(0) = 6!/(0! 6!) × 0.7⁰ × 0.3⁶ = 0.000729.
P(1) = 6!/(1! 5!) × 0.7 × 0.3⁵ = 6 × 0.7 × 0.00243 = 0.010206.
P(X ≥ 2) = 1 − 0.010935 = **0.989065**.
b) At least two do not give up means at most four give up: P(X ≤ 4) = 1 − [P(5) + P(6)] = 1 − [0.302526 + 0.117649] = **0.579825**.

In a sentence: "It is almost certain (99%) that at least two of the six will drop out, and there is about a 58% chance that at least two will get past two weeks."
Trap: "not give up" changes the variable; either restate in terms of X or use Y ~ Bin(6, 0.3) and find P(Y ≥ 2), which gives the same value.

### Q2 Motorway breakdowns [Sem5 Q2]
Automobile Association records show on average 3.2 breakdowns per day on a particular section of UK motorway in the morning rush hour. Assume Poisson.
a) P(fewer than two breakdowns on a given day)? b) P(more than four)?

#### Solution
X = breakdowns per day (that section, rush hour), X ~ Pois(3.2).
P(0) = e^(−3.2) = 0.0407622; P(1) = 3.2 e^(−3.2) = 0.1304391; P(2) = 0.2087025; P(3) = 0.2226160; P(4) = 0.1780928.
a) P(X < 2) = P(0) + P(1) = **0.1712013**.
b) P(X > 4) = 1 − [P(0) + P(1) + P(2) + P(3) + P(4)] = 1 − 0.7806127 = **0.2193874**.

In a sentence: "Fewer than two breakdowns happens on about 17 mornings in 100; more than four on about 22 in 100."
(The solution PDF prints the mean as "l = 3.2": it means λ.)

### Q3 z scores to areas [Sem5 Q3, from Frances Clegg, Simple Statistics]
Using a Normal table, give the percentage area to the left of: a) −2.43 b) −1.88 c) −0.36 d) 0 e) +1.47.

#### Solution
Method for negative z [Sem5 slides 34 to 38]: locate it on a sketch, take the matching positive value, look it up, subtract from 1. By symmetry P(Z ≤ −a) = P(Z > a).
a) 1 − 0.9925 = 0.0075 = **0.75%**
b) 1 − 0.9699 = 0.0301 = **3.01%**
c) 1 − 0.6406 = 0.3594 = **35.94%**
d) Zero is the mean, so half the area: **50%**
e) Read directly: 0.9292 = **92.92%**

### Q4 Cost of raising a child [Sem5 Q4]
The cost of raising a child to age 18 is Normal with mean £500,000 and SD £50,000.
a) P(cost between £460,000 and £540,000)?
b) The probability is 0.2 that it costs less than how much?
c) Find the shortest range that holds the cost with probability 0.95.

#### Solution
Work in £000s: μ = 500, σ = 50.
a) z₁ = (460 − 500)/50 = −0.8; z₂ = (540 − 500)/50 = 0.8.
P(Z ≤ 0.8) − P(Z ≤ −0.8) = 2 × P(Z ≤ 0.8) − 1 = 2 × 0.7881 − 1 = **0.5762** (57.62%).
b) Left area 0.2 is below 0.5, so z is negative. P(Z ≤ z*) = 0.8 gives z* = 0.84 (table 0.7995), so z = −0.84.
x = 500 + (−0.84 × 50) = 500 − 42 = 458: **£458,000**. (Unrounded z = −0.8416 gives £457,900.)
c) Centred on the mean, z = ±1.96: x = 500 ± 1.96 × 50 = **£402,000 to £598,000** (width £196,000).

In a sentence: "Under this model, 95 in 100 children would cost between £402,000 and £598,000 to raise."

**Discrepancies in the solution PDF:** (a) z₂ is written (560 − 500)/50; it should be 540 (560 would give 1.2). (b) It writes x = (0.84 × 50) + 500 = 458; that expression equals 542, and the correct one is (−0.84 × 50) + 500. (c) The denominator for x₁ is printed as 20; it should be 50. The final answers 0.5762, 458 and 402 to 598 are correct, and the slides show (a) and (c) correctly.

### Q5 Pork pies [Sem5 Q5]
At a technical college, daily pork pie sales have SD 200, and up to 1200 pies are eaten on 84% of days. Assuming sales are Normal, what is the mean daily consumption, and might the staff expect to sell 1600 pies in a day? (Hint: find the probability of selling at least 1600.)

#### Solution
X = pies sold per day. P(X ≤ 1200) = 0.84. From the table the closest z is 0.99 (0.8389; z = 1.00 gives 0.8413).
(1200 − μ)/200 = 0.99, so μ = 1200 − 198 = **1002 pies**.
z for 1600 = (1600 − 1002)/200 = 2.99; P(Z ≤ 2.99) = 0.9986; P(X ≥ 1600) = **0.0014** (0.14%).
"Selling 1600 or more is very unlikely, about 1 day in 700, so staff should not expect it."

**Discrepancy:** the solution PDF states z = 0.99 and then writes "1 = (1200 − μ)/200, therefore μ = 1002". With z = 1 the mean would be 1000; 1002 belongs to z = 0.99 (the slides do it this way). Unrounded z = 0.9945 gives μ = 1001.1 and P = 0.0014, so the conclusion is unchanged.
