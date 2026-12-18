# IB1500 Individual Assignment: detailed essay outline (steps 0 and 1 of system-wbs)

Status: plan only. No sentence of the essay is drafted. Numbers come from the student's Excel (file saved 18 Dec 2026, 16:27, recalculated in LibreOffice, V4). Four items still depend on the final Excel upload (see section 9).

Verification of inputs read in this session: assessment brief (all 9 pages, V3), project template docx (V3), project example PDF (all 11 pages, V3), my.wbs marking criteria PDF (V3), Week 10 "Writing about data" (V3), Cohort Feedback 24-25 (V3), Week 4 infographic activity (V3), Datasets Description (V3), toolkit guides 1 (comprehension), 2 (analysis), 3 (critical evaluation), 4 (academic writing) and argument rules (read for structure, V3).

## 0. Decoded brief

| Part | Words from the brief | What it means for the essay |
|---|---|---|
| Main command | "analyse a dataset using the knowledge acquired in the module" | Every method must come from the module and be justified by the data type |
| Sub-commands | calculate, test, estimate, describe, summarise, "comment on the quality of your data and how your conclusions are affected" | Each section ends with what the result means, not only the number |
| Content words | Music dataset (Rolling Stone 500 albums), five variables, CI, t-test, chi-square, multiple regression, infographic | Five variables: Wks on Billboard, Age (continuous), Album Genre, Artist Gender (categorical), Max RS Rank (dependent variable) |
| Limiting words | 3,000 words, two files, Harvard footnotes, Section 2 has no formulas, hypotheses written before the regression | Hard limit, excess is not marked |
| Audience cue | "advice you would give to the firm/person of interest" | Name one stakeholder: a record label deciding which genres to back |

Word-count rules (brief p.2, p.8): counted are section and subsection names, footnotes, numbers in the text. Not counted: text and numbers in tables and on graphs. The brief lists infographic text in both lists and Section 5 says it does not count. Plan: infographic text at most 80 words, so the result is safe either way. The count goes at the top of the essay. Excess words are not marked, so the end of the essay (Conclusion and Infographic) is the part at risk. Target 2,880 words, leaving about 120 words of margin.

Structure rule: the brief wins over the template. The brief has Section 4 Conclusion and Section 5 Infographic. The template has no Conclusion and calls the infographic Section 4. The template also numbers the relationships subsection "1.2.3", which becomes 1.3.3.
Action for the Excel: rename the tab `Section 4 Infographic` to `Section 5 Infographic`, so the Excel follows the essay structure (brief p.2).

## 1. Criteria and the target band

Criteria in the my.wbs table for this module: Comprehension, Analysis, Critical Evaluation. There is no reflection criterion. The brief also says an essay without the Excel file gets "lower marks on the Technical Capability component", a name that is not in the table. Treat the Excel as evidence for Comprehension and Analysis.

Correction to my earlier note: the my.wbs table includes the 100 and 94 bands. 94 is the band called "Exceptional work of the highest quality".
- Comprehension 94: an exemplary command, beyond expectations for the level.
- Analysis 94: a completely focused and logical answer, very accurate portrayal of concepts, wide and varied evidence.
- Critical Evaluation 94: an exemplary ability to evaluate and synthesise relevant arguments, debates and interpretations, with a highly developed capacity for original thought.

No outline can promise 94. These are the concrete moves that match each descriptor:

| Criterion | Move built into the outline |
|---|---|
| Comprehension | Each method matches its data type. Terms are used precisely: symmetric is not the same as normal, overlapping CIs mean the difference could be sampling error, a non-significant coefficient is not an effect. Every number traces to a visible Excel formula. |
| Analysis | Every subsection runs question, method, numbers, meaning, advice. Evidence is wide and varied: descriptives, two CIs, t-test, chi-square, regression, plus three robustness checks. The same story runs through all sections. |
| Critical Evaluation | The "debates" are competing readings of the same data. Point-counterpoint (toolkit 4.5) between complete-case results and the robustness checks. Synthesis in Section 4. Original thought: selection into the Rolling Stone lists, non-random missing data, and a model that does not predict out of sample. |

## 2. Thread of the argument (the one idea all sections serve)

Question that organises everything: which albums do critics rank highest, and does that ranking line up with commercial success (weeks on Billboard)?

