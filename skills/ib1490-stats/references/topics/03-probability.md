# Probability, conditional probability, independence and contingency tables

Sources: [L3] Lecture 3 (probability part), [L4] Lecture 4, [Sem4] Week 5 seminar questions, solutions and slides, [Tables p1] formula booklet. "Slide n" means the PDF page. Numbers were recomputed in Python.

Contents: 1 Meaning · 2 Notation and trees · 3 Rules · 4 Independence · 5 Conditional probability · 6 Base rates (COVID, cancer) · 7 Contingency tables and test accuracy · 8 Explaining and critiquing · 9 Seminar 4 questions

## 1. What probability means

**Why it matters.** Understanding risk and uncertainty is crucial for decision making [L4 slide 4].

**Frequentist (frequency, empirical) definition** [L4 slide 5]: the true probability of an event is "the limit of the relative frequency in a large number of trials under similar conditions".

- Intuition: ask "what would happen if we did the same thing many times?" [L3 slide 23].
- Example: a fair coin has P(head) = 0.5. The proportion of heads estimates this more accurately with more tosses (100, 1000, 10000) [L4 slide 5].
- In a sentence: "If we repeated this many times under similar conditions, the event would happen in about p of every 100 repeats."
- Traps: a probability estimated from data is an estimate, and it applies to conditions similar to those in the data. A short run can be far from p.

### 1b. Lecture videos on probability [videos L4.1, L4.2]
Lecturer: probability, chance and risk mean the same here; write it as words, a percentage or a decimal, from 0 (impossible) to 1 (certain). It is needed for decisions under uncertainty, for probability distributions and for tests ("could this result have happened by chance alone?").

**Terms.** **Experiment (trial):** a well defined procedure with an observable outcome that cannot be predicted perfectly. **Outcome:** one possible result. **Sample space (S):** all possible outcomes. **Event:** a pre-specified collection of outcomes. With equally likely outcomes, P(event) = outcomes in the event / all possible outcomes. More trials give a better estimate (45 heads in 100 gives 0.45; 480 in 1000 gives 0.48).

**Three tosses of a fair coin:** S = HHH, HHT, HTH, THH, HTT, THT, TTH, TTT. P(three heads) = 1/8 = 0.125; P(two heads) = 3/8 = 0.375 (37.5%); P(one head) = 3/8; P(no heads) = 1/8. (The transcript says 7.5% and 0.15, both slips.)

**Three properties to check before combining events**
| Property | Meaning |
|---|---|
| Collectively exhaustive | together the events cover the whole sample space; at least one must happen |
| Mutually exclusive | they cannot happen together, so P(A and B) = 0 |
| Independent | one happening does not change the chance of the other |

A and its complement are both exhaustive and mutually exclusive. These are two separate properties (the video blurs the names once). Mutually exclusive events with non-zero probabilities are always **dependent**. Two coin tosses are independent.

**Worked example: big screen TV** (same data as Seminar 4 Q4). 1,000 households: A = planned to buy (250), B = actually bought (300), both 200.
P(A) = 0.25, P(B) = 0.30, P(A and B) = 0.20, P(A or B) = 0.25 + 0.30 − 0.20 = **0.35**.
P(B | A) = 0.20/0.25 = **0.80**, different from P(B) = 0.30, so the events are dependent: planning goes with buying.
P(A | B) = 0.20/0.30 = 0.67 (of buyers, two thirds had planned). Lecturer: this pair is the simple form of **Bayes' theorem**, P(B | A) = P(A | B) P(B) / P(A).
Lecturer: notation Aᶜ or Ā for the complement; note the spelling "complement". The example is artificial: everyone answered yes or no and nobody dropped out of the follow-up, which a real study would have to deal with.

## 2. Notation and probability trees

| Symbol | Read as | Meaning |
| --- | --- | --- |
| P(A) | probability of A | a number from 0 to 1 |
| Aᶜ | complement of A | A does not happen |
| A ∩ B | A "and" B | both happen (joint) |
| A ∪ B | A "or" B | at least one happens, possibly both |
| A \| B | A "given" B | A, among the cases where B happened |

[L3 slides 30 to 40; L4 slide 6]

**Probability tree** [L3 slides 23 to 28]: a visual tool. Each fork lists the outcomes of one stage; each path from left to right is one complete outcome. The probability on a second-stage branch is conditional on the first-stage branch. Multiply along a path; add across paths. The branches leaving one node sum to 1. A black circle is a node (an event), and the probability of a node is the product of all the branch probabilities leading to it [Sem4 Q4 solution].

