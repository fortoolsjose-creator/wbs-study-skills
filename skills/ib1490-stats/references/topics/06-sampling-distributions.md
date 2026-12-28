# 06. Sampling, sampling distributions, standard error and the Central Limit Theorem

Sources: Lecture 7 slides [L7], Lecture 7 videos (two transcripts) [L7 video 1, L7 video 2], Seminar 6 slides and questions [Sem6]. Slide numbers are PDF page numbers. Lines marked "Lecturer:" condense what was said on the videos.

Related files: `07-confidence-intervals.md`, `08-hypothesis-tests.md`.

## 0. The one idea that drives this whole block

Take a sample and you get an estimate. Take another sample and you get a slightly different estimate [L7 slide 4]. Everything that follows (standard error, confidence intervals, p values) is a way of measuring how much estimates move from sample to sample.

Lecturer: this is a tricky topic for most people. Give it time and work through the seminar examples; it will click [L7 video 2].

## 1. Population and sample [L7 video 1]

### What they are
- **Population**: the complete set of objects of interest. Objects can be people, cars, companies, students, cats. Examples: cars registered in the UK in 2025, companies in Coventry, students taking this module.
- **Sample**: a selection of objects from the population of interest.
- **Parameter**: a measure of the population (mean, variance, standard deviation, proportion). Usually unknown. The Normal distribution has two parameters, mean and variance (or standard deviation).
- **Statistic**: a measure computed from the sample (sample mean, sample standard deviation, sample proportion).
- **Inference**: using sample statistics to estimate population parameters.

Memory hook: **p**arameter goes with **p**opulation, **s**tatistic goes with **s**ample.

### Why sample at all
It is rarely possible to collect information on every member:
- the population is too large;
- members are too scattered (for example people with a rare condition);
- time or budget limits make it too slow, expensive or impractical;
- often the total population is unknown (there is no register of all pet owners).

### Define the population precisely
Lecturer: "What proportion of young people smoke?" is too vague. What age is "young" (under 16)? Which place (UK, Coventry)? What counts as smoking (daily, a number of cigarettes a day, social smoking at parties)? [L7 video 1]

### Representativeness
The sample must mirror the population. If the population is under 16s in the UK, a sample from another country, of 17 to 18 year olds, or taken only from Coventry, does not represent it.

Lecturer: representativeness and sample size both matter. If the sample is unrepresentative, a very large sample size does not rescue it [L7 video 2].

## 2. Sampling methods [L7 video 1]

| Method | Definition | Consequence |
|---|---|---|
| Random sampling | Each member of the population has a non-zero chance of being selected; selection is tied to probability | The preferred approach |
| Simple random sampling | Every member has an **equal** chance of being selected, and members are selected independently | The most basic form; easy to understand, hard to implement |
| Non-random sampling | Members are selected in some systematic or non-random way, for example **convenience sampling** (your own classmates, volunteers) | Strictly, you cannot evaluate how precise the estimates are or whether the sample is biased |

How to draw a simple random sample: names in a hat, or give everyone a random number with statistical software and take the first five.

Lecturer: in practice research often ends up with non-random samples. Still sample, try to get as close to random as you can (for example link with universities in London and Scotland as well as your own), and be honest and transparent about the limits on generalising to the population [L7 video 1].

**Exam use:** when critiquing a claim, ask "Who was sampled, how, and which population do they represent?"

## 3. Sampling distribution

### Definition
The **sampling distribution** of a statistic (mean, variance, proportion, and so on) is the distribution of that statistic over **all possible samples of a given size** from the population [L7 video 2].

For the mean: imagine drawing sample after sample of 100 women, computing each sample mean (162 cm, 165 cm, 163 cm, ...), and drawing a histogram of those means. It is theoretical: you could never take all possible samples in practice.

### The heights demonstration [L7 video 2]
Research question: how tall are women in England aged 25 to 34?

One random sample of 100 women gave: distribution roughly Normal, mean 164.98 cm, variance 103.89, standard deviation 10.19 cm (standard deviation has the same unit as the variable).

To show how sampling distributions behave, the lecturer then **assumed** a population mean of 164 cm, population standard deviation 7 cm and Normal population heights. In real life you do not know these; that is why you sample. He drew 100 samples at each sample size:

| Sample size | Shape of the histogram of sample means | Centre | Spread |
|---|---|---|---|
| 4 | Roughly symmetric, roughly Normal | about 164 | wide: means from about 155 to 173 cm |
| 20 | Closer to Normal | 164 | narrower |
| 100 | Closer still | 164 | very narrow |

(The transcript says "the centre is around 100" for n = 100; in context this is a slip or transcription error for 164.)

Theoretical spreads under those assumptions (our calculation, σ/√n): 3.5 cm, 1.57 cm, 0.7 cm.

Two conclusions:
1. The sampling distribution of the mean is **centred on the true population mean**. On average, the sample mean equals the population mean.
2. Its **spread decreases as sample size increases**, so the estimate becomes more precise.

## 4. Standard error

### What it is
The **standard error (SE)** is the standard deviation of a sampling distribution. The standard error of the mean is written SEM. It measures how far a sample estimate typically is from the parameter. Smaller SE means a better, more precise estimate. Reports and papers usually quote it next to the estimate.

### Formulas
```
SEM = σ / √n          (σ known: population standard deviation)
SEM ≈ s / √n          (σ unknown: use the sample standard deviation s)

SEP = √( p(1 − p) / n )              (true proportion p known)
SEP ≈ √( p̂(1 − p̂) / n )             (p unknown: use the sample proportion p̂)
```
| Symbol | Meaning |
|---|---|
| σ | population standard deviation (usually unknown) |
| s | sample standard deviation |
| n | sample size |
| p | population proportion |
| p̂ | sample proportion ("p hat") |

These SE formulas are **not** on the exam formula sheet. Learn them or put them on your own notes [L10 slides: a formula missing from the booklet is one you need to learn].

### Why it works (intuition)
- √n in the denominator: averaging more observations lets high and low values cancel, so the mean is steadier. To halve the SE you need four times the sample size (this follows from the formula).
- s in the numerator: a more variable population gives a less reliable mean.
- As n becomes extremely large, SEM approaches zero [L7 video 2].

### Standard deviation and standard error: the classic confusion
| | Standard deviation | Standard error |
|---|---|---|
| Describes | spread of **individual observations** | spread of a **statistic** across samples |
| Question answered | How different are women's heights from each other? | How far might my sample mean be from the true mean? |
| As n grows | settles around σ | shrinks towards 0 |

### Worked example
Heights: s = 10.19, n = 100.
1. SEM = s/√n = 10.19/√100 = 10.19/10 = **1.019 cm** [L8 video 1].
2. Sentence: "Sample means based on 100 women would typically differ from the true average height by about 1 cm."

## 5. The Central Limit Theorem (CLT) [L7 slide 6; Sem6 slide 2]

1. Means of random samples from **any** distribution (Normal or otherwise) follow an approximately Normal distribution provided the samples are sufficiently large.
2. A mean is a sum divided by n, so the CLT also applies to **sums**.
3. A sample proportion is the sum of the 1s divided by n, so the CLT applies to **proportions**.
4. The mean of a sample from a Normal population with **known** variance is Normal even when n is small.
5. The mean of a sample from a Normal population with **unknown** variance follows a **t distribution** when n is small.

So, with X̄ the sample mean and µ the population mean:
```
X̄ ~ N( µ , σ²/n )          approximately, for large n (or exactly, for a Normal population)
p̂ ~ N( p , p(1 − p)/n )     approximately, for large n and p not near 0 or 1
```

### How large is "large"?
- Means: n ≥ 30 (rule used on the slides) [L7 slide 7].
- Proportions: n ≥ 30 and the proportion not too close to 0 or 1 [L7 slide 7]; rule of thumb np > 5 **and** n(1 − p) > 5 [L8 video 2; Sem6 Q1].

### Common traps
- The CLT is about the distribution of the **sample mean**. It does not turn skewed raw data into Normal data.
- A large n does not fix a biased sample.
- With a small sample from a non-Normal population, neither route above gives you Normality.

### The jelly bean illustration [L7 slides 16 to 22]
452 Business Statistics students guessed the number of beans in a jar. The histogram of guesses is strongly right skewed (most guesses a few hundred, a long tail to about 6,000). The distribution of the **mean** of a sample of N = 250 guesses is nevertheless bell shaped, centred on µ = 743.5 with SE = σ/√n = 58.13.