Answer to defend (thesis, to be checked at drafting against the numbers): in this dataset critical rank has only a loose link with commercial longevity and with artist traits. Genre shows the most signal (chi-square p=0.033), and no single predictor is reliably strong (R-squared 2.4%). The sample is selected (every album is already on a Rolling Stone list), so the results apply to ranked albums only.

The infographic uses Option A, which is the same question, so Sections 1 to 5 tell one story.

## 3. Word budget

| Part | Words | Main criterion |
|---|---|---|
| Word-count line | 10 | none |
| Section and subsection names, "Question:" and "Why should you care?" labels | 90 | none |
| Footnotes (data source plus extras sources, 5 to 6 notes) | 110 | Comprehension |
| 1.1 Data description | 270 | Comprehension, Critical Evaluation |
| 1.2 Data cleaning | 140 | Comprehension, Critical Evaluation |
| 1.3.1 Continuous variables | 240 | Comprehension, Analysis |
| 1.3.2 Discrete variables | 140 | Comprehension, Analysis |
| 1.3.3 Relationships | 220 | Analysis |
| 2.1 Confidence intervals | 170 | Analysis |
| 2.2 t-test (with one bootstrap sentence) | 200 | Analysis, Critical Evaluation |
| 2.3 Chi-square | 180 | Analysis |
| 3 Question and hypotheses | 170 | Comprehension, Analysis |
| 3.1 Results, five coefficients | 275 | Analysis |
| 3.1 Overall, worked example, fit, next steps | 200 | Analysis, Critical Evaluation |
| 3.1 Robustness (validation, imputation) | 80 | Critical Evaluation |
| 4 Conclusion: summary | 150 | Analysis, Critical Evaluation |
| 4 Conclusion: data quality and limits | 170 | Critical Evaluation |
| 5 Infographic: question, caption | 40 | Analysis |
| Total | 2,855 | |

## 4. Section-by-section outline

Format for each paragraph: Point (first sentence), Evidence (number and Excel location), Meaning, Link. Paragraphs follow PEER (toolkit 3.6 and 4.5). Signposting phrases come from toolkit Table 4.5.1 and Example 3.6.1.

### Section 1: Data

**1.1 Data description (270 words). Answers the three template questions.**
- P1 (Comprehension). Observational, secondary data on the albums in Rolling Stone's three lists of the 500 best albums (2003, 2012, 2020). Authors Dalla Riva and Daniels, licence CC BY 4.0 (footnote 1, needs year and title from the source page). Table 1: variable, what it measures, details, type, for the ID and the five variables.
- P2 (Comprehension, Critical Evaluation). Five short bullets: how each variable was measured and whether that is a good measure.
  - Wks on Billboard: weeks on the Billboard 200, a US chart, so it depends on market and era.
  - Age: age at release, an average for bands, so a band's value hides differences between members.
  - Album Genre: assigned category, with subjective boundaries.
  - Artist Gender: three levels (man, woman, mixed).
  - Max RS Rank: the best of three rankings, 1 is best, so lower numbers are better. Taking the best list favours albums that appear on any list.
- P3 (Critical Evaluation). Population and special features: critics' choice of the best albums, so the sample is not all albums. Results apply to albums already judged as notable, and probably to Western popular music of the period covered.

**1.2 Data cleaning (140 words). Tables 2 and 3.**
- Number of duplicates stated explicitly, with how conflicting IDs were resolved.
- Action summary as bullets (duplicates removed, invalid values handled, spelling made consistent).
- Table 2: 697 observations before, 686 after, 1.58% loss.
- Table 3: missing data and issue per variable (missing counts 114, 4, 164, 11, 7: map each to its variable from the Excel table when drafting).
- Missing-data pattern (brief p.5): say what was done and whether it could bias results. Forward link: the regression uses 426 complete cases out of 686, a loss of 38% at that stage, which Section 3 and Section 4 return to. This is a Critical Evaluation point and must be stated here.

**1.3.1 Continuous variables (240 words). Table 4, Figures 1a to 1c.**
For each of Wks, Age, Max RS Rank: skew from mean against median, mean or median as the typical value, closest theoretical distribution, central 50% (Q1 to Q3), typical value.
- Wks (n 572): mean 64.27, median 44.5, mode 19, SD 75.14, Q1 20.25, Q3 81, min 1, max 741. Right skew, so the median represents the centre. Resembles a Poisson-type shape with a long tail (say "resembles", with the caveat that the spread is wider than a Poisson).
- Age: mean 29.66 (add median, SD, Q1, Q3 from Table 4).
- Max RS Rank (n 679): mean 244.25. A bounded rank from 1 to 500 resembles a uniform distribution. Check against Figure 1c at drafting.
- One sentence on what the Wks tail means: a few albums stay on the chart for years.