**Worked example: two children** [L3 slides 24 to 39]. (The slide asks about "a family of 4" having two boys, meaning two children.) With boy and girl equally likely, the four paths are BB, BG, GB, GG, each 1/4.

- P(two boys) = 1/2 × 1/2 = 1/4.
- P(not two boys) = 1/4 + 1/4 + 1/4 = 3/4 = 1 − 1/4.
- P(exactly one boy) = P(BG or GB) = 1/4 + 1/4 = 1/2.
- P(two boys | first is a boy) = 1/2 (see section 5).

## 3. The rules

### 3.1 Range and counting
0 ≤ P(A) ≤ 1. Probability = number of occurrences of the event ÷ number of occurrences of all possible events [L3 slide 29]. Counting outcomes this way (1 out of 4 paths) works when the outcomes counted are equally likely or are actual observed frequencies. An answer below 0 or above 1 means an error.

### 3.2 Complement
**P(Aᶜ) = 1 − P(A)** [L3 slide 30].
Why: A either happens or it does not, so the two probabilities share the total of 1. Use it for "not", and for "at least" questions where the opposite has fewer cases. Trap: the complement of "at least 2" is "0 or 1", and 2 is excluded.

### 3.3 Addition rule
- **Mutually exclusive** (A and B cannot happen at the same time): **P(A ∪ B) = P(A) + P(B)** [L3 slides 33 to 35; Tables p1]. On a tree these are different paths.
- **General** (not mutually exclusive): **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)** [Tables p1].
- Why subtract: the overlap is counted once inside P(A) and again inside P(B).
- Rearranged: P(A ∩ B) = P(A) + P(B) − P(A ∪ B).
- In a sentence: "The chance of at least one of A or B is ..."
- Traps: adding without checking for overlap (a total above 1 is a warning); reading "either" as "one but not both". In this module "or" includes both [Sem4 Q3c].

### 3.4 Multiplication rule
- **Independent:** **P(A ∩ B) = P(A) × P(B)** [L3 slide 36; Tables p1]. On a tree these are sequential stages on the same path.
- **Any events** (rearranged conditional rule): **P(A ∩ B) = P(B | A) × P(A) = P(A | B) × P(B)**.

## 4. Independence

**What it is:** the events do not affect each other [L3 slide 36]. Knowing that one happened leaves the probability of the other unchanged.

**Three equivalent checks** (use whichever matches the data you have):
1. P(A ∩ B) = P(A) × P(B)
2. P(A | B) = P(A)
3. P(B | A) = P(B)

**How to answer:** compute both sides, show both numbers, conclude in words. With sample data the two sides are rarely exactly equal; whether a gap in a sample is more than chance is the job of the chi-square test (see the hypothesis testing topic).

**Traps**
- Mutually exclusive and independent are different ideas. If A and B are mutually exclusive and both possible, P(A ∩ B) = 0 while P(A) × P(B) > 0, so they are dependent: learning that A happened tells you B did not.
- Multiplying P(A) × P(B) without a reason to believe independence.
- Dependence alone does not show that one event causes the other.

## 5. Conditional probability

**P(B | A) = P(A ∩ B) / P(A) = P(A | B) P(B) / P(A)** [L3 slide 40; Tables p1]

- P(B | A): probability of B among cases where A happened. P(A ∩ B): both. P(A): the condition, which goes in the denominator and must be above 0.
- Why: once we know A happened, the world shrinks to the A cases, and we ask what share of them are also B.
- Use it when the wording says "given", "if", "of those who", "among". Use P(A ∩ B) when the wording describes a share of everyone who has both features.

**Worked example** [L3 slides 41 and 42]: P(two boys | first is a boy).
- Way 1, formula: P(2nd boy AND 1st boy) / P(1st boy) = 0.25 / 0.5 = 1/2.
- Way 2, restrict the tree: given the first is a boy, only (boy, boy) and (boy, girl) remain, so 1/2.

**Total probability** [L4 slide 21], to get the denominator when an event can be reached two ways:

**P(P) = P(P ∩ C) + P(P ∩ Cᶜ) = P(P | C) P(C) + P(P | Cᶜ) P(Cᶜ)**

**Main trap: reversing the condition.** P(positive | disease) and P(disease | positive) answer different questions and can be very far apart.

## 6. Base rates: why rare events mislead [L3 slide 43]

