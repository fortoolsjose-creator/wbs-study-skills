# IB1500 draft grade, 28 December 2026

Draft graded: your Google Doc "Section 1 Data" (same text as pasted), checked against Music-Dataset.xlsx.

## Grade

These are my estimates against the my.wbs band descriptors. I assumed the three criteria weigh the same, which I could not confirm.

| Criterion | Written parts today | Reason |
|---|---|---|
| Comprehension | 52 | Right methods and mostly right numbers. Key test decisions are stated backwards in 2.2 and 2.3. |
| Analysis | 55 | Clear question-by-question structure. Contradictions, repeated sentences and gaps break the logic. |
| Critical Evaluation | 62 | Your best area: selection, missing-data check, trimmed test, bootstrap, honesty about hypotheses 4 and 5. Several of these are left unfinished. |
| **Overall** | **55 (mid 2:2)** | |

- Submitted exactly as it is (no conclusion, placeholders, no footnotes): about **48**.
- With the errors in list A fixed, Sections 4 and 5 written and the text cut to the limit: about **65 to 68 (2:1)**.
- A low First (74) also needs tight interpretation in every section and verified sources in footnotes.

| Section | Estimate | Main reason |
|---|---|---|
| 1.1 Data description | 52 | "ADD EXAMPLE", "REDO", duplicated words |
| 1.2 Cleaning | 65 | Strong missing-data check; one broken promise |
| 1.3 Descriptives | 55 | Template items missing per variable |
| 2.1 Confidence intervals | 58 | No "Why should you care?" or advice |
| 2.2 t-test | 42 | Decision rule reversed, two false statements |
| 2.3 Chi-square | 52 | Main conclusion reversed |
| 3 Regression (written part) | 65 | Sound reporting; unfinished |

## A. Errors to fix first

| # | Where | You wrote | What the workbook shows / fix |
|---|---|---|---|
| 1 | 2.3 | "genre and top half are independent at 5%" | p=0.033, so you reject independence. Genre and top half are associated. |
| 2 | 2.2 | "I fail to reject the null hypothesis if the p-value is below 0.05" | You reject below 0.05. p=0.076 is above, so you fail to reject. |
| 3 | 2.2 | "there is a significant difference of 27.96 weeks" | The difference is not significant at 5%. |
| 4 | 2.2 | two albums "account for more than half of the weeks" | They have 575 and 557 of 5,048 weeks (22%). They account for more than half of the **gap** (28 falls to 11). |
| 5 | 2.2 | "contrasting their average Max RS Rank"; "As Table 7 shows" (for weeks) | The test compares weeks on Billboard. Table 7 holds ranks. |
| 6 | 2.2 | "at 5%, it is unlikely that it lasts longer" | A non-significant test shows no such thing. The sample mean is 28 weeks longer and the test cannot rule out chance. |
| 7 | 2.2 | bootstrap "0.69 to 61.67" | 0.59 to 61.67. |
| 8 | 2.1 | "5.8-place gap" | 5.8 percentage points. |
| 9 | 3.1 | "only 100 female albums" | The regression has 64 albums by women. 100 is the full file. |
| 10 | 3.1 | "17 places" | 17.8, so about 18. |
| 11 | 1.3.2 | mode is "men (75.9%) and women (14.8%)" | The mode is Man only. Add Mixed, 9.3%. |
| 12 | 1.3.3 | "r=0.06%", then the Age sentence again | r=0.06. Delete the repeat. |
| 13 | 2.3 | the 2020 re-vote is "not included in the data" | The 2020 list is one of your three lists. |
| 14 | 3 | Age: "voters may prefer newer artists" | Age is the artist's age at release. It does not measure how new the album is. |
| 15 | 3.1 | New Wave ranks worse because it is newer | Median release year is 1987 against 1972 for Soul/Blues/Jazz. Hip-Hop/Rap is newest (1997) and ranks best, so the reason is weak. |
| 16 | 3.1 | p=0.066 "if the true coefficient were zero, 7 out of 100 samples..." | "If all five true coefficients were zero, about 7 samples in 100 would give an F statistic at least this large." |

Suggested wording for 1, 2 and 6 (rewrite in your own voice):

> The test rejects independence at 5% (chi-square=10.49, df=4, p=0.033), so the share of albums in the top half differs across genres.

> Because p=0.076 is above 0.05, I fail to reject the null hypothesis. The sample gap is 28 weeks, and the data cannot separate it from chance.

## B. By criterion (system-wbs toolkit)