**1.3.2 Discrete variables (140 words). Table 5, Figures 2a and 2b.**
- Genre counts 176, 144, 86, 61, 58 for Soul/Blues/Jazz, New Wave/Indie Rock, Country/Rock n' Roll, Hip-Hop/Rap and Other (confirm order against Table 5). Report absolute counts with percentages, top category first.
- Gender: man 513, woman 100, mixed 63. Women are about 15% of albums with a gender recorded.
- Meaning: the list reflects who was recorded and canonised, so representation differs from rank (link to 2.1).

**1.3.3 Relationships between variables (220 words). Table 6, Table 7, Figures 3a to 3c, 4a and 4b.**
- Three correlations, one sentence each with strength and a reason: Rank and Wks r=-0.10, Rank and Age r=0.06, Wks and Age r=-0.08. All negligible.
- Average Max RS Rank by genre (233.5, 270.0, 226.2, 214.8, 283.5) and by gender (man 239.0, woman 262.9, mixed 262.4), with the direction explained (lower is better).
- Meaning: no pair is strong, so the regression will start from weak signals.

### Section 2: Confidence intervals and hypothesis tests
No formulas in this section. Each subsection: Question, method in one sentence, statistic and p-value, meaning, "Why should you care?" with advice to the label.

**2.1 Confidence intervals (170 words). Figures 5 and 6.**
- Question: do albums by women rank differently from albums by men?
- Mean Max RS Rank: men 239.0, 95% CI [226.4, 251.6], n 509; women 262.9, 95% CI [234.5, 291.4], n 100. The intervals overlap, so the difference could be sampling error.
- Share of albums in the top half (rank 250 or better): men 53.8% [49.5, 58.2], women 48.0% [38.2, 57.8]. Overlap again.
- Why care: no reliable ranking gap. The gap is in representation (about 15% of albums). Advice: a label looking for under-represented acts should look at supply of women artists, because the rank data gives no evidence that they are rated lower.

**2.2 t-test (200 words). Figure 7.**
- Question: do Hip-Hop/Rap and New Wave/Indie Rock albums stay on the Billboard 200 for a different number of weeks?
- Welch two-sample test: 85.56 against 57.60 weeks, difference 27.96, t=1.80, df=73.07, p=0.076. Not rejected at 5%. Same variable across two groups, so like with like.
- Counterpoint (point-counterpoint, toolkit 4.5): the t-test assumes a well-behaved mean, and Wks has a long right tail. Without values above the 99th percentile the test gives t=1.07, p=0.285. A bootstrap (extra, with permission) gives a 95% interval for the difference of 0.59 to 61.67, which excludes zero. Synthesis: the evidence leans towards a gap but depends on a handful of very long chart runs. This sentence is the Critical Evaluation core of Section 2.
- Why care: advice, a label should not pick between these genres on chart longevity alone.

**2.3 Chi-square (180 words). Table 8.**
- Question: is the genre mix different in the top half and the bottom half of the ranking?
- Two-sample test: chi-square 10.49, df=4, p=0.033, rejected at 5%. Proportions in the top half: Hip-Hop/Rap 63.9%, Country/Rock n' Roll 58.8%, Soul/Blues/Jazz 54.5%, Other 48.3%, New Wave/Indie Rock 42.9%.
- One-sample sentence: genres are not equally common, chi-square 105.41, df=4, p<0.001 (176 against 58 albums).
- Count rule (cohort feedback, about 20): checked in the notes, smallest observed count 22 and smallest expected count 27.55 (n = 520), so the rule holds. Say so in one clause.
- Why care: advice for a curator or label, which genres the critics favour. Association, not cause.

### Section 3: Regression analysis

**3 Question and hypotheses (170 words). Written as if before running (they were).**
- Question: which album characteristics are associated with a better Max RS Rank?
- Dependent variable: Max RS Rank (lower is better). Five independent variables, one sentence each with reason and predicted sign:
  - Wks on Billboard, negative (commercial success goes with a better rank).
  - Age, positive (older artists rank worse).
  - Woman, positive (women's albums rank worse than men's and mixed, reflecting historical bias).
  - Hip-Hop/Rap, negative (critics rate the genre highly).
  - New Wave/Indie Rock, positive (ranks worse than the other genres).
