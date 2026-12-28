# Data collection, sampling and the Central Limit Theorem

Source: [L6] Lecture 6 (slide = PDF page). The past exam question in the same lecture is in 04-distributions.md, section 6.

Route of the lecture [slide 6]: data (collection and sampling), then distributions (types), then the Central Limit Theorem (going from the sample to the population).

## 1. Why we sample [slides 8 to 10]
We want to know things such as: the most important issues facing the UK, Britain's mood, attitudes towards refugees (the slide shows YouGov and Natsal 3 graphs). We are interested in the whole UK population, we cannot ask everyone, so we sample. Going from the sample to a conclusion about the population is **inductive inference**.

**Sampling variability** [slide 5]: an estimate such as a mean or proportion differs from sample to sample.

## 2. The chain of inference [slides 11, 14]
Data → sample → study population → target population.

| Term | Meaning |
| --- | --- |
| Target population | the population we are interested in |
| Study (accessible) population | the population we are studying or have access to |
| Sample | the part actually observed |
| Data | what was recorded from the sample |

Based on the sample we make a guess about the distribution of the population.

Each step can fail. Ask: do the data measure what was meant? Does the sample reflect the study population? Is the study population like the target population?

## 3. Representativeness and random sampling [slide 12]
For a sample to reflect the population accurately it has to be **representative**. The way to achieve this is **random sampling**.

- Why it works: chance, rather than anyone's choice, decides who is included, so there is no systematic tendency to pick a particular kind of person.
- **Self-selection** (a failure of random sampling): the decision to take part may be correlated with the variable of interest.
- **Survivor bias**: conclusions drawn from the "surviving" observations only, for example looking only at successful start-ups or successful people.
- Trap: a large sample does not cure either bias. It gives a more precise estimate of the wrong quantity (reasoning from the definitions above).

## 4. No data are perfect [slide 13]
No data collection or sampling is ever perfect. That does not mean you cannot trust any data. Most studies and surveys are aware of these problems and address them as best they can. Statistics helps to attenuate some of the issues with sampling.

**Critique paragraph template:** "The study observed [sample] drawn from [study population], but the claim is about [target population]. Participants [were randomly selected / chose to take part], so [bias and its likely direction]. The finding is informative for [group]; extending it further needs caution."

## 5. Central Limit Theorem (CLT) [slides 15 to 25]
**Question:** what if the sample distribution is not nice and well-behaved?

**Statement** [slide 16]: the means of random samples from **any** distribution, Normal or otherwise, follow an approximately Normal distribution, so long as the samples are "sufficiently large".

For samples of size n from a population with true mean μ and true SD σ [slide 18]:
- the mean of the sample means is the true mean μ;
- the **standard error** (SD of the sample means) is **SE = σ / √n**;
- the shape is approximately Normal when n is big enough.

Intuition: in a sample, unusually high and low values tend to offset each other, so means bunch around μ more tightly as n grows. The √n means that halving the SE needs four times the sample.

**Simulation** [slides 17 to 24]: 452 students guessed the number of jelly beans; the guesses are strongly right-skewed with a long tail. Imagine we can only sample from them. Draw a random sample of size n, take its mean, repeat 10,000 times, and plot the means.

| n | Shape of the sample means (from the graphs) |
| --- | --- |
| 2 | still strongly skewed |
| 10 | less skewed, Normal curve still fits poorly |
| 50 | close to Normal, slight right skew |
| 250 | very close to Normal |

At n = 250: mean of the means 743.3 against a true mean of 743.5; simulated SE 58.1 against a true SE of 58.13. (This implies σ of about 919, since 58.13 × √250 = 919; σ is not printed on the slide.)

**Why we need it** [slide 25]: many real distributions are not "nice"; the CLT lets us work around this. With large enough samples we can assume properties of the sample mean (and its standard deviation). Hypothesis testing relies on this "trick" to draw conclusions about sample means.

**Worked example using the slide figures** (arithmetic added here): with σ = 919 and n = 250, about 95% of sample means fall within 743.5 ± 1.96 × 58.13 = 629.6 to 857.4.
In a sentence: "Individual guesses vary enormously, but the average of 250 random guesses usually lands within about 114 of the true average."

**Traps**
- The CLT is about sample **means**. A large sample does not make the raw data Normal.
- SD describes spread of individuals; SE describes spread of an estimate.
- It assumes random samples; it does not repair self-selection or survivor bias.
- "Sufficiently large" depends on how skewed the data are: the lecture gives no fixed number.
- The theorem describes how means behave over many samples; any one sample mean can still miss μ.