One sample gave X̄ = 696.04. "Is that close enough to the real mean?" Look at the range holding 95% of the sampling distribution. In reality µ is unknown, but we can list all values of µ for which our estimate would fall inside that 95% range: that list is the 95% confidence interval. Our calculation: 696.04 ± 1.96 × 58.13 = (582.1, 810.0), which contains 743.5. The full argument is in `07-confidence-intervals.md`.

## 6. Probability questions using a sampling distribution

Method:
1. State the sampling distribution (mean and SE) and why it is Normal.
2. Standardise: z = (value − centre) / SE.
3. Use the Standard Normal table, which gives the area to the **left** of z.
4. Answer in a sentence.

Trap: using σ (or √(p(1−p))) as the denominator when the question is about a **sample** mean or proportion. Divide by √n.

## 7. Seminar questions

### Sem6 Q1: council tax [Sem6 Q1; Sem6 slides 4 to 13]
**Question.** A large survey says 75% of residents in England are unhappy with the amount of council tax they pay. A random sample of 100 residents is taken (each is either happy or unhappy).
a) What is the mean of the distribution of the sample proportion who are unhappy?
b) What are the variance and standard error of the sample proportion?
c) What is the probability that the sample proportion exceeds 0.8?

#### Solution
Check: np = 100 × 0.75 = 75 > 5 and n(1 − p) = 100 × 0.25 = 25 > 5, so the sampling distribution is approximately Normal.

a) The sampling distribution is centred on the true proportion: **mean = 0.75**.

b) SEP = √(0.75 × 0.25 / 100) = √0.001875 = **0.0433**. Variance = SEP² = **0.001875**.

c) z = (0.8 − 0.75)/0.0433 = 1.15. P(Z > 1.15) = 1 − 0.8749 = **0.1251**, about 13%.

Interpretation: if 75% of all residents are unhappy, about 1 random sample of 100 in 8 would show more than 80% unhappy.

Checks: the printed solution document gives Φ(1.15) = 0.8746 while still reaching 0.1251. The table value is **0.8749** (as on the seminar slide). Without rounding z (1.1547) the probability is 0.1241.

### Sem6 Q5: study hours [Sem6 Q5]
**Question.** Times spent studying by accountancy students in the week before professional exams are Normal with standard deviation 8 hours. A random sample of 4 students is taken to estimate the population mean.
a) What is the probability that the sample mean exceeds the population mean by more than 2 hours?
b) What is the probability that the sample mean differs from the population mean by more than 4 hours?
c) A second independent random sample of 10 students is taken. Without calculating, would the probabilities in (a) and (b) be higher, lower or the same?

#### Solution
X = study time, X ~ N(µ, 8²). The population is Normal with known σ, so X̄ is Normal even with n = 4: X̄ ~ N(µ, 64/4) = N(µ, 16), so SEM = 4.

a) P(X̄ − µ > 2) = P(X̄ > µ + 2). z = (µ + 2 − µ)/4 = 0.5. P(Z > 0.5) = 1 − 0.6915 = **0.3085**.

b) "Differs" means either direction: P(X̄ − µ < −4) + P(X̄ − µ > 4). z = 4/4 = 1. P(Z > 1) = 1 − 0.8413 = 0.1587, doubled by symmetry = **0.3174** (0.3173 unrounded).

c) **Lower** for both. A bigger sample gives a smaller SE, so the sample mean is less likely to stray far from µ. Check shown in the solution: X̄ ~ N(µ, 6.4), z = 2/√6.4 = 0.7906, probability 1 − 0.7852 = 0.2148 (exact 0.2146, a rounding difference). Our figure for (b) with n = 10: 0.1138.

Exam note: µ cancels, so you never need its value. "Exceeds" is one tail; "differs from" is two tails.

## 8. Quick self-test
1. Define sampling distribution in one sentence.
2. Why does the SE of the mean fall as n rises, while the standard deviation of the data does not fall?
3. A sample of 4 comes from a skewed population. Can you treat X̄ as Normal? (No: the CLT needs a large sample, and the population is not Normal.)
4. A newspaper surveys 100,000 of its own readers about tax. What limits the conclusion? (Representativeness; size does not remove bias.)