### Comprehension
Works: correct method for each question, Welch justified by unequal spread, count rule checked, negative coefficient explained.

Gaps in 1.3.1, which the class template asks for per variable:
- Wks: you never say the median is the typical value. A Poisson with mean 64 would have a standard deviation of about 8; yours is 75. Say it is right-skewed and far more spread than a Poisson.
- Age: no theoretical shape.
- Max RS Rank: no central 50% (118 to 371). Your reason for using the mean should be that mean and median are close (244 and 239).

### Analysis
Works: each test has a question; numbers sit next to claims; the thread "best genre, then longevity, then regression" is good.

- 1.2 says "WHAT DOES THIS MEAN?". Answer: albums with no Wks have a worse average rank, and the intervals do not overlap, so the missing values are unlikely to be random.
- 1.1: "the Max RS Rank produces three differently assembled rankings" is backwards. Three rankings produce Max RS Rank.
- 2.2: "Other genres are actually the worst" clashes with calling New Wave/Indie Rock the worst. Say "worst of the named genres".
- 3.1: Hip-Hop/Rap has no reason. Every variable needs one.
- 3 opens with "predict" and later says the model only describes. Ask "which characteristics go with a better rank?".

### Critical Evaluation
Works: you name selection, test whether missing weeks are random, rerun without outliers, separate statistical from practical importance, and admit you picked two genres after seeing the data.

- 1.2 promises "Section 3 evaluates the change in results". Section 3 does not. Your workbook has it: imputed model, 679 albums, Wks b=-0.173 (p=0.028), New Wave b=38.3 (p=0.0065). Add it or delete the promise.
- 2.2: the bootstrap interval excludes zero while the t-test does not reject. State both and say what you conclude.
- 3: no assumption check (residual shape and spread), no next variables, no "who would care".
- Original thought is what lifts the top bands: join selection, missing data and weak R-squared into one judgement in Section 4.

### Academic writing (affects all three; no separate mark)
- Delete every placeholder: ADD EXAMPLE, REDO, FRASE, WHAT DOES THIS MEAN?, TABLE, fn2, "- why should you care", "Adjustment-Meaning of the model...".
- "Suffice it to say" appears repeatedly. Cut it.
- Replace "female albums" with "albums by women". Use one name for each variable.
- "Grammar" should be "Spelling"; "rank starts at )" is missing the 1.
- "the album keeps the best score out the three lists best rank out of the three lists" is duplicated.
- The voice reads as yours; I found few AI-style patterns.

Reflection is not assessed.

## C. Still missing
- 2.1: "Why should you care?" with advice.
- Rest of 3.1: assumptions, limits, next steps.
- Section 4: conclusion (one statement per section, one take-away, data quality and limits).
- Section 5: title question and caption. Your Excel already has three graphs.
- Harvard footnotes (dataset, Billboard 2014, Rolling Stone 2020, any study), word count line, Table 9.

## D. Word limit
The draft is about **2,850 words**. Finishing it takes it to about **3,500** against a 3,000 limit. Cut 500 to 600: 2.2 has 427 words (target 200), 1.1 has 379 (270), 1.2 has 296 (200), 3.1 has 475 (350).

## E. Source and Excel checks
- **Schmutz and Faupel (2010), "1,503 albums" and "35% less likely": unconfirmed.** I could only confirm that the study exists and finds women disadvantaged. Open the full text through the Warwick library and check both figures, or delete them.
- "Tripled rap albums" and "more than 300 ballots": cite the Rolling Stone 2020 article and open it yourself.
- Excel: the infographic title has typos ("comercial hits `9weeks"); rename the tab to "Section 5 Infographic"; Section 2 CI W1:W13 still holds the difference test you declined; Table 1 says "average age if it is band", so say "average" in the essay too.
- The bootstrap goes beyond the module. Record it in your AI use note.

## What this grade rests on
- Marking table: `ib1500/marking-criteria.md` (my.wbs printout, 13 December), branch `claude/trusting-mendel-oe6q7h`.
- Brief: I did not find the brief itself in the repo or Drive. Requirements and the word limit come from the earlier checklist of it in `ib1500/essay/00-outline.md`, section 7C. Check the limit on my.wbs.
- Past papers: the ones in the repo are for IB1490. I used only their marking habit (decision, conclusion in context, chance caveat). The IB1500 project example served as the benchmark.
- Not seen: your essay's tables and figures as laid out in the document.

Skills used: system-wbs, critical-thinking-logical-reasoning, scientific-critical-thinking, no-ai-slop (style check). Numbers were checked against your workbook. External source check: abstract level only.