- Reference group: men and mixed, and the other genres. Source: `ib1500/music/regression-hypotheses.md`.

**3.1 Results (275 + 200 + 80 words). Table 9, Figure 8.**
For each variable, in this order: significant or not, predicted or not, coefficient with t and p, meaningful or not, why. A non-significant coefficient is reported as "no detectable relationship", not explained as an effect (cohort feedback).
- Wks: b=-0.178, p=0.082. Sign as predicted, not significant at 5%, significant at 10%. 100 more weeks go with a rank about 18 places better.
- Age: b=0.887, p=0.388. No detectable relationship.
- Woman: b=16.37, p=0.423. No detectable relationship.
- Hip-Hop/Rap: b=-15.50, p=0.486. No detectable relationship.
- New Wave/Indie Rock: b=33.35, p=0.055. Sign as predicted, significant at 10% only.
- All five signs match the predictions, no coefficient reaches 5%.
- Each bullet ends with one "Why?" conjecture of one sentence.
- Overall (brief p.7): R-squared 2.4% (adjusted 1.3%), F p=0.066, 426 observations. Worked example: a man, 100 weeks, age 30, New Wave/Indie Rock gives 217.76 - 0.178x100 + 0.887x30 + 33.35 = 259.9.
- Fit and next steps: 97.6% of the variation is unexplained, so the model is a weak way to understand rank. Next steps use variables already in the dataset that were not selected: Release Year, Peak Billboard Position, Member Count, Debut and Album.
- Robustness (80 words, extras with permission, cuttable as one block):
  - Validation: 70/30 split, out-of-sample R-squared -4.3% (RMSE 144.1 against 141.1 for the mean), so the model does not predict better than the average.
  - Imputation: with 679 albums, Wks b=-0.173, p=0.028 and New Wave b=38.3, p=0.0065. Complete-case analysis lost about 250 albums and power. The imputation assumes data are missing at random.
  - Synthesis (Critical Evaluation): the two checks point in opposite directions on significance, and the same checks agree on weak prediction.