**Method (natural frequencies):** imagine 1000 people, split by the true state, then split each group by the test result, then read across the positives.

### 6.1 COVID antibody test [L3 slides 44 to 47]
Question: what is the probability a person had COVID if the test is positive? The test is assumed 96% accurate both for people who had COVID and people who did not. (Slide sources: 6% prevalence from Imperial College's REACT study; 96% from a Cellex study.)

| 1000 people | Positive | Negative | Total |
| --- | --- | --- | --- |
| Had COVID (6%) | 58 | 2 | 60 |
| No COVID | 38 | 902 | 940 |
| Total | 96 | 904 | 1000 |

P(COVID | positive) = 58 / 96 = **0.60**.

With prevalence 25%:

| 1000 people | Positive | Negative | Total |
| --- | --- | --- | --- |
| Had COVID (25%) | 240 | 10 | 250 |
| No COVID | 30 | 720 | 750 |
| Total | 270 | 730 | 1000 |

P(COVID | positive) = 240 / 270 = **0.89**.

The slides build the trees; the two final ratios are calculated here. Counts are rounded to whole people (57.6 to 58, 37.6 to 38).

In a sentence: "The same test is much less trustworthy when the condition is rare: about 6 in 10 positives are genuine at 6% prevalence, against about 9 in 10 at 25%."

### 6.2 Cancer screening [L4 slides 14 to 22]
Given: 90% of women with cancer are correctly identified by a mammogram; 90% of women without cancer are correctly identified; 1% of women who have mammograms have cancer.
Questions: P(positive mammogram)? P(cancer | positive)?

C = has cancer, P = positive. P(C) = 0.01, P(Cᶜ) = 0.99, P(P|C) = 0.9, P(Pᶜ|C) = 0.1, P(Pᶜ|Cᶜ) = 0.9, so P(P|Cᶜ) = 0.1.

**Tree with 1000 women**

| 1000 women | Positive | Negative | Total |
| --- | --- | --- | --- |
| Cancer | 9 | 1 | 10 |
| No cancer | 99 | 891 | 990 |
| Total | 108 | 892 | 1000 |

- P(positive) = (9 + 99) / 1000 = 0.108.
- P(cancer | positive) = 9 / (9 + 99) = 0.083.

**Same with the rules**
- P(P) = 0.9 × 0.01 + 0.1 × 0.99 = 0.009 + 0.099 = 0.108.
- P(C | P) = P(P|C) P(C) / P(P) = 0.009 / 0.108 = 9/108 = 0.083.

The slides round this to 0.08 ("only 8% if you tested positive").

In a sentence: "Of every 108 women with a positive mammogram, only about 9 have cancer; most positives are false alarms because far more women are healthy than ill."

Traps: answering 90% (that is P(positive | cancer)); concluding the test is useless (a positive raises the chance from 1% to about 8%).

## 7. Contingency tables and test accuracy

A contingency table cross-classifies the same individuals by two events. From it:

| Probability | Where in the table |
| --- | --- |
| Marginal, P(A) | row or column total ÷ grand total |
| Joint, P(A ∩ B) | one cell ÷ grand total |
| Conditional, P(B \| A) | one cell ÷ the total of the A row or column |

**Building one:** name the two events and their complements, fill the numbers given, obtain the rest by subtraction, check rows and columns add to the grand total.

### 7.1 Shoplifting scanner [L4 slides 7 to 13]
A sales rep's "scanner summary", for every 1000 customers entering the store, with an assumed true shoplifting rate of 20/1000 = 2%:
- the scanner buzzes for 44 customers;
- it falsely buzzes for 28 customers;
- it is "around 97% accurate";
- it costs £14,000 including installation and a two-year technical support package.

B = buzzes, S = shoplifter.

| Scanner buzzes? | Shoplifter S | Not Sᶜ | Total |
| --- | --- | --- | --- |
| Yes, B | 44 − 28 = 16 | 28 | 44 |
| No, Bᶜ | 20 − 16 = 4 | 980 − 28 = 952 | 956 |
| Total | 20 | 1000 − 20 = 980 | 1000 |

| Measure [L4 slides 9 to 11] | Definition | Probability | Value |
| --- | --- | --- | --- |
| Sensitivity (recall) | proportion of true positives correctly identified | P(B \| S) | 16/20 = 80% |
| Specificity | proportion of true negatives correctly identified | P(Bᶜ \| Sᶜ) | 952/980 = 97.1% |
| Positive predictive value (PPV, precision) | proportion of positive results that are truly positive | P(S \| B) | 16/44 = 36.4% |
| Negative predictive value (NPV) | proportion of negative results that are truly negative | P(Sᶜ \| Bᶜ) | 952/956 = 99.6% |
| Accuracy | (true positives + true negatives) ÷ sample size | share correct | (16 + 952)/1000 = 96.8% |

Sensitivity and specificity condition on the truth. PPV and NPV condition on the result, which is what a shop worker actually sees.

**Critique of "97% accurate"** (reasoning from the table): a device that never buzzes would be right for 980 of 1000 customers, 98% accurate, while catching nobody. High accuracy is easy when the event is rare. Of 44 buzzes, 28 are innocent customers (64%), and 4 of 20 shoplifters walk out unnoticed. Whether £14,000 is worth it depends on the cost of those errors, which the summary does not give. The figures also rest on an assumed 2% shoplifting rate.

## 8. Explaining and critiquing

**For non-statisticians** [Sem4 Q4 solution]: avoid "event A" and "conditional probability", because most readers will not follow. Say who the group is and use percentages or "x in 100". The solution calls simplifying and explaining complex information a skill worth working hard to master.

Template: "Our data suggest that [share] of [whole group] ... Among those who [condition], [share] ..., compared with [share] among those who did not. This is based on [sample], so treat the figures as estimates."

**Checklist for a claim**
- Which way round is the condition?
- What is the base rate?
- Compared with what? A conditional probability means little without the figure for the complement group.
- Is "accuracy" hiding poor PPV or sensitivity?
- Who was sampled, and was it random (see 05-data-collection.md)?
- Does the wording claim cause when the data show association?

## 9. Seminar 4 (Week 5) questions

### Q1 [Sem4 Q1]
The probability of A is 0.60, of B is 0.45, and of either is 0.80. What is the probability of both A and B?

#### Solution
"Either" is the union: P(A ∪ B) = P(A) + P(B) − P(A ∩ B).
0.80 = 0.60 + 0.45 − P(A ∩ B), so P(A ∩ B) = 1.05 − 0.80 = **0.25** (25%).

### Q2 [Sem4 Q2]
P(A) = 0.60, P(B) = 0.45, P(both) = 0.30. What is P(A | B)? Are A and B independent in a probability sense?

#### Solution
P(A | B) = P(A ∩ B) / P(B) = 0.30 / 0.45 = **0.667**.
P(A) = 0.60 differs from P(A | B) = 0.667, so A and B are **not independent**: B occurring changes the probability of A. Second check: P(A) × P(B) = 0.27, while P(A ∩ B) = 0.30.

**Discrepancy:** the official solution sheet writes "P(A ∩ B) = 0.3/0.45 = 0.667". The left side should read P(A | B). The seminar slides have it correctly.

### Q3 [Sem4 Q3]
A university, concerned about first years' basic skills, offers non-compulsory courses in critical appraisal and mathematics. 40% of first years signed up for critical appraisal and 50% for mathematics. Of those signing up for critical appraisal, 30% signed up for mathematics.
a) P(a random first year signed up for both)?
b) P(a student who signed up for mathematics also signed up for critical appraisal)?
c) P(signed up for at least one)?
d) Are the two sign-up events statistically independent?

