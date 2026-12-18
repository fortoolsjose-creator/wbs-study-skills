# Source dossier: IB1500 individual assignment (Music dataset, Rolling Stone 500 lists)

Date of search and checks: 18 December 2026 (all "accessed" dates below). Mode: quick, WBS layer.
Tools: Firecrawl scrape and search only. Direct fetch (curl, WebFetch) was blocked by the session proxy for pubmed, pmc, tandfonline, amstat, rips-irsp, hastie.su.domains and clauswilke.com, so every page below was opened through Firecrawl. Queries contained only topic words. No personal data was sent.
Class files read first: assignment brief, Week 7 CI slides (image-only, no text layer), Week 8 worksheet, Week 9 worksheet, Week 10 "Writing about data", Cohort Feedback 24-25, Datasets Description, Excel file properties.

## Landscape summary

1. Overlap rule (essay 2.1). The professor's rule is the useful half: non-overlapping 95% CIs mean the difference is not sampling error (p < 0.05). The other half ("overlap means the difference could be chance") is only a rough guide. Greenland et al. (2016) say overlapping intervals can still give p < 0.05; Wilke (in-module reading) says overlap rules of thumb "are not reliable". Cumming and Finch (2005) give the "inference by eye" rules but I only read the abstract. Safe wording: overlap is inconclusive, so the Welch test (2.2) settles it.
2. Non-significant results (2.2, 2.3, 3). P > 0.05 is not "no effect". ASA statement principles 3 and 5 and Greenland misinterpretation 4 and 6 support this. This matches the professor's feedback that a non-significant coefficient gets no interpretation.
3. Regression (3). Lumley et al. (2002) support: large samples (n = 426) make t-tests and regression valid without normal data, and the real limit is whether the mean answers the question. ISLR gives the assumption list, but I could not open the textbook pages (see gaps).
4. Welch (2.2). Delacre et al. (2017): use Welch by default, skew matters mostly with very high skewness and kurtosis.
5. Chi-square (2.3). The professor says about 20, textbooks say 5. Campbell (2007) says 5 was arbitrary and 1 can be enough with the N-1 version. This opposes the module rule, so cite it only as a limit note.
6. Music context. Schmutz and Faupel (2010) support the gender result. The Rolling Stone pages give the exact list method and dates. Billboard (2014) gives the date the chart started counting streams, which hits "Wks on Billboard".
7. Extras (cuttable block). Sterne et al. (2009) V3 for multiple imputation and Rubin's rules. Efron and Tibshirani only V1. Out-of-sample validation: ISLR only V1.

## Verification summary