- Assumption check (about 85 words, checked on the 426 cases by recalculation): residual mean 0, median -7.3, SD about 147, skew 0.13 but flat-topped (excess kurtosis -1.16), so symmetric and not normal. Residual SD by thirds of the predicted values 149.1, 143.4, 149.2 (no funnel). Largest correlation between two predictors -0.23 (Hip-Hop/Rap and New Wave/Indie Rock). Mean residual near 0 across Wks bands. No single album drives the fit (largest Cook's distance 0.08, my own check). Possible dependence between albums by the same artist is a limitation (conjecture). The claim that p-values stay approximately reliable with a large sample needs a verified source (Lumley et al. 2002 is a candidate).

### Section 4: Conclusion (320 words)
- Paragraph 1 (150): one summary sentence from each of descriptive statistics, CIs, hypothesis tests and regression, then one take-away (the thesis in section 2).
- Paragraph 2 (170): data quality and effect on conclusions.
  - Selection: only albums already on Rolling Stone lists, so ranks are restricted to 1 to 500 and results apply to ranked albums.
  - Measurement: Max RS Rank takes the best of three lists, Wks comes from a US chart.
  - Missing data: not random according to the imputation result, so conclusions are less reliable for albums with missing weeks.
  - Possible omitted variables (Release Year), observational data so no causation, small subgroups (61 and 58 albums).
- Held back (needs permission): the risk of false positives when many tests are run (about 10 p-values), which would weaken the chi-square result. One sentence if approved.

### Section 5: Infographic (40 counted words plus the image)
- Image supplied by the student, made from Excel Section 5 tab: question as the title (Option A), 3 graphs (genre average rank with CIs, share in top half with CIs, weeks on Billboard for two genres with CIs), 3 to 5 key numbers.
- Key numbers: Hip-Hop/Rap 214.8 [177.7, 251.9] against Other 283.5 [245.0, 322.0]; top-half share 63.9% against 42.9%; weeks 85.6 [56.3, 114.8] against 57.6 [47.3, 67.9].
- Message to state honestly: genres differ a little in rank and the intervals overlap, so none is reliably ahead.
- Text at most 80 words, sources line, high image quality (cohort feedback), CIs drawn on the graphs.
- Essay text: the question, one caption sentence, and where the numbers are estimated (Excel tab).

## 5. Tables and figures map (must match the Excel titles)

| Essay | Content | Excel location |
|---|---|---|
| Table 1 | Variable definitions | Section 1 Data Cleaning, A4:D10 |
| Table 2 | Sample size and % loss | Section 1 Data Cleaning, A1:C2 |
| Table 3 | Missing data and issues | Section 1 Data Cleaning, A13:F19 |
| Table 4 | Continuous descriptives | Section 1 Descriptive Statistic, A1:J5 |
| Table 5 | Genre and gender counts | Section 1 Descriptive Statistic, A9:C24 |
| Table 6 | Correlations | Section 1 Descriptive Statistic, A26:D30 |
| Table 7 | Average rank by genre and gender | Section 1 Descriptive Statistic, A33:C44 |
| Table 8 | Genre by top half and bottom half | Section 2 Chi-Square |
| Table 9 | Regression results | Section 3 Regression, L16:Q22 |
| Figures 1a to 4b | Histograms, bars, scatters | Section 1 Descriptive Statistic |
| Figures 5 to 6 | CI charts | Section 2 CI |
| Figure 7 | t-test chart | Section 2 T-test |
| Figure 8 | Coefficients with 95% CI | Section 3 Regression |

Titles and numbers are confirmed against the final Excel before drafting.

## 6. Data-writing rules applied everywhere (Week 10 and the brief)

- Report absolutes with percentages, mean with 95% CI, t with df and p, chi-square with df and p, each coefficient with value and p, R-squared in %.
- Write `p<0.001` for very small values. Digits must serve a purpose (2 decimals for means, 3 for p-values).
- Titles that carry meaning. Figures with means or proportions carry CIs. Tables fit on one page.
- Active voice, first person, short sentences. No formulas in Section 2.
- Signpost every tension with the agreement and disagreement phrases of Table 4.5.1.

## 7. Debate map (toolkit template, adapted to data)

| Position | Evidence | Strength | Limit |
|---|---|---|---|
| Genres differ in chart longevity | t-test p=0.076 (rejected only at 10%), bootstrap interval excludes 0 | Direction consistent in both | The t-test does not reject at 5%, and the gap depends on a few very long chart runs |
| Wks and genre explain rank | Regression R-squared 2.4%, Wks p=0.082, New Wave p=0.055 | Signs match the predictions | Not significant at 5%, out-of-sample R-squared -4.3% |
| Missing data lowered power | Imputed models give p=0.028 and p=0.0065 | Uses all 679 albums | Assumes missing at random |
| Judgement | Genre shows the most signal, no reliable predictor | | |

## 8. Pipeline for the rest of the work

1. Step 2, sources: open the dataset page (year and title for footnote 1). Verify three extras sources before citing (Rubin 1987 on multiple imputation, Efron and Tibshirani 1993 on the bootstrap, James, Witten, Hastie and Tibshirani on validation). Anything unverified stays out. Course materials count as the module's own, cited only where the student cites them.
2. Step 3, evidence cards: each number is a card with Excel cell, V4 by recalculation.
3. Step 4, draft in this order: 1.1 and 1.2, 1.3, 2.1 to 2.3, 3, 4, 5. The student checks each block against the Excel before the next one.
4. Step 5, stress-test with `critical-thinking-logical-reasoning` and `argument-rules.md` (Rules 3, 7 to 11 on generalisations and statistics, 13 and 14 on sources).
5. Step 6, `no-ai-slop` then `humanizer`, then a re-check of numbers and word count.
6. Step 7, audit with `templates/criteria-self-check.md` and `templates/paragraph-self-check.md`.
7. Step 8, AI use note: skills invoked, what each did, and the beyond-module topics (validation, bootstrap, imputation) with the student's permission.

## 9. Items that block drafting

1. Upload the final saved Excel (needed for table titles, the chi-square expected counts, Age and Rank descriptives, and the numbers in Table 1 and Table 3).
2. my.wbs page on generative AI: the student reads it and tells me what it permits.
3. Rename the Excel tab to `Section 5 Infographic`.
4. Residual columns and Figures 9a and 9b in the Excel (OPTIONAL, guided build in progress).
5. Permission decision on the multiple-tests sentence (held back).