#### Solution
C = critical appraisal, M = mathematics. P(C) = 0.40, P(M) = 0.50, P(M | C) = 0.30 ("of those signing up for C" marks the condition).
a) P(C ∩ M) = P(M | C) P(C) = 0.3 × 0.4 = **0.12**.
b) P(C | M) = P(C ∩ M) / P(M) = 0.12 / 0.5 = **0.24**.
c) Not mutually exclusive (a student may take both): P(C ∪ M) = 0.4 + 0.5 − 0.12 = **0.78**.
d) Independence would need P(C ∩ M) = P(C) P(M) = 0.20. It is 0.12, so **not independent**.

In a sentence: "Students on the critical appraisal course were less likely to take mathematics (30%) than first years overall (50%)."

### Q4 [Sem4 Q4]
A company took a random sample of 1000 households and asked a representative whether they intended to buy a big screen TV in the next 12 months. 12 months later it asked the same individuals whether they actually had. It wants to estimate probabilities and assess the risks of its sales and marketing strategy for similar products.

| Planned to purchase | Bought: Yes (B) | Bought: No (Bᶜ) | Total |
| --- | --- | --- | --- |
| Yes (A) | 200 | 50 | 250 |
| No (Aᶜ) | 100 | 650 | 750 |
| Total | 300 | 700 | 1000 |