V3 (full text or full page read): Greenland 2016, Wasserstein and Lazar 2016, Delacre 2017, Sterne 2009, Wilke ch. 16, Rolling Stone 2020 article, Rolling Stone 2003 list page, Billboard 2014 = 8 sources.
V2 (abstract): Cumming and Finch 2005, Lumley 2002, Schmutz and Faupel 2010, Campbell 2007 = 4.
V1: Efron and Tibshirani, ISLR (authors' page; authors' Chapter 3 slides read, V3 for that one slide only).
V0: Music Dataset (module's own list). Nothing reached V4 (needs the student to confirm a passage).

---

## A. Reading confidence intervals and overlap

### A1. Greenland et al. (2016)
**Reference.** Greenland, S., Senn, S.J., Rothman, K.J., Carlin, J.B., Poole, C., Goodman, S.N. and Altman, D.G. (2016) 'Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations', *European Journal of Epidemiology*, 31(4), pp. 337-350. doi:10.1007/s10654-016-0149-3. Accessed 18 December 2026. (Issue number 4 is from my memory of the journal; the PMC page gave volume 31 and pages 337-350 only. Drop the issue if you want to be safe.)
**Verification.** V3. Opened the full text at PMC (PMC4877414), 126,000 characters. Open access. No paywall.
**Evidence card.**
- Finding: Two 95% CIs can overlap and the test of the difference can still give P < 0.05; compare groups with a test or a CI of the difference. If the two intervals do not overlap, then P < 0.05.
- Where: misinterpretation 21 (confidence intervals), also 04 and 06 (P > 0.05 does not mean no effect).
- Four-word quote: "can be highly misleading" (from "naive comparison of confidence intervals can be highly misleading").
- Design: review and guide to 25 misinterpretations; no sample. Worked example: intervals (1.04, 4.96) and (4.16, 19.84) overlap yet P = 0.03.
- Limitation: written for health research; assumes the model used for the intervals is correct.
**Fit.** Sections 2.1, 2.2, 2.3, 3. Weeks 7 and 8. Criterion: Critical Evaluation (and Analysis).
**Reliability.** Tier 1. Journal indexed in Scopus, Springer Nature, COPE member; not predatory. No conflict flagged on the page. Current enough (a standard reference, still cited).
**Use it like this.** Support the sentence "overlap is only a rough guide, so we confirm with a Welch test". Footnote (22 words): Greenland et al. (2016, p. 337-350) show overlapping 95% intervals can still differ significantly; non-overlap implies P < 0.05.
**Stance.** Qualifies the class rule (the opposing-evidence source required by the toolkit).

### A2. Cumming and Finch (2005)
**Reference.** Cumming, G. and Finch, S. (2005) 'Inference by eye: confidence intervals and how to read pictures of data', *American Psychologist*, 60(2), pp. 170-180. doi:10.1037/0003-066X.60.2.170. Accessed 18 December 2026.
**Verification.** V2. Opened the DOI landing page on APA PsycNet (title, authors, volume, issue, pages, abstract). Full text is behind the APA paywall; not read. Note: a first search result (PsycNet record 2005-14648-005) was a different work (Alicke and Govorun chapter) and was dropped; use the DOI link above.
**Evidence card.**
- Finding (abstract): the authors propose 7 "rules of eye" for reading figures with error bars, including guidelines for interpreting overlap of CIs on independent group means.
- Where: abstract only. Quote: not checked.
- Design: methodological and teaching paper in psychology.
- Limitation: I did not read the numeric rule (how far intervals can overlap). Do not quote a number from it until the student opens the full text via the Warwick library.
**Fit.** Section 2.1 and infographic (error bars). Week 7. Criterion: Critical Evaluation.
**Reliability.** Tier 1 (APA flagship journal). Not predatory. No conflict flag. Dated (2005) but foundational.
**Use it like this.** Only as a background citation that overlap has published reading rules. Footnote (19 words): Cumming and Finch (2005) give rules for reading CI overlap on group means; overlap is a guide, not a test.

### A3. Wilke (2019), chapter 16
**Reference.** Wilke, C.O. (2019) *Fundamentals of Data Visualization*. Sebastopol, CA: O'Reilly Media. Chapter 16 'Visualizing uncertainty'. Available at: https://clauswilke.com/dataviz/visualizing-uncertainty.html (Accessed: 18 December 2026). The website is the author manuscript before final copy-editing; the printed book has page numbers I did not check.
**Verification.** V3 for chapter 16 (60,000 characters, full chapter text). Book is on the professor's course list (Cohort Feedback), so it counts as in-module reading. Licence CC BY-NC-ND 4.0.
**Evidence card.**
- Finding: error bars come in several kinds (SD, SE, 80/95/99% CI) that look different and mean different things; rules of thumb about whether error bars overlap are not reliable; check the CI of the difference instead.
- Where: chapter 16, text around the chocolate-bar example (figure with five error-bar types) and the overlap paragraph.
- Four-word quote: "rules of thumb are not reliable".
- Design: textbook chapter; worked example of 125 chocolate bar ratings.
- Limitation: popular-science style textbook, not peer reviewed; author is a university professor (University of Texas at Austin, from my knowledge, not checked on the page).
**Fit.** Sections 2.1 and 4 (infographic with CI error bars). Weeks 7 and 10. Criterion: Critical Evaluation and Comprehension.
**Reliability.** Tier 2 (academic textbook from a major technical publisher). No conflict flagged. Current (2019).
**Use it like this.** Cite it for two things: say what the error bars show on the infographic, and warn that overlap is a rough guide. Footnote (21 words): Wilke (2019, ch. 16) notes that overlap rules of thumb are unreliable; the CI of the difference is the correct check.
**Stance.** Qualifies the class rule. Because the professor recommended this book, it is a safe source to cite against a simple reading of the rule.

---

## B. p-values and non-significant results

### B1. Wasserstein and Lazar (2016)
**Reference.** Wasserstein, R.L. and Lazar, N.A. (2016) 'The ASA statement on p-values: context, process, and purpose', *The American Statistician*, 70(2), pp. 129-133. doi:10.1080/00031305.2016.1154108. Accessed 18 December 2026.
**Verification.** V3. Opened the full open-access editorial on Taylor and Francis (volume 70, issue 2, pages 129-133, published online 9 June 2016, accepted version 7 March 2016). Also opened the ASA press release PDF (3 pages) listing the six principles.
**Evidence card.**
- Finding: p-values do not measure effect size or importance; conclusions and decisions should not rest on a threshold alone; proper inference needs full reporting. A large p-value does not imply lack of effect.
- Where: principles 3, 4 and 5 (principle 5 text: "does not measure the size of an effect or the importance of a result").
- Four-word quote: "No single index should".
- Design: official statement of a professional body (ASA Board), editorial.
- Limitation: general principles; says nothing about the specific tests in the module.
**Fit.** Sections 2.2, 2.3, 3, 4. Weeks 8 and 9. Criterion: Critical Evaluation.
**Reliability.** Tier 1 and institutional (ASA). Not predatory. No conflict. Current for its use.
**Use it like this.** Back the sentence that R-squared of 2.4% and non-significant predictors are reported, not hidden, and that significance is not importance. Footnote (24 words): Wasserstein and Lazar (2016) state that a p-value does not measure effect size or the importance of a result.

---

## C. Regression assumptions and R-squared

### C1. Lumley et al. (2002)
**Reference.** Lumley, T., Diehr, P., Emerson, S. and Chen, L. (2002) 'The importance of the normality assumption in large public health data sets', *Annual Review of Public Health*, 23, pp. 151-169. doi:10.1146/annurev.publhealth.23.100901.140546. Accessed 18 December 2026.
**Verification.** V2. Opened the Annual Reviews page for the DOI (title, four authors, volume 23, pages 151-169, 1 May 2002, abstract). Full text not read (paywall/login).
**Evidence card.**
- Finding (abstract): t-tests and linear regression are valid in large samples for any outcome distribution, so non-normal data are not a reason to drop them; the main limit is whether a difference in means answers the question.
- Where: abstract. Quote: not checked.
- Design: review with simulations on very non-normal data.
- Limitation: abstract only. "Large" is relative; n = 426 and the skewed Wks on Billboard variable are my judgement, not shown by this source.
**Fit.** Sections 2.2 and 3 (residual histogram wording). Week 9. Criterion: Critical Evaluation and Analysis.
**Reliability.** Tier 1. Annual Reviews is a reputable non-profit publisher. No conflict flag. Dated (2002) but the point is stable.
**Use it like this.** Justify keeping a skewed outcome in the Welch test and regression with 426 cases. Footnote (22 words): Lumley et al. (2002) argue t-tests and linear regression remain valid in large samples without normally distributed outcomes.
**Note for the professor's rule.** The professor stresses that normal is not the same as symmetric (Cohort Feedback, section 3). Lumley does not contradict her; it says exact normality of the outcome is not needed with many cases. Keep both: describe the residual histogram as "roughly symmetric, right-skewed", not "normal".

### C2. James, Witten, Hastie and Tibshirani (2021), ISLR 2nd edition
**Reference.** James, G., Witten, D., Hastie, T. and Tibshirani, R. (2021) *An Introduction to Statistical Learning: with applications in R*. 2nd edn. New York: Springer. doi:10.1007/978-1-0716-1418-1. Free PDF from the authors: https://www.statlearning.com/ (Accessed: 18 December 2026). The edition year 2021 comes from the authors' page text ("A 2nd Edition of ISLR was published in 2021").
**Verification.** V1 for the book (authors' page opened: authors, edition, free-PDF links, chapter topic list including Regression and Resampling methods). The PDF itself timed out twice and two direct PDF links gave 404 through Firecrawl, so no textbook page was read. I read the authors' Chapter 3 slides (Hastie and Tibshirani, 64 pages) instead: the slide "What we did not cover" lists outliers, non-constant variance of error terms, high leverage points and collinearity and refers to "Section 3.33" (almost certainly 3.3.3; OCR-style rendering). The slides also warn to avoid causal claims for observational data and show R-squared.
**Evidence card.**
- Finding: the standard list of regression problems is outliers, non-constant error variance, high-leverage points, collinearity (and non-linearity and correlated errors).
- Where: slides near the end of the Chapter 3 deck; textbook section for these problems is Section 3.3.3 (not page-checked).
- Quote: not checked (textbook text not opened).
- Limitation: no page numbers; statistical-learning book, not a business text.
**Fit.** Section 3 (assumption checks, R-squared), 3 extras (out-of-sample validation belongs to the resampling chapter). Week 9. Criterion: Comprehension and Analysis.
**Reliability.** Tier 2 (Springer textbook, widely used, free legal PDF). No conflict. Current.
**Use it like this.** Cite as the textbook for the assumption list only after the student checks Section 3.3.3 and the R-squared discussion in the PDF. Do not give page numbers until then. Footnote (17 words): James et al. (2021, section 3.3.3) list outliers, non-constant variance, high-leverage points and collinearity as problems to check. (Section number not yet confirmed in the book.)
**Gap.** Textbook-level source for "low R-squared does not make the model useless" was not found; nothing opened says it. See gaps.

---

## D. Welch t-test

### D1. Delacre, Lakens and Leys (2017)
**Reference.** Delacre, M., Lakens, D. and Leys, C. (2017) 'Why psychologists should by default use Welch's t-test instead of Student's t-test', *International Review of Social Psychology*, 30(1), pp. 92-101. doi:10.5334/irsp.82. Accessed 18 December 2026.
**Verification.** V3. Opened the full open-access article (58,000 characters): submitted 28 October 2016, published 5 April 2017, CC BY 4.0, peer reviewed (journal page). The page carries a Publisher's Note that a correction article exists (doi:10.5334/irsp.661); I did not open it, so check what the correction changes before quoting numbers.
**Evidence card.**
- Finding: Welch's test controls Type 1 error when variances differ and loses very little power when they do not; the two-step Levene-then-choose approach should not be used.
- Where: Conclusion section; skew passage in the introduction (Student's test is robust at n >= 5 except for very high skewness and kurtosis, such as a chi-square distribution with 2 degrees of freedom); Table 1 compares t and df.
- Four-word quote: "should always be used instead" (from "Welch's t-test should always be used instead of Student's t-test").
- Design: simulation study of Type 1 error and power for several distributions, with an additional file.
- Limitation: psychology context; says very high skew still matters, so do not overstate. Does not say what to do with strongly skewed data in small samples.
**Fit.** Section 2.2 (why Welch, df = 498.39-style non-integer df). Week 8. Criterion: Comprehension and Critical Evaluation.
**Reliability.** Tier 1. Journal run by the International Review of Social Psychology, published by Ubiquity Press (member of COPE and DOAJ, from my knowledge; not re-checked in this run). Authors have no declared conflict on the page I read (not specifically checked).
**Use it like this.** Justify Welch as the default for the gender comparison. Footnote (20 words): Delacre et al. (2017, p. 92-101) recommend Welch's test by default because it keeps Type 1 error under unequal variances.

---

## E. Chi-square validity

### E1. Campbell (2007)
**Reference.** Campbell, I. (2007) 'Chi-squared and Fisher-Irwin tests of two-by-two tables with small sample recommendations', *Statistics in Medicine*, 26(19), pp. 3661-3675. doi:10.1002/sim.2832. PMID 17315184. Accessed 18 December 2026.
**Verification.** V2. Opened the PubMed record (volume, issue, pages 3661-75, DOI, abstract). Full text not read.
**Evidence card.**
- Finding (abstract): the usual rule (chi-squared when the smallest expected count is at least 5, following Fisher and Cochran) was chosen arbitrarily; simulation found the "N-1" chi-squared test works when the smallest expected count is at least 1, otherwise Fisher-Irwin.
- Quote: not checked.
- Design: computer simulation of Type 1 error for seven tests of 2 x 2 tables.
- Limitation: 2 x 2 tables only; the essay's tables may be larger. Opposes the module's "about 20" threshold.
**Fit.** Section 2.3 and 4 (limitations). Week 8. Criterion: Critical Evaluation.
**Reliability.** Tier 1. Wiley journal. Author is a private statistician (IC Statistical Services); no conflict flagged on the record.
**Use it like this.** Only to say the module's counts above 20 rule is cautious and other authors accept lower counts; keep the professor's rule as your rule. Footnote (25 words): Campbell (2007) found the traditional minimum expected count of 5 was arbitrary; the module's stricter threshold of about 20 is conservative.
**Stance.** Complicates the module rule. Use sparingly: the marker uses the professor's rule.
**Gap.** I found no textbook page (Moore, Agresti, OpenStax) that I opened for the "5 versus 20" rule; only search snippets, which are excluded.

---

## F. Music context

### F1. Schmutz and Faupel (2010)
**Reference.** Schmutz, V. and Faupel, A. (2010) 'Gender and cultural consecration in popular music', *Social Forces*, 89(2), pp. 685-707. doi:10.1353/sof.2010.0098. Accessed 18 December 2026.
**Verification.** V2. Opened the Oxford Academic abstract page (volume 89, issue 2, pages 685-707, 1 December 2010, DOI) and the ERIC record EJ919026 (peer reviewed flag, 23 pages). Full text not read (subscription).
**Evidence card.**
- Finding (abstract): gender significantly shapes a performer's likelihood of consecration, leaving female artists at a disadvantage; the way inclusion among "all-time greats" is justified is shaped by cultural frameworks about art and gender.
- Quote: not checked.
- Design: mixed methods; logistic regression on likelihood of consecration (the logistic detail comes from a search snippet, not the opened page) plus discourse analysis of critics' texts.
- Limitation: abstract only; it does not give the size of the effect, and it is about 2010 and earlier lists.
**Fit.** Sections 2.3 (gender and the lists) and 4 (why it matters). Not a class week; context only. Criterion: Analysis (context and significance, the professor's "who would care?").
**Reliability.** Tier 1. Social Forces (Oxford University Press), long established. No conflict flag.
**Use it like this.** One sentence on why gender imbalance on the lists is expected, before reporting your own chi-square. Footnote (18 words): Schmutz and Faupel (2010) find gender shapes the chance of consecration in popular music, to women's disadvantage.
**Not found.** Schmutz (2005) on Rolling Stone's lists and the rock canon: search returned no usable page. Not included.

### F2. Rolling Stone (2020), 'Remaking Rolling Stone's 500 Greatest Albums List'
**Reference.** Fine, J. (2020) 'Remaking Rolling Stone's 500 Greatest Albums List', *Rolling Stone*, 22 September. Available at: https://www.rollingstone.com/music/music-news/remaking-500-greatest-albums-1061229/ (Accessed: 18 December 2026).
**Verification.** V3 (full article text read; the page marks part of the site as paywalled but the whole body displayed).
**Evidence card.**
- Finding: the 2020 list was rebuilt from scratch from 300+ ballots; 154 albums were new; 86 are from the 21st century; the new list is "less rock-centric" with three times as many rap albums as the original.
- Four-word quote: "not a pure rock-ist" (from the editor Jon Dolan: "It's not a pure rock-ist perspective").
- Design: magazine editorial; no data tables.
- Limitation: the publisher describing its own list; voters were musicians and industry figures, not a random sample.
**Fit.** Section 1.1 (population and how the data arose) and 4 (limitations: the list changed, so Max RS Rank mixes three lists). Criterion: Comprehension and Critical Evaluation.
**Reliability.** Tier 3 (trade press, primary documentation of its own list). Conflict flag: the publisher is also the subject.
**Use it like this.** To define the population and warn the Max RS Rank takes the best rank over three differently built lists. Footnote (20 words): Rolling Stone (2020) rebuilt its list from over 300 ballots; 154 albums were new and the list is less rock-centric.

### F3. Rolling Stone (2003 list page, updated)
**Reference.** Rolling Stone (2009) '500 Greatest Albums List (2003)'. Available at: https://www.rollingstone.com/music/music-lists/500-greatest-albums-of-all-time-156826/ (Accessed: 18 December 2026). The page shows 31 May 2009 as its date and was last modified 22 September 2020.
**Verification.** V3 for the introduction (first paragraphs read; list entries not needed).
**Evidence card.**
- Finding: the original list was published in 2003 "with a slight update in 2012"; the editors built it from two polls: 271 artists, producers, executives and journalists in 2003, plus 100 experts on the best albums of the 2000s in 2009.
- Four-word quote: "asked a panel of 271".
- Limitation: the page date (2009) differs from the list date (December 2003, per the 2020 article). Cite the 2003 date for the list and the page URL.
**Fit.** Section 1.1 and 4. Criterion: Comprehension.
**Reliability.** Tier 3, same conflict as F2.
**Use it like this.** Footnote (20 words): Rolling Stone's list was published in 2003, slightly updated in 2012, from polls of 271 voters plus 100 experts on 2000s albums. (Check the wording against the page before submitting.)

### F4. Billboard (2014)
**Reference.** Billboard Staff (2014) 'Billboard 200 makeover: album chart to incorporate streams and track sales', *Billboard*, 19 November. Available at: https://www.billboard.com/pro/billboard-200-makeover-streams-digital-tracks/ (Accessed: 18 December 2026). The page header shows 11/19/2014; metadata gives publication 20 November 2014 (UTC) and last modified 27 February 2023.
**Verification.** V3 (full article read; Billboard Pro flags it as paywalled but the body displayed).
**Evidence card.**
- Finding: from the chart dated 13 December 2014 (top 10 revealed 3 December), the Billboard 200 moved from sales only to multi-metric consumption: 10 digital track sales or 1,500 song streams from an album count as one equivalent album sale (Nielsen data). A separate Top Album Sales chart keeps the old sales-only method.
- Four-word quote: "1,500 song streams from".
- Design: trade announcement, primary documentation from the chart publisher.
- Limitation: written by the publisher about its own change; later methodology changes (for example Luminate and later stream weighting) were not checked.
**Fit.** Section 1.1 (what Wks on Billboard measures) and 4 (limitations: weeks on the chart mean different things before and after Dec 2014). Criterion: Comprehension and Critical Evaluation.
**Reliability.** Tier 3 primary source. Conflict flag: the publisher runs the chart.
**Use it like this.** Footnote (24 words): Billboard (2014) changed the Billboard 200 in December 2014 to count streams and track sales as album equivalents, not only sales.
**Gap.** The current Billboard/Luminate methodology page was seen in search results only (billboard.com/charts/billboard-200, describes "multi-metric consumption"); not opened.

---

## G. Extras (cuttable block)

### G1. Sterne et al. (2009)
**Reference.** Sterne, J.A.C., White, I.R., Carlin, J.B., Spratt, M., Royston, P., Kenward, M.G., Wood, A.M. and Carpenter, J.R. (2009) 'Multiple imputation for missing data in epidemiological and clinical research: potential and pitfalls', *BMJ*, 338, b2393. doi:10.1136/bmj.b2393. Accessed 18 December 2026.
**Verification.** V3. Full text at PMC (PMC2714692), published 29 June 2009. Open access. The record states "Provenance and peer review: Not commissioned; externally peer reviewed" and "Competing interests: None declared".
**Evidence card.**
- Finding: multiple imputation fills missing values several times; results are pooled with standard errors from Rubin's rules, which account for variation between imputed datasets; it is valid under missing at random, and missing-not-at-random needs sensitivity analyses.
- Where: Box 1 (types of missing data: MCAR, MAR, MNAR) and the paragraph on Rubin's rules.
- Four-word quote: "calculated using Rubin's rules".
- Design: tutorial review.
- Limitation: health research context.
**Fit.** Section 3 extras and 4 (426 complete cases out of the full sample). Week 3 (data cleaning) for missing data. Criterion: Analysis and Critical Evaluation.
**Reliability.** Tier 1. BMJ. No conflict.
**Use it like this.** Footnote (22 words): Sterne et al. (2009) explain that multiple imputation results are pooled using Rubin's rules and are valid when data are missing at random.
**Note.** This is an extra, beyond the module; keep it in the cuttable block.

### G2. Efron and Tibshirani (bootstrap)
**Reference.** Efron, B. and Tibshirani, R.J. (1994) *An Introduction to the Bootstrap*. New York: Chapman and Hall/CRC. doi:10.1201/9780429246593. Accessed 18 December 2026. The publisher page gives 1994 (first published and e-book date 14 May 1994). The book is often cited as 1993 for the print edition; I could not check this, so use the publisher's year or ask your librarian.
**Verification.** V1. Opened the Taylor and Francis DOI page (authors, edition, publisher, 456 pages, abstract). Full text behind login ("Get Access"). No passage read.
**Evidence card.** Finding (abstract): the bootstrap is a computer-based method of inference that answers statistical questions without formulas. Quote: not checked. Limitation: no page or chapter checked.
**Fit.** Section 3 extras (bootstrap percentile interval). Beyond the module. Criterion: Analysis.
**Reliability.** Tier 2 (specialist monograph from a major publisher). No conflict.
**Use it like this.** Footnote (16 words): Efron and Tibshirani (1994) introduce the bootstrap as a computer-based way to assess accuracy without formulas.

### G3. Out-of-sample validation
Use ISLR (C2) for the resampling chapter. V1 only, no passage read. Do not cite a chapter number or page until the student opens the PDF.

---

## H. The dataset

**Reference (V0, from the module).** Dalla Riva, C. and Daniels, M. (n.d.) *Music Dataset* [Excel file]. Licence: CC BY 4.0. Supplied on the my.wbs module page; the module team altered the data (the module's Datasets Description note states that the datasets on my.wbs have been altered by the lecturer). The Excel file properties show creator "Konovalova, Elizaveta" (module staff). Variable list matches the file: ID, Release Year, Album Genre, Artist Gender, Wks on Billboard, Peak Billboard Position, Age, Max RS Rank, Member Count, Debut and Album.
**Verification.** V0 (module's own list). Two searches for the original publication page (topic words only: Rolling Stone 500 albums dataset, artist age, gender, Billboard weeks) found nothing usable. The year and URL are not confirmed.
**Use it like this.** Footnote (24 words): Dalla Riva, C. and Daniels, M. Music Dataset (CC BY 4.0), as supplied on the IB1500 module page and altered by the module team.
**Action for the student.** Look at the dataset's own sheet or the module page for the original link and year; if there is none, keep "n.d." and the module-page attribution.

---

## I. Other course readings named by the professor

| Source | Status |
|---|---|
| Wilke (2019) | Opened, see A3 (chapter 16 only; V3). Free online. |
| Nolan (2021) *Communicating with Data*, OUP | Not opened in this run. V0 from the Cohort Feedback list ("available at the University of Warwick Library"). |
| Knaflic (2015) *Storytelling with Data*, Wiley | Not opened. V0: named in the lecturer's reading list per the task note, not found in the files I read. |
| Krum (2014) *Cool Infographics*, Wiley | Not opened. V0: same as above. |

Reason: no open full text expected; I spent the budget on the statistics sources. Offer: a second round to open the publisher pages (V1) for these three.

---

## Dropped during checking (found to be wrong or unopenable)

- PsycNet record 2005-14648-005 returned for "Cumming and Finch": it is Alicke and Govorun (2005), "The Better-Than-Average Effect". Not used; the correct DOI page was opened instead.
- DOI 10.1198/000313001317098149 which I tried for a "Schenker and Gentleman" overlap paper: it resolves to Lenth (2001), "Some practical guidelines for effective sample size determination". Schenker and Gentleman is therefore unverified and left out. (This is why no DOI is copied from memory.)
- hastie.su.domains ISLR2 PDF URLs: 404 in Firecrawl; a mirror PDF timed out twice.

---

## 1. Ranked shortlist of the 6 strongest sources for the essay

1. Greenland et al. (2016), A1. V3, tier 1. Covers overlap, non-significance and "absence of evidence". Directly qualifies the class rule.
2. Wilke (2019) ch. 16, A3. V3, tier 2, in-module reading. Overlap rule, error bars on the infographic.
3. Delacre et al. (2017), D1. V3, tier 1. Why Welch; skew caveat. Check the correction note first.
4. Wasserstein and Lazar (2016), B1. V3, tier 1. Significance is not importance; supports the "who would care" paragraph.
5. Schmutz and Faupel (2010), F1. V2, tier 1. Substantive reason for the gender result. Pair with Billboard (2014) (F4, V3) for the weeks-on-chart limitation if there is room; they sit just outside the six.
6. Lumley et al. (2002), C1. V2, tier 1. Normality and large samples. Upgrade to V3 through the Warwick library before using any detail.
Next in line: Billboard (2014), Rolling Stone (2020), Sterne et al. (2009) for the extras.

Word-budget note: each footnote counts in the 3,000 words. Six footnotes of about 20 words is 120 words. Use two or three per section at most.

## 2. Could not verify

| Item | What was tried | What is missing |
|---|---|---|
| Original page of the Music Dataset (Dalla Riva and Daniels) | 2 searches, topic words only | Title, year, URL. Cite as module-supplied. |
| ISLR textbook pages (Section 3.3.3, R-squared, Chapter 5 resampling) | Authors' page (V1), authors' Ch. 3 slides; PDF scrape timed out twice, official PDF links 404 | Page numbers and quotes. |
| Cumming and Finch (2005) full text | DOI landing page only | The overlap rule numbers. Paywall (APA). |
| Lumley (2002) full text | Annual Reviews abstract page | Passage-level checks. Paywall. |
| Schmutz and Faupel (2010) full text | OUP and ERIC abstracts | Effect sizes, logistic regression detail. Paywall. |
| Schmutz (2005) on Rolling Stone lists and rock canon | One search | Not found. |
| Efron and Tibshirani (1994) passages | T&F DOI page | Login required. Year 1993 versus 1994 unresolved. |
| Nolan, Knaflic, Krum | Not opened | Publisher pages. |
| Current Billboard/Luminate chart method | Search result only | Primary methodology page. |
| Delacre correction note (doi:10.5334/irsp.661) | Not opened | What was corrected. |
| Wasserstein and Lazar principle 5 page number | Full text read, page not located | Page within 129-133. |
| Greenland issue number (4) | Not on the page I read | Confirm or drop. |

## 3. Gaps (what the brief or class needs that I could not source)

- A textbook or paper that says plainly "a low R-squared (2.4%) does not make a model useless" (the brief and the professor want R-squared in %, and the student must interpret it). Nothing opened says it. Lumley and ASA principle 5 only support it indirectly. Suggest searching for an applied econometrics or social science text.
- A textbook-level "5 versus 20" chi-square rule from a source I opened (Campbell only covers 2 x 2 tables and opposes the module rule).
- The page-level ISLR reference for the assumption list and for validation/resampling.
- The dataset's original citation (year and URL).
- Rock canon and rockism background (for example Wyn Jones 2008 *The Rock Canon*): search returned only a ResearchGate review page, not opened. Rolling Stone's own words ("not a pure rock-ist perspective") are a usable substitute but are tier 3.
- No source tests the 95%-CI "non-overlap implies significance" rule for unequal sample sizes or for proportions; Greenland states it for intervals built under the same assumptions as the test, so the essay should say "same assumptions".
- No V4: the student has not confirmed any passage. Before submitting, open A1, A3, B1 and D1 and confirm the sentence in the footnote.

## AI use note (facts for the declaration)

Tools: Claude (Sonnet 5.5) in Claude Code with Firecrawl search and scrape, pdftotext on module PDFs. Used for: searching, opening pages, checking metadata, reading passages, drafting this dossier. Dates: 18 December 2026. Sources checked and levels: see the verification summary. Permission basis: stated by the student; if the brief restricts AI use, send the sentence and I will adjust.