a) Complete the missing probabilities in a probability tree (first split A or Aᶜ, second split B or Bᶜ, end points the four joint events). What do you think of this kind of diagram? Hint: find the first and third columns first, deduce the middle column, and check by calculation.
b) Explain the results to the TV manufacturer: your assessment of the market and the influence of purchase intent on actual purchase.

#### Solution
a) **First column:** P(A) = 250/1000 = 0.25; P(Aᶜ) = 750/1000 = 0.75.
**Third column (joint):** P(A∩B) = 200/1000 = 0.20; P(A∩Bᶜ) = 50/1000 = 0.05; P(Aᶜ∩B) = 100/1000 = 0.10; P(Aᶜ∩Bᶜ) = 650/1000 = 0.65.
**Middle column (conditional).** Way 1: cell ÷ row total. Way 2: joint ÷ first-branch probability.
- P(B|A) = 200/250 = (200/1000) × (1000/250) = 0.80
- P(Bᶜ|A) = 50/250 = 0.20
- P(B|Aᶜ) = 100/750 = 0.133
- P(Bᶜ|Aᶜ) = 650/750 = 0.867

Checks: 0.25 × 0.8 = 0.20; 0.25 × 0.2 = 0.05; 0.75 × 0.133 = 0.10; 0.75 × 0.867 = 0.65; the four joints sum to 1. (The solution sheet's tree writes the same values as 800/1000, 200/1000, 10/75 and 65/75.)

The question also asks for your view of the diagram; the sheet gives no model answer. A possible view: a tree shows the order of stages and the conditions clearly; a table makes totals and reverse conditionals easier to read.

b) Official suggested answer, in substance: demand is moderate. The probability that a consumer buys this product within 12 months is 30%. A consumer who intends to buy does so with high probability (80%).

Fuller paragraph: "About 3 in 10 households bought a big screen TV during the year. Intention was a strong signal: 80 in 100 households that planned to buy did so, compared with about 13 in 100 of those with no plan. Plans still miss part of the market: a third of all buyers (100 of 300) had not planned to buy, and 1 in 5 planners did not follow through. Marketing aimed only at planners would therefore overlook a sizeable group."

Extra check: P(A|B) = 200/300 = 0.67. P(B|A) = 0.80 differs from P(B) = 0.30, so intention and purchase are dependent. The study shows association over time; it does not show that stating an intention causes a purchase.

**Discrepancy:** the solution sheet writes P(B|A) = P(A ∪ B)/P(A) and calls buyers-who-wanted-to P(A ∪ B). Both should be the intersection P(A ∩ B).

### Q5 [Sem4 Q5]
An Internet provider plans a new fibre service in an area and wants to know whether time spent online is associated with a customer's gender. It obtains responses from 2000 randomly selected individuals there. 825 are female; 600 of them use the Internet 30 hours or more per month and the rest less. Of the male participants, 750 use it 30 hours or more and the rest less.
a) Specify the two events and construct a contingency table.
b) Estimate P(a random person in the location uses ≥ 30 hours per month).
c) Estimate P(≥ 30 hours | female).
d) Estimate P(< 30 hours | male).

#### Solution
a) A = respondent is female (Aᶜ = male). B = online usage ≥ 30 hours per month.
Males: 2000 − 825 = 1175. Females under 30: 825 − 600 = 225. Males under 30: 1175 − 750 = 425.

| Gender | ≥ 30 h (B) | < 30 h (Bᶜ) | Total |
| --- | --- | --- | --- |
| Female (A) | 600 | 225 | 825 |
| Male (Aᶜ) | 750 | 425 | 1175 |
| Total | 1350 | 650 | 2000 |

b) P(B) = 1350/2000 = **0.675**.
c) P(B|A) = P(B∩A)/P(A) = (600/2000)/(825/2000) = 0.3/0.4125 = 600/825 = **0.73**.
d) P(Bᶜ|Aᶜ) = (425/2000)/(1175/2000) = 0.2125/0.5875 = 425/1175 = **0.36**.

Extra interpretation for the company's question: P(B | male) = 750/1175 = 0.64 against 0.73 for females, and 0.675 overall. In this sample heavy use is somewhat more common among women, so usage and gender appear associated. More men than women are heavy users in number (750 against 600) because more men responded, so compare proportions. A formal test (chi-square) would be needed to judge whether the gap exceeds sampling variation. The usage figures are self-reported.
