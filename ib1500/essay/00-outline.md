# IB1500 Individual Assignment: complete outline (version 3.2, 23 Dec 2026)

Version 3 change: every paragraph carries all four criteria (section 7B grid). The "Lead criterion" labels below name the lead only.

Version 3.1 change (audit against the brief, the my.wbs table, the lecture notes, the cohort feedback and the workbook): section 7C lists every brief requirement and where the outline covers it. Eleven gaps were closed and four number errors were fixed (see section 7C and the numbers in section 9).

Version 3.2 change: the student declined the beyond-module interval for the difference between women and men (23 Dec 2026). Section 2.1 now rests on the class overlap rule and on the regression Woman coefficient, so no new Excel block is needed for it.

Status: plan only. No sentence of the essay is final. This version adds sentence-level skeletons, the footnote ledger, the voice rules taken from `ai-writing-signs.md`, a number ledger and a drafting protocol.

Labels: every item for the student is marked REQUIRED or OPTIONAL.

Inputs read for this version: assessment brief, project template, professor's example essay, my.wbs marking criteria, Week 10 "Writing about data", Cohort Feedback 24-25, Week 4 infographic activity, `ib1500/music/regression-hypotheses.md`, `ib1500/essay/sources/source-dossier.md` and `appraisal.md`, the system-wbs toolkit guides, and `ai-writing-signs.md` (system-wbs reference). Numbers come from the student's workbook saved 18 Dec 2026, 16:27 (recalculated in LibreOffice, V4), and from my own checks on the 426 regression rows. Items marked [confirm] wait for the final Excel.

---

## 1. Decoded brief

| Part | Words from the brief | What it means for the essay |
|---|---|---|
| Main command | "analyse a dataset using the knowledge acquired in the module" | Every method comes from the module and matches the data type. |
| Sub-commands | calculate, test, estimate, describe, summarise, "comment on the quality of your data and how your conclusions are affected" | Every section ends with what the result means. |
| Content words | Music dataset, five variables, CI, t-test, chi-square, multiple regression, infographic | Five variables: Wks on Billboard, Age (continuous); Album Genre, Artist Gender (categorical); Max RS Rank (dependent variable). |
| Limits | 3,000 words, two files, Harvard footnotes, no formulas in Section 2, hypotheses written before the regression | Excess words are not marked, so the end of the essay is the part at risk. |
| Audience | "advice you would give to the firm/person of interest" | Stakeholder: a record label deciding which genres and artists to back. |

Word-count rules (brief pp. 2 and 8). Counted: section and subsection names, footnotes, numbers in the text. Not counted: text and numbers in tables and graphs. The brief lists infographic text in both lists, and Section 5 says it is excluded. Plan: infographic text at most 80 words. The count goes at the top of the essay.

Structure: the brief wins over the template. Section 4 is the Conclusion and Section 5 is the Infographic. The template has no Conclusion and calls the infographic Section 4. The template labels the relationships subsection "1.2.3", which becomes 1.3.3.

Excel action: rename the tab `infographic` (its name in the saved workbook) to `Section 5 Infographic` (REQUIRED).

## 2. Criteria and the 94 target

Criteria in the my.wbs table for this module: Comprehension, Analysis, Critical Evaluation. The brief says an essay without the Excel file loses marks on "Technical Capability", a name that is absent from the table. The Excel counts as evidence for Comprehension and Analysis.

The 94 band is "Exceptional work of the highest quality". No outline can promise it. Each descriptor gets concrete moves.

| Criterion | 94 descriptor (short) | Moves built into this outline |
|---|---|---|
| Comprehension | exemplary command, beyond expectations for the level | Every method matches its data type. Terms are exact: symmetric differs from normal, overlapping CIs leave sampling error possible, a non-significant coefficient shows no detectable relationship. Every number traces to a visible Excel formula (section 9 ledger). The Excel carries titles that match the essay. |
| Analysis | completely focused and logical, accurate concepts, wide and varied evidence | Each subsection runs question, method, numbers, meaning, advice. Evidence covers descriptives, two CIs, a t-test, a chi-square, a regression, a residual check and two robustness checks. One thread runs through all sections (section 3). |
| Critical Evaluation | evaluates and synthesises arguments, debates and interpretations, original thought | Debates are competing readings of the same numbers (section 8). Three point-counterpoint blocks: Welch against bootstrap (2.2), complete cases against imputation (3.1), the overlap rule against its limits, checked with the regression (2.1). Original thought: selection into the lists, non-random missing data, a model that does not predict out of sample, the 2014 Billboard counting change, the 2020 list rebuild. |

All four in every paragraph (version 3). Comprehension, Analysis and Critical Evaluation are in the my.wbs table; Reflection is the fourth WBS criterion and is added as a light first-person clause (section 7B). The 94 descriptors for critical evaluation ask for evaluating and synthesising arguments and a developed capacity for original thought, so critical moves start in Section 1.1 and continue through Sections 2 to 4.

## 3. Thread of the argument

Question that organises everything: which albums do critics rank highest, and does that ranking go with commercial longevity (weeks on the Billboard 200)?

Thesis to defend (checked against the numbers at drafting): in this dataset the critics' rank has a loose link with chart longevity and with artist traits. Genre carries the most signal (chi-square p=0.033). No single predictor is reliably strong (R-squared 2.4%). Every album is already on a Rolling Stone list, so the results apply to ranked albums only.

The infographic poses the same question (Option A), so Sections 1 to 5 tell one story.

Four recurring ideas (each appears in at least two sections, which gives the synthesis a visible shape):
1. Selection: the sample is the critics' choice (1.1, 2.1, 4).
2. Measurement: Max RS Rank takes the best of three lists built by different panels; Wks comes from a US chart whose counting changed in 2014 (1.1, 3.1, 4).
3. Weak signal: correlations, CIs, tests and R-squared all show small effects (1.3.3, 2, 3, 4).
4. Missing data: 38% of albums leave the regression (1.2, 3.1, 4).

## 4. Voice rules (from `ai-writing-signs.md`, applied to this essay)

The reference is a field guide to chatbot prose. Density of signs matters more than any single word. The rules below are the essay's standing checks, applied at drafting (step 4) and again at step 6 before `no-ai-slop` and `humanizer`.

### 4.1 Rules for every sentence

| Rule | Reference | Essay application |
|---|---|---|
| Put the concrete fact where a vague phrase would go. | Core rule 1, 2 | Every claim carries a number, a name, a date or a cell. If no fact exists, cut the sentence. |
| Verbs: use is, are, has, uses, goes with. | B2 | Write "Table 1 has five variables". |
| State a finding once, positively. | B4 | Skip "not only", "not just", "it is not X, it is Y", "rather than" and "no X, no Y, just Z". Each sentence says what the data show. This also follows the student's standing preference. |
| Count the real items. | B6 | A list has as many items as exist (five predictors, three CIs of interest, two groups). Avoid padding to three adjectives or three examples. |
| End the sentence at its fact. | A5 | No trailing "-ing" clause such as "highlighting", "showcasing", "reflecting", "demonstrating", "ensuring", "contributing to". |
| Replace "associated with" by the relation. | A6 | Write "goes with a rank 17.8 places better", "is 15% of albums", "is higher by 27.96 weeks". |
| Name the source and the claim. | A7 | Write "Greenland et al. (2016) show that...", never "experts argue" or "studies suggest". |
| Plain headings in sentence case. | A9, C | Use the brief's names. Add no "Challenges and Legacy" or "Future directions" heading. |
| Weight of importance claims. | A1 | Skip "crucial", "pivotal", "plays a key role", "underscores", "highlights", "reflects broader trends", "evolving landscape". Importance is a number or an effect. |
| Narrate no gaps. | D2 | Write "I could not test X" once, in Section 4, with the reason. Skip "based on available information" and "should be treated as speculative". A conjecture gets the label "conjecture" and one reason. |
| Plain endings. | A8, D3 | The Conclusion opens with its finding. It avoids "In conclusion" and "Overall". It ends on the last fact or on the advice, with no outlook sentence. |
| Format. | C | No bold in the body, no emoji, straight quotes, sentence-case headings, Word styles for headings, bullets only where the template asks (variable list in 1.1, actions in 1.2, results in 3.1). |
| Em dashes. | C | House rule: none. Recast the sentence. |
| Reporting format. | Week 10 slides | Use the class format: "mean 239.0; 95%CI [226.4, 251.6]", "t-stat=1.80, df=73.07, p-value=0.076", "chi2 stat.=10.49, df=4, p-value=0.033", "b=-0.178, p=0.082", counts as "(176, 34%)", R-squared in %, and p<0.001 when small. Figures with means or proportions carry the 95% CIs on the graph. |
| Same word for the same thing. | G | Use "Max RS Rank" every time, and "weeks on Billboard" or "Wks" every time. Skip rotating synonyms such as "ranking position", "placement" and "standing". |
| Rhythm. | Core rule 6, G | Mix sentences of 5 to 30 words. Avoid a strict 8 to 20 word band. Include a few plain connectors ("so", "but", "because"). |

### 4.2 Words and phrases to avoid in this essay

Core list (B1): additionally, align with, boasts, bolstered, crucial, delve, emphasising, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate, landscape (abstract), meticulous, pivotal, robust (use "reliable" only when it is the exact meaning), showcase, tapestry, testament, underscore, valuable, vibrant. Later-era words to avoid: challenge (as a noun for a limit), clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritise, quietly, steady, universally.

Stats-specific traps:
- "significant" used for importance. Write "statistically significant at 5%" or "p=0.033".
- "interesting", "notable", "striking", "remarkable": give the number.
- "suggests that" repeated. Use it at most twice in the essay. Otherwise write "shows", "gives", "has", "is".
- "it is worth noting", "it is important to note": delete.
- "a range of", "a variety of", "various": give the count.
- "highlighting the need for": delete, and write the advice itself.

### 4.3 Sentence-level checks at each block (G targets)

- Student voice slot: every subsection has one choice or observation that only the student knows (marked [student slot] in section 7). It makes the prose explainable and consistent with the student's earlier writing.
- Specific details: names (Rolling Stone, Billboard 200), years (2003, 2012, 2020, 2014), counts and cells.
- Uneven rhythm and a few natural qualifiers ("probably", "tends to").
- The writer can explain each choice and each source.

### 4.4 Density scan after each block (the file's pass procedure, steps 1 to 4)

Scan for: the B1 words, trailing "-ing" clauses, "not X but Y / rather than", triplets, "serves as / boasts / features / represents", "associated with", "Despite... challenges", "In conclusion / Overall / In summary". For each hit ask which concrete fact it replaced and write that fact. Then run steps 5 to 7 of the procedure at the end (sources opened, read aloud, `no-ai-slop`, `humanizer`).

## 5. Word budget (version 3.1)

Version 2 planned 2,775 words with a 225-word reserve. Version 3 and the audit add content: the four-criteria clauses (section 7B) and eleven brief gaps closed (section 7C). Planned total: 2,940 words, 60 below the limit. This is a plan and the drafting recount decides.

| Part | v2 | v3.1 | Lead criterion (all four present, 7B) | What changed |
|---|---|---|---|---|
| Word-count line | 10 | 10 | none | |
| Section and subsection names, "Question" and "Why should you care?" labels | 90 | 90 | none | |
| Footnotes (8 notes, ledger in section 6) | 175 | 175 | Comprehension | |
| 1.1 Data description | 255 | 270 | Comprehension, Critical Evaluation | CE clauses, RE clauses |
| 1.2 Data cleaning | 130 | 185 | Comprehension, Critical Evaluation | duplicates and actions with numbers; missing-weeks evidence (280.0 against 237.1) |
| 1.3.1 Continuous variables | 215 | 245 | Comprehension, Analysis | discrete-as-continuous sentence; Age shape |
| 1.3.2 Discrete variables | 130 | 130 | Comprehension, Analysis | CE clause replaces an existing sentence |
| 1.3.3 Relationships | 175 | 200 | Analysis | reasons for each pair (brief) |
| 2.1 Confidence intervals | 160 | 170 | Analysis, Critical Evaluation | P2 rests on the limits of the overlap rule and on the regression (no new Excel) |
| 2.2 t-test | 185 | 195 | Analysis, Critical Evaluation | null in words, group sizes |
| 2.3 Chi-square | 155 | 165 | Analysis | derived variable sentence |
| 3 Question and hypotheses | 160 | 160 | Comprehension, Analysis, Critical Evaluation | none |
| 3.1 Results per variable | 260 | 285 | Analysis | conjecture for every variable, unsupported predictions stated |
| 3.1 Overall model, worked example, fit, next steps | 185 | 200 | Analysis, Critical Evaluation | who would care |
| 3.1 Assumption check | 70 | 70 | Critical Evaluation | |
| 3.1 Robustness | 70 | 45 | Critical Evaluation | shortened; beyond-module block, cuttable |
| 4 Summary | 150 | 140 | Analysis, Critical Evaluation | tightened |
| 4 Data quality and limits | 160 | 165 | Critical Evaluation | missing-data evidence |
| 5 Infographic: question and caption | 40 | 40 | Analysis | |
| Total | 2,775 | 2,940 | | |

Margin to 3,000: 60 words.

Reserve use: the multiple-testing sentence (25 words, only with permission) takes the plan to 2,965. If the draft passes 2,965 words, cut in this order: (1) the RE clauses (about 60 words in total; the brief does not assess Reflection), (2) Robustness to zero (45, beyond-module block), (3) 1.3.3 reasons for the two weakest pairs (25), (4) footnotes 8 and 7, (5) Delacre footnote (never planned).

## 6. Footnote ledger (Harvard references in footnotes, counted in the 3,000)

Rule: each footnote has one function. Sources enter the essay only after the appraisal (`sources/appraisal.md`). V levels are those reported by the search agent; nothing has reached V4.

| Fn | Location | Source | Words | Function | V level and action |
|---|---|---|---|---|---|
| 1 | 1.1 P1 | Dalla Riva and Daniels, Music Dataset (CC BY 4.0), supplied and altered by the module team, n.d. | 24 | Origin and licence | V0. Confirm title and year from the module page. REQUIRED |
| 2 | 1.1 P3 | Rolling Stone (2020), "Remaking Rolling Stone's 500 Greatest Albums List" | 20 | Max RS Rank mixes three lists built by different panels | V3 by agent. Open the page and confirm the sentence. |
| 3 | 1.1 P2 (Wks bullet) | Billboard (2014) on the December 2014 change to count streams and track sales | 24 | Measurement of Wks changed | V3 by agent. Confirm. |
| 4 | 2.1 | Greenland et al. (2016) with Wilke (2019, ch. 16) | 20 | CI overlap is a rough guide | V3 by agent. Confirm the issue number and the passage. |
| 5 | 2.1 Why care | Schmutz and Faupel (2010) | 18 | Gender and consecration in popular music | V2. Upgrade through the Warwick library. |
| 6 | 3.1 assumptions | Lumley et al. (2002) | 22 | Large-sample validity of regression and t-tests without normal outcomes | V2. The claim stays at abstract level. |
| 7 | 3.1 overall model | Wasserstein and Lazar (2016) | 24 | Significance differs from importance | V3 by agent. Confirm. |
| 8 | 3.1 robustness | Sterne et al. (2009) | 22 | Multiple imputation and Rubin's rules, missing at random | V3 by agent. Extras block, cut with the block. |
| (9) | 2.2 | Delacre et al. (2017) | 20 | Welch by default (OPTIONAL) | Open the correction notice first. |

Total 174 words for fn1 to fn8. Correction to the agent's note on Delacre: the essay's t-test compares Hip-Hop/Rap with New Wave/Indie Rock, so the footnote must say "two groups with unequal variances".

## 6A. Phrase bank (system-wbs toolkit) and how the skeleton uses it

What the toolkit holds. Three phrase lists and one paragraph pattern, all in `skills/system-wbs/references/toolkit/`:
- Signposting families, Example 3.6.1 (unit 3.6, p.1): seven families for Analysis.
- Four-step analytical paragraph, Example 3.6.2 (unit 3.6, p.4): state the point, give evidence, interpret, link back to the question.
- Table 4.5.1 (unit 4.5, p.3): seven rows of agreement and disagreement phrases for Critical Evaluation.
- Point-counterpoint moves (slides, s.4 to s.8): point, evidence, positive evaluation, counterpoint opened with "However", synthesis.
- Descriptive against analytical (slides): analytical writing "refers to evidence; compares views; highlights complexity; draws conclusions". Descriptive writing gives assertions without evidence or judgement.
- Paraphrase rule (3.6 p.2 to p.3): paraphrase means interpreting the source in your own words, and a quotation appears at most once per paragraph. This essay has no direct quotations.

What the toolkit lacks. It has no phrase list for Comprehension. The Academic Phrasebank named in `SKILL.md` is a file the student supplies, and it is not in the repository. The Comprehension phrases below are my adaptations and carry the tag (adapted). OPTIONAL: if the student supplies the Academic Phrasebank file, I add verbatim phrases with page numbers.

Reading the table. "Toolkit wording" is verbatim from the cited page. "Essay wording" is my adaptation to this data. "Status" applies the `ai-writing-signs.md` density rule: KEEP means use freely up to the cap, LIMIT means one use in the whole essay, AVOID means find another wording. Cap: each phrase appears at most twice in the essay, and no paragraph carries more than three signposts.

| Code | Move and criterion | Toolkit wording | Essay wording (adapted to data) | Status |
|---|---|---|---|---|
| CO1 | Define a term (Comprehension) | "In other words..." (3.6 p.1) | "In other words, a lower Max RS Rank number is a better rank." | KEEP |
| CO2 | Say what the data are (Comprehension) | none in the toolkit | "In this dataset, each row is one album." "By top half I mean a Max RS Rank of 250 or better." (adapted) | KEEP |
| CO3 | Justify the method (Comprehension) | none in the toolkit | "Welch's test fits because the two groups have different spreads." (adapted) | KEEP |
| AN1 | Interpret meaning (Analysis) | "One possible explanation for this is...", "In other words..." (3.6 p.1) | "One possible explanation is that a long chart run puts an album in front of more critics." | KEEP, label as conjecture |
| AN2 | Use evidence (Analysis) | "According to Smith (2020)..." (3.6 p.1) | "According to Table 7, Hip-Hop/Rap has the best average rank (214.8)." | KEEP |
| AN3 | Illustrate (Analysis) | "For example, ..." (3.6 p.1) | "For example, a man with a New Wave/Indie Rock album..." | KEEP |
| AN4 | Highlight significance (Analysis) | "Crucially, this implies...", "This is significant because...", "It is important to note that..." (3.6 p.1) | Write the effect itself: "A 28-week gap is a third of the Hip-Hop/Rap mean." | AVOID all three (B1 "crucial", D2 "important to note", and "significant" clashes with statistical significance) |
| AN5 | Compare (Analysis) | "In contrast to...", "Similarly..." (3.6 p.1) | "In contrast to men (239.0), women average 262.9." | KEEP |
| AN6 | Implications (Analysis) | "As a result...", "One possible outcome is...", "Therefore..." (3.6 p.1) | "As a result, the model predicts a rank near 260." | KEEP |
| AN7 | Connect ideas (Analysis) | "This aligns with...", "This builds on...", "This is consistent with..." (3.6 p.1) | "This is consistent with the overlap in Figure 5." | KEEP "builds on" and "is consistent with"; AVOID "aligns with" (B1) |
| AN8 | Interpret then link back (Analysis) | "Taken together, this suggests...", "Therefore..." (3.6 p.4) | "Taken together, these results give a label a weak guide." | KEEP, twice at most |
| CE1 | Agree (Critical Evaluation) | "Similarly..." (4.5 p.3 row 1) | "Similarly, the bootstrap interval leans the same way." | KEEP |
| CE2 | Add support (CE) | "Moreover..." (row 2) | "Moreover, the imputed model shows the same signs." | LIMIT, once |
| CE3 | Source supports a view (CE) | "This view is supported by..." (row 3) | "This view is supported by Greenland et al. (2016)." | KEEP |
| CE4 | Finding agrees (CE) | "This finding is consistent with..." (row 4) | "This finding is consistent with Schmutz and Faupel (2010)." | KEEP |
| CE5 | Sources agree (CE) | "X is in agreement with Y that..." (row 5) | "Greenland et al. (2016) and Wilke (2019) agree that overlap is a rough guide." | KEEP |
| CE6 | Consensus (CE) | "Most scholars accept X...", "There is a broad consensus in the literature that..." (rows 6 and 7) | Use only when two sources show it. No "scholars" when one source exists (A7). | LIMIT |
| CE7 | Disagree (CE) | "In contrast...", "Alternatively...", "On the other hand..." (rows 1 to 3) | "On the other hand, the t-test does not reject at 5%." | KEEP, twice at most each |
| CE8 | Dispute a view (CE) | "However, this view is disputed by...", "X rejects Y's view that...", "The views of scholars diverge on..." (rows 4 to 6) | "However, the class overlap rule is only a rough guide (Greenland et al., 2016)." | KEEP |
| CE9 | Name the tension (CE) | "A key tension in the literature is that..." (row 7) | "A key tension is that overlapping intervals can still hide a real difference." | LIMIT, once in 2.1 |
| CE10 | Point-counterpoint frame (CE) | Slides s.4 to s.8: point, evidence, positive evaluation, "However", synthesis "Overall, while..." | Point (the direction), evidence (the number), "However" counterpoint (the check), synthesis "While the t-test leans one way, the check shows..." | KEEP the frame; AVOID the word "Overall," as an opener (D3) |
| CE11 | Limit without undermining (CE) | "despite this" (4.4 p.5) | "Despite this limit, the interval still shows the direction." | KEEP, twice at most (3.1 assumptions and Section 4) |

Mapping to the four analytical moves (3.6 p.4): evidence = AN2, interpret = AN1, AN8, implication = AN6, link back = "Therefore" (AN6) with the brief's words. Every skeleton paragraph below names the codes it uses. The count of signposts per paragraph stays at three or fewer.

Check that the codes do the work: a sentence with a signpost and no number fails the descriptive-against-analytical test (slides). The paragraph carries evidence, a comparison, a judgement and a conclusion.

## 7. Section-by-section skeleton

Phrase blocks for every paragraph (moves in order, verbatim from both phrase banks) are in `02-skeleton-with-phrases.md`. This section stays unchanged so the outline remains short.

Notation: S1, S2 are the planned sentences. [fn] is a footnote. [Excel] is the workbook location. [student slot] marks a detail only the student can supply. Tables and figures stay outside the word count. Each paragraph follows PEER (point in the first sentence, explanation, evidence, evaluation, relevance link).

### Header (10 words)

"Word count: [N] (tables and graphs excluded)." The number is set after the final recount.

### Section 1: Data

#### 1.1 Data description (255 words). Answers the three template questions: what, how measured, population.

P1 (about 70 words). Lead criterion: Comprehension. All four present (7B).
- S1: The data cover the albums on Rolling Stone's lists of the 500 greatest albums from 2003, 2012 and 2020. [fn1]
- S2: Dalla Riva and Daniels compiled the dataset and the module team altered it, so the data are secondary and observational.
- S3: Each row is one album, and I use five variables (Table 1).
- S4 [student slot]: One sentence on why these five. Draft: "I chose them because they give two continuous variables, two categorical variables and one rank to explain, which lets me use every method of the module."
- Table 1: "Variables used and how each is measured" (Excel Section 1 Data Cleaning A4:D10).
- Phrases: CO2 "In this dataset, each row is one album."; CO1 "In other words, a lower Max RS Rank number is a better rank." (in the Max RS Rank bullet).

P2 (about 110 words). Bullets, one per variable. Lead criterion: Comprehension, Critical Evaluation. All four present (7B). Each bullet has what it measures, whether it measures the idea well, and one limit.
- Wks on Billboard: weeks on the Billboard 200, a US sales chart. The count depends on the US market, and Billboard changed its method in December 2014. [fn3]
- Age: the artist's age when the album came out. Bands have one value that hides the age spread between members.
- Album Genre: one category per album, five groups. The categories were assigned by someone, so boundaries are a judgement.
- Artist Gender: man, woman or mixed. It describes the credited artist.
- Max RS Rank: the best rank the album reached on any of the three lists; 1 is best and 500 is last. An album gets three chances, so the best rank tends to be a better number than a typical single-list rank.
- Phrases for the bullets: AN3 "For example, Age gives one value to a whole band."; AN5 "In contrast to Wks, Age has one value per band."

P3 (about 75 words). Population and special features. Lead criterion: Critical Evaluation. All four present (7B).
- S1: The population is albums that critics judged to be among the best, so every album is already a success in one sense.
- S2: Each list used different voters, and the 2020 list was rebuilt from more than 300 ballots. [fn2]
- S3: So Max RS Rank combines three differently built rankings.
- S4: My results apply to albums on these lists, and I do not extend them to all albums.
- Trap: write the facts. A phrase such as "a rich picture of the music landscape" is an A1 and B1 sign.
- Phrases: CE4 "This is consistent with the 2020 rebuild described by Rolling Stone." only if fn2 states it; AN6 "As a result, my results apply to albums on these lists."

#### 1.2 Data cleaning. Tables 2 and 3. Doce pasos, una idea por paso.

Cómo se usa: lee un paso, mira "Qué decir", "Datos" y "Excel", y escribe tú la frase en inglés con una frase del banco de la guía (tarjeta del mismo número en `section-1-sentence-guide.html`). La frase en inglés de cada paso es un borrador y tú la reescribes. Los corchetes [CO], [AN] y [CE] dicen qué criterio cubre cada parte. RE no se evalúa, así que no hay cláusula RE en esta sección.

Palabras (REQUIRED): el plan original daba 130 palabras a 1.2. El texto final de 1.2 sin el paso 5 tiene 331 palabras (`07-section-1-2-final.md`), y ese archivo trae la lista de recortes (30 palabras). El paso 5 es OPTIONAL y añade 18.

**Parte A (pasos 1 a 5): qué se limpió**

##### 1.2 Paso 1 de 12 · filas antes y después  (CO, AN)
- Qué decir: el archivo crudo tenía 697 observaciones, el limpio tiene 686, y se perdieron 11 (1.58%).
- Datos: 697, 686, 11 y 1.58%.
- Excel: Section 1 Data Cleaning A1:C2 (es la Table 2).
- Frase en inglés (borrador, tú la reescribes):
  - [CO] The raw file has 697 observations and the cleaned file has 686, [AN] a loss of 11 (1.58%) (Table 2).

##### 1.2 Paso 2 de 12 · duplicados  (CO, AN)
- Qué decir: cuántos duplicados había, qué IDs tenían valores en conflicto y qué fila conservaste y por qué.
- Datos: 8 filas idénticas eliminadas. 3 IDs en conflicto: First Take, Tapestry y That's the Way of the World. En cada ID las dos filas se diferenciaban en una celda vacía, y conservaste la fila con más valores.
- Excel: Section 1 Data Cleaning D14 (11 filas en total), E14 y A22:A23. La celda vacía de cada ID se ve en Raw Data.
- Frase en inglés (borrador, tú la reescribes):
  - [CO] Following this, 8 identical duplicate rows were found and removed; 3 IDs had conflicting values (First Take, Tapestry, That's the Way of the World).
  - [AN] In each ID, the two rows differed in one blank cell.
  - [AN] For this reason, the row with more recorded values was kept.

##### 1.2 Paso 3 de 12 · otras tres acciones  (CO)
- Qué decir: una frase que presenta la Table 3 y tres viñetas de una línea. Cada viñeta lleva un nombre corto, el dato y la acción.
- Datos: Rank 0, un álbum con Max RS Rank de 0 (los rankings empiezan en 1), puesto en blanco. Ortografía, Soul/Blues/Jaz en 14 filas y Mxed en 11 filas, corregidos. Outliers, 5 valores de Wks y 6 de Age sobre el percentil 99, conservados porque son valores válidos.
- Excel: Section 1 Data Cleaning D15 a D19.
- Frase en inglés (borrador, tú la reescribes):
  - [CO] Table 3 lists the other issues in the raw data and the action for each:
  - [CO] • Rank 0: one impossible Max RS Rank (ranks start at 1) set to blank.
  - [CO] • Spelling: Soul/Blues/Jaz (14 rows) and Mxed (11 rows) corrected to Soul/Blues/Jazz and Mixed.
  - [CO] • Outliers: 5 Wks and 6 Age values above the 99th percentile kept as valid values.

##### 1.2 Paso 4 de 12 · filas y outliers  (AN, CE)
- Qué decir: estas tres acciones conservaron las 686 filas. Los outliers de Wks suben la media, así que la Sección 2.2 repite el test de Welch sin ellos.
- Datos: 686 filas.
- Excel: Section 2 T-test, la comprobación que quita los valores sobre el percentil 99.
- Frase en inglés (borrador, tú la reescribes):
  - [AN] These three actions kept all 686 rows.
  - [CE] The Wks outliers raise the mean, so Section 2.2 repeats the Welch test without them.

##### 1.2 Paso 5 de 12 · Release Year (OPTIONAL)  (CO, CE)
- (OPTIONAL) Qué decir: Release Year tiene dos valores imposibles y no entra en ningún análisis.
- Datos: 1884 (Purple Rain) y 2063 (With the Beatles).
- Excel: Raw Data, columna Release Year (mínimo y máximo). Puedes borrar este paso sin que falte nada.
- Frase en inglés (borrador, tú la reescribes):
  - [CO] I have left out Release Year, [CE] which holds two impossible values (1884 and 2063) and enters no analysis.

**Parte B (pasos 6 a 12): valores en blanco**

##### 1.2 Paso 6 de 12 · valores en blanco  (CO)
- Qué decir: después de limpiar, cuántos valores en blanco tiene cada variable.
- Datos: Wks 114, Age 4, Album Genre 161, Artist Gender 10 y Max RS Rank 7. Antes de limpiar, Album Genre tenía 164 y Artist Gender 11.
- Excel: Section 1 Data Cleaning F15:F19 (después) y B15:B19 (antes).
- Frase en inglés (borrador, tú la reescribes):
  - [CO] Table 3 shows the blank values after cleaning: Wks 114, Age 4, Album Genre 161, Artist Gender 10 and Max RS Rank 7.

##### 1.2 Paso 7 de 12 · regla de los blancos  (CO, AN)
- Qué decir: los valores faltantes se dejaron en blanco, así que cada análisis usa los álbumes que tienen los valores que necesita.
- Datos: ninguno nuevo.
- Excel: Section 1 Data Cleaning A26.
- Frase en inglés (borrador, tú la reescribes):
  - [CO] Missing values were left blank, [AN] so each analysis uses the albums that have the values it needs.

##### 1.2 Paso 8 de 12 · casos completos  (AN)
- Qué decir: la regresión necesita un valor en las cinco variables, así que conserva 426 de 686 álbumes (62%).
- Datos: 426 de 686, que es 62.1%.
- Excel: Section 3 Regression L8 (Observations).
- Frase en inglés (borrador, tú la reescribes):
  - [AN] The regression needs a value in all five variables, so it keeps 426 of 686 albums (62%).

##### 1.2 Paso 9 de 12 · medias con y sin Wks  (CE)
- Qué decir: el Max RS Rank medio de los álbumes sin Wks y de los álbumes con Wks, cada uno con su intervalo de confianza al 95%.
- Datos: sin Wks, media 280.0, IC95% [255.8, 304.1], n 113. Con Wks, media 237.1, IC95% [225.0, 249.2], n 566.
- Excel: Section 1 Data Cleaning A41:H45. (REQUIRED) Esta tabla no está en el archivo que subiste. Si tu versión actual no la tiene, constrúyela antes de escribir los pasos 9 a 12.
- Frase en inglés (borrador, tú la reescribes):
  - [CE] Albums with no Wks average a Max RS Rank of 280.0 (95%CI [255.8, 304.1], n 113) and albums with Wks average 237.1 (95%CI [225.0, 249.2], n 566).

##### 1.2 Paso 10 de 12 · intervalos  (AN)
- Qué decir: el límite superior de un grupo (249.2) queda debajo del límite inferior del otro (255.8), así que los grupos difieren y las semanas ausentes siguen un patrón.
- Datos: 249.2 y 255.8.
- Excel: Section 1 Data Cleaning B45 (debe decir No overlap).
- Frase en inglés (borrador, tú la reescribes):
  - [AN] The intervals do not overlap, so the two groups differ and the missing weeks follow a pattern.

##### 1.2 Paso 11 de 12 · explicación posible  (CE)
- Qué decir: una explicación posible es que estos álbumes nunca entraron en el Billboard 200. El archivo no lo dice, así que lo marcas como conjetura.
- Datos: ninguno nuevo.
- Excel: ninguno.
- Frase en inglés (borrador, tú la reescribes):
  - [CE] A possible reason is that these albums never entered the Billboard 200 (conjecture, the file does not say).

##### 1.2 Paso 12 de 12 · consecuencia  (CE, AN)
- Qué decir: los casos completos dejan fuera álbumes peor clasificados, y la Sección 3 prueba cuánto cambia esto los resultados.
- Datos: ninguno nuevo.
- Excel: ninguno.
- Frase en inglés (borrador, tú la reescribes):
  - [CE] So complete cases leave out lower-ranked albums, [AN] and Section 3 tests how far this changes the results.


#### 1.3 Descriptive statistics (heading only)

#### 1.3.1 Continuous variables (215 words). Table 4, Figures 1a to 1c.

Template questions per variable: skew, mean or median, theoretical distribution, central 50%, typical value. Describe all three variables in one paragraph each of about 65 words, plus one link sentence.
- Opening sentence (brief NB on discrete numbers, about 25 words): Wks (a count of weeks), Age (whole years) and Max RS Rank (a rank) are whole numbers, and I treat all three as continuous in every table, test and the regression. Treating them as categories would give hundreds of groups. The cost is that each is bounded (Wks starts at 1, Max RS Rank runs from 1 to 500).
- Wks (n 572; mean 64.27, median 44.5, mode 19, SD 75.14, Q1 20.25, Q3 81, min 1, max 741).
  - S1: The mean (64.27) is above the median (44.5), so the distribution is skewed to the right (Figure 1a).
  - S2: The median is the better typical value, and half of the albums spent between 20 and 81 weeks on the chart.
  - S3: The shape resembles a Poisson distribution, but the SD of 75 is far above the 8 weeks that a Poisson with mean 64 gives, so the data are more spread out.
  - S4: A few albums stay for years (maximum 741 weeks).
- Age (n 682; mean 29.66, median 27, SD 9.36, Q1 24, Q3 31, min 17, max 88; confirm against Table 4).
  - S1: The mean (29.66) is above the median (27), and the histogram has a long right tail up to 88, so the median is the better typical value (Figure 1b).
  - S2: The central 50% lies between 24 and 31 years, so a typical artist is in their mid-twenties at release. The shape resembles a Poisson distribution with a long tail (SD 9.4 against 5.4 for a Poisson with mean 29.66). Blues and country artists make the tail (conjecture from the 99th percentile check).
- Max RS Rank (n 679; mean 244.25).
  - S1: The histogram is roughly flat, as a uniform distribution on 1 to 500 would be (expected mean 250.5) (Figure 1c).
  - S2: Lower numbers are better ranks, so the mean of 244 is a slightly better rank than the middle of the scale.
  - S3 (link): Only Wks has a long tail, so Section 2 checks it before trusting a mean.
- Phrases: AN2 "According to Table 4,..."; AN5 "In contrast to Wks, Max RS Rank is roughly flat."; CO1 "In other words, half of the albums fall between 20 and 81 weeks."

#### 1.3.2 Discrete variables (130 words). Table 5, Figures 2a and 2b.

- Genre (525 albums with a genre [confirm total]): Soul/Blues/Jazz 176 (33.5%), New Wave/Indie Rock 144 (27.4%), Country/Rock n' Roll 86 (16.4%), Hip-Hop/Rap 61 (11.6%), Other 58 (11.0%). [confirm order and shares against Table 5]
  - S1: Soul/Blues/Jazz is the largest group, and Hip-Hop/Rap and Other are the smallest.
  - S2: The two smallest groups are small for later tests, which Section 2.3 checks.
- Gender (676 albums with a gender): man 513 (75.9%), woman 100 (14.8%), mixed 63 (9.3%).
  - S3: Women are one album in seven. The lists show who got recorded and canonised, which Section 2.1 uses.
- Mode: say the mode is the most common category (Soul/Blues/Jazz; man).
- Phrases: AN2 "According to Table 5,..."; AN6 "As a result, tests on these groups need counts of about 20 or more."

#### 1.3.3 Relationships between variables (175 words). Tables 6 and 7, Figures 3a to 3c and 4a and 4b.

- P1 correlations (about 80 words). Rank and Wks r=-0.10, Rank and Age r=0.06, Wks and Age r=-0.08.
  - Each sentence has the strength, the direction and a plain reading. Example: "Albums with more weeks on the chart have slightly better ranks (r = -0.10), which shares about 1% of the variation." Age shares 0.4% and Wks with Age 0.6%.
  - Tie each to its figure (3a to 3c).
  - Reason for each pair (brief: propose a reason for the relationship or its absence; label each as conjecture). Wks and Rank: albums that stay on the chart for years meet more critics. Age and Rank: critics judge the album, so the artist's age at release has no direct route to the rank. Wks and Age: older artists released albums before 2014, when charts counted fewer weeks (fn3, same conjecture as Section 4).
  - Phrases: AN2 "According to Table 6,..."; AN5 "Similarly, Age has a negligible link with Max RS Rank (r = 0.06)."
- P2 (about 95 words). Averages (Table 7, Figures 4a and 4b).
  - Genre averages of Max RS Rank: Hip-Hop/Rap 214.8, Country/Rock n' Roll 226.2, Soul/Blues/Jazz 233.5, New Wave/Indie Rock 270.0, Other 283.5. Lower is better.
  - Gender: man 239.0, mixed 262.4, woman 262.9.
  - Reason and limit (conjecture): the best-of-three rule and the 2020 rebuild gave Hip-Hop/Rap more chances (fn2). These averages come from groups of 58 to 509 albums and carry no intervals yet, so a gap can be noise, and Section 2.1 tests the gender gap.
  - S: No pair of variables has a strong link, so the regression starts from weak signals. Table 7 also shows the genre pattern that the later hypotheses use (said again in section 3).
  - Phrases: AN5 "In contrast to the genre gap, the gender gap is small."; AN8 "Taken together, these tables give weak signals for the regression."

### Section 2: Confidence intervals and hypothesis tests

No formulas. Each subsection has Question, the method in one sentence, statistic and p-value, meaning, "Why should you care?" with advice.

#### 2.1 Confidence intervals (160 words). Figures 5 and 6. Footnotes 4 and 5.

- Question: Do albums by women have a different Max RS Rank from albums by men?
- P1 (about 70 words).
  - S1: The mean Max RS Rank is 239.0 for men (95% CI 226.4 to 251.6, n 509) and 262.9 for women (95% CI 234.5 to 291.4, n 100) (Figure 5).
  - S2: The intervals overlap, so the gap of 23.9 ranks could be sampling error.
  - S3: The share in the top half (rank 250 or better) is 53.8% for men (49.5 to 58.2) and 48.0% for women (38.2 to 57.8) (Figure 6), and these intervals overlap too.
- P2 point-counterpoint (about 50 words). Counterpoint: overlap is only a rough guide, and overlapping intervals can still hide a real difference. [fn4] With 100 women the interval spans 57 ranks, so the data cannot separate a small gap from none. The regression in Section 3 agrees (Woman coefficient 16.4, p-value=0.423). So the difference is not statistically reliable. [All numbers are already in the workbook: Section 2 CI and Section 3 Regression]
- Why should you care? (about 45 words). Women are 15% of the albums, which fits earlier findings on gender and consecration in popular music. [fn5] Among albums already on the lists, the data show no reliable rank gap. Advice: a label scouting acts has no rank-based reason to avoid women artists, and the larger gap is in how many reach the lists.
- Trap: write "no reliable gap" once. Skip "reflecting deeper structural inequalities" (A1, A5).
- Phrases: CE9 "A key tension is that overlapping intervals can still hide a real difference."; CE8 "However, overlap is only a rough guide (Greenland et al., 2016; Wilke, 2019)."; CE5 where both sources agree; CE4 "This is consistent with Schmutz and Faupel (2010)."; AN6 "As a result, a label has no rank-based reason to avoid women artists."

#### 2.2 t-test (185 words). Figure 7. Footnote 9 optional.

- Question: Do Hip-Hop/Rap and New Wave/Indie Rock albums spend a different number of weeks on the Billboard 200?
- Method (one sentence): Welch's two-sample test, since the groups have different spreads and I compare the same variable across two groups. State the null in words (the two genres have the same mean weeks) and say the test is two-sided at 5%. Groups: Hip-Hop/Rap n 59 (SD 112.3), New Wave/Indie Rock n 115 (SD 55.9).
- P1 result (about 55 words). Hip-Hop/Rap averages 85.56 weeks and New Wave/Indie Rock 57.60, a difference of 27.96. Welch's test gives t=1.80, df=73.07, p=0.076. The result is not significant at 5% and is significant at 10%. Report as "t-stat=1.80, df=73.07, p-value=0.076" (Week 10 format).
- P2 point-counterpoint (about 70 words).
  - Point: the direction favours Hip-Hop/Rap.
  - Counterpoint: Wks has a long right tail, and with groups of this size a few very long chart runs can move a mean. Without the albums above the 99th percentile (411 weeks) the test gives t=1.07, df=95.31, p=0.285.
  - Bootstrap (extras with permission): 1,000 resamples of the difference give a 95% interval of 0.59 to 61.67 weeks, with 1.8% of resamples below zero. [confirm the number of resamples in the Extras sheet]
  - Synthesis: the evidence leans towards a gap, and the size of the gap depends on a handful of albums. This is the core Critical Evaluation sentence of Section 2.
- Why should you care? (about 35 words). A label that picks a genre for chart longevity has weak evidence for choosing between these two. Advice: look at album-level history before signing, and treat the 28-week gap as an upper bound that a few hits drive.
- Phrases (point-counterpoint, CE10): point "The direction favours Hip-Hop/Rap."; evidence "Welch t=1.80, p=0.076"; positive evaluation CE1 "Similarly, the bootstrap interval leans the same way."; counterpoint CE7 "However, ..." with the 99th percentile check; synthesis "While the test leans one way, the check shows the gap depends on a handful of albums."; AN6 "Therefore, a label should check album histories."

#### 2.3 Chi-square (155 words). Table 8.

- Question: Is the genre mix different in the top half and the bottom half of the Max RS Rank?
- P1 (about 80 words). Two-sample test of independence on genre by top half or bottom half (n 520): chi-square 10.49, df 4, p=0.033, so I reject independence at 5%. Shares in the top half: Hip-Hop/Rap 63.9%, Country/Rock n' Roll 58.8%, Soul/Blues/Jazz 54.5%, Other 48.3%, New Wave/Indie Rock 42.9%. One-sample test: the genres are not equally common (chi-square 105.41, df 4, p<0.001, from 176 albums in the largest group to 58 in the smallest).
- Derived variable (about 20 words, CO and CE): top half means a Max RS Rank of 250 or better, so a rank becomes two categories. This loses information, and the cut-off of 250 is my choice (the middle of the scale), so I read the shares as approximate.
- Count rule (about 20 words): the smallest observed count is 22 and the smallest expected count is 27.55, above the class rule of about 20, so the test is valid.
- Why should you care? (about 40 words). Critics put Hip-Hop/Rap in the top half more often than New Wave/Indie Rock. This is an association in this dataset and gives no cause. Advice: a curator or label that follows critical favour can use genre as a guide, with the caveat of the 2020 list rebuild (section 3.1 conjecture).
- [OPTIONAL Excel add] small table of expected counts so that 27.55 is visible.
- Phrases: CO3 "The chi-square test fits because both variables are categorical."; AN2 "According to Table 8,..."; AN8 "Taken together, genre differs between halves, and this is an association."

### Section 3: Regression analysis

#### 3 Question and hypotheses (160 words). Heading "3 Regression analysis", subsection 3.1 for results.

- S1 Question: Which album characteristics go with a better Max RS Rank?
- S2: Max RS Rank is the dependent variable, and a lower number is a better rank. A negative coefficient means a better rank.
- Five hypotheses (one bullet each, about 22 words: sign plus reason). Source of reasons: `ib1500/music/regression-hypotheses.md`.
  1. Wks on Billboard, negative: albums with long chart runs reach many listeners and critics tend to reward that.
  2. Age, positive: many top albums come from artists in their twenties in the rock era, and older artists appear through compilations.
  3. Woman (1 for a woman, 0 otherwise), positive: women are 15% of albums, so the lists lean on male artists.
  4. Hip-Hop/Rap (1 or 0), negative: the best-of-three-lists rule gives each album three chances and Table 7 shows the lowest average rank number for the genre.
  5. New Wave/Indie Rock (1 or 0), positive: Table 7 shows a high average rank number.
- S last: The reference group is men and mixed acts in the other three genres. Hypotheses 4 and 5 use Table 7, which I saw before I wrote them, and I set all five before I ran the regression. (Honest statement of when hypotheses 4 and 5 were formed. REQUIRED in the draft.)
- Trap: five items, five bullets. Skip any adjective triplets in the reasons (B6).
- Phrases: CO2 "A negative coefficient means a better rank."; AN1 one reason sentence per hypothesis ("One possible explanation is..." at most twice in total); CE11 not used here.

#### 3.1 Results (260 + 185 + 70 + 70 words). Table 9, Figure 8, Figures 9a and 9b (OPTIONAL).

Table 9: "Regression of Max RS Rank on five predictors (n 426, R-squared 2.4%)" with coefficient, SE or t, p-value, Lower 95%, Upper 95%, the rows "R-squared" (in %) and "# Observations" that the brief's table shows, and the star note (* p<0.1, ** p<0.05, *** p<0.01). [Excel Section 3 Regression L16:Q22]

Results per variable (about 45 words each). Order for every variable: statistical significance, whether the sign matches the prediction, value with t and p, whether the size is large or small, one reason. Non-significant coefficients get no interpretation as an effect (cohort feedback).
- Wks on Billboard: b = -0.178, t = -1.74, p = 0.082. The sign matches my prediction. It is significant at 10% and not at 5%. 100 more weeks go with a Max RS Rank 17.8 places better, a small shift on a 500-place scale. [Why, conjecture: long chart runs expose albums to more critics (label as conjecture).]
- Age: b = 0.887, p = 0.388. I predicted a positive sign and the coefficient cannot be told apart from zero, so the data do not support the prediction. The interval [Lower, Upper] includes zero and large values on both sides. Why (conjecture): critics judge the album, and the age of the artist enters only through the era.
- Woman: b = 16.37, p = 0.423. Same reading: the prediction is not supported. The data have only about 100 albums by women, which keeps the interval wide. Why (conjecture): the albums already passed the critics' selection, so a rank gap by gender is small among them, which fits the interval in Section 2.1.
- Hip-Hop/Rap: b = -15.50, p = 0.486. Same reading. The 2020 list has about three times as many rap albums as the 2003 list [fn2 already carries the source; add the number only after confirming it on the page], and the best-of-three rule may explain the low average rank in Table 7. This is a conjecture.
- New Wave/Indie Rock: b = 33.35, t about 1.93, p = 0.055. The sign matches. It is significant at 10% and not at 5%. These albums rank about 33 places worse than the reference genres, other things equal. [confirm t from Table 9]
- Summary sentence: all five signs match my predictions, two predictions are supported at 10% (Wks, New Wave/Indie Rock) and none at 5%. Cohort feedback: a prediction without a significant coefficient is reported as not supported, and "the sign matches" is a side remark.
- Phrases: AN2 "According to Table 9,..."; CO2 "I find no detectable relationship." for the three non-significant coefficients; AN1 "One possible explanation is..." for Wks and Hip-Hop/Rap, labelled conjecture; AN5 "In contrast to Wks, Age..." once; AN6 "As a result, 100 more weeks go with a rank 17.8 places better."

Overall model (about 185 words, including the worked example and next steps). Footnote 7.
- S1: R-squared is 2.4% (adjusted 1.3%), so the model explains 2.4% of the variation in Max RS Rank. [Excel R-squared in %]
- S2: The F-test gives F=2.09, p=0.066, so the five variables together are significant at 10% and not at 5%. The standard error of the regression is 147.9 ranks and 426 albums enter the model.
- S3: A low p-value would measure how surprising the data are under zero effect and says nothing about size. [fn7] The coefficients here are small relative to a 500-place scale.
- Worked example: a man (Woman = 0) with a New Wave/Indie Rock album, 100 weeks on the chart, age 30: 217.76 - 0.178 × 100 + 0.887 × 30 + 33.35 = 259.9. The model predicts a rank near 260. [state the reference group; show the arithmetic once]
- Fit: 97.6% of the variation remains unexplained, so the model predicts rank poorly and I use it to describe the data.
- Who would care (cohort feedback, about 25 words): a label or a critics' panel that decides which albums to back or reissue gets a weak guide and a short list of variables to add.
- Next steps: Release Year, Peak Billboard Position, Member Count and Debut are in the raw data and I did not select them. Release Year is the first candidate, because Section 4 gives a reason (decade means of Wks run from 46 to 195).
- Phrases: AN8 "Taken together, 97.6% of the variation stays unexplained."; CE3 "This view is supported by Wasserstein and Lazar (2016)."; AN6 "As a result, I use the model to describe the data."; AN3 "For example, a man with a New Wave/Indie Rock album..."

Assumption check (about 70 words, Figures 9a and 9b if built). Footnote 6.
- S1: The residuals centre on zero (median -7.3) and look roughly symmetric, but their histogram is flat-topped, so they are not normal (Figure 9a).
- S2: Their spread is similar across low, middle and high predicted ranks (SD 149, 143, 149; Figure 9b).
- S3: The largest correlation between two predictors is -0.23, so collinearity is small.
- S4: With 426 albums the p-values should be close to reliable. [fn6]
- S5: Albums by the same artist may share traits, which would make the standard errors too small. This is a limit I cannot test with this data.
- Source note: the dossier's phrase "roughly symmetric, right-skewed" was wrong for residuals; the right skew belongs to Wks. Use S1 above.
- Phrases: CE3 "This is supported by Lumley et al. (2002)." limited to what the abstract says; CE11 "Despite this check, albums by the same artist may share traits."; AN1 conjecture label for the dependence limit.

Robustness (about 70 words, extras with permission, one cuttable block). Footnote 8.
- Validation: with a 70/30 split the out-of-sample R-squared is -4.3% (RMSE 144.1 against 141.1 for the mean), so the model predicts worse than the average.
- Imputation: with 679 albums and multiple imputation, Wks has b = -0.173 (p=0.028) and New Wave/Indie Rock has b = 38.3 (p=0.0065). [fn8] This assumes the data are missing at random.
- Point-counterpoint synthesis: the complete-case model shows no result at 5%, and the imputed model shows two. The sample size (426 against 679) drives the difference. Both models agree on small effects, and the validation shows no predictive power.
- Phrases (CE10 frame): point "The complete-case model finds no result at 5%."; counterpoint CE7 "In contrast, the imputed model finds two (Sterne et al., 2009 on the method)."; CE2 "Moreover, both agree on small effects."; synthesis "While the sample size drives significance, neither model predicts well."

### Section 4: Conclusion (310 words)

Summary (150 words). Lead criterion: Analysis, Critical Evaluation. All four present (7B). One block of sentences, each with its number:
- S1 Descriptives: Wks has a long right tail (median 44.5 weeks); genres differ in size (33.5% Soul/Blues/Jazz) and women are 15% of albums.
- S2 CIs: the mean Max RS Rank is 239.0 for men and 262.9 for women, and the intervals overlap.
- S3 Tests: Hip-Hop/Rap spends 28 more weeks on the chart than New Wave/Indie Rock (p=0.076), and genre differs between the top and bottom half of the ranking (p=0.033).
- S4 Regression: five variables explain 2.4% of the variation in Max RS Rank, and no coefficient reaches 5%.
- S5 Take-away: critical rank has a loose link with chart longevity and with artist traits, and genre carries the most signal.
- S6 Advice: for a label, genre gives a weak guide and album history gives more information than any of these five variables.
- Phrases: AN8 "Taken together,..." once for the take-away; AN6 "As a result, ..." for the advice; AN5 one comparison (men and women or the two genres). No "In conclusion" or "Overall," opener (D3).

Data quality and limits (160 words). Lead criterion: Critical Evaluation. All four present (7B). Each limit has a reason and an effect on the conclusions:
- Selection: all albums are on Rolling Stone lists, so ranks run from 1 to 500 and the results cover ranked albums only.
- Measurement: Max RS Rank takes the best of three lists built by different panels [fn2], and Wks comes from a US chart that changed its counting in 2014 [fn3]. Albums released in 2010 or later average 195 weeks against 46 to 67 for each earlier decade (Raw Data), which fits the counting change. This is a conjecture because the data hold no direct test.
- Missing data: 38% of albums leave the regression. Albums with no Wks average a worse Max RS Rank (280.0 against 237.1, intervals do not overlap), so complete cases leave out lower-ranked albums, and the imputed model changes two p-values. Complete-case conclusions describe albums that charted.
- Omitted variables: Release Year and the three unused variables may drive both rank and weeks.
- Design: observational data show association and give no cause. Hip-Hop/Rap and Other have 61 and 58 albums.
- Multiple tests (OPTIONAL, needs permission, about 25 words): I ran about ten tests, so one p-value below 5% can occur by chance. The chi-square result (p=0.033) is the one most exposed to this.
- The section ends on the advice or the last limit. No outlook sentence (A8).
- Phrases: CE11 "Despite this limit,..." once; AN1 conjecture label for the 2014 counting change; CE8 "However,..." for the omitted-variable point; AN3 "For example, albums from 2010 on average 195 weeks...".

### Section 5: Infographic (about 40 counted words plus the image)

- Essay text: the title question, one caption sentence, one source sentence pointing to the Excel tab.
- Title question (Option A, [confirm against the final infographic]): "Which genres do Rolling Stone critics rank highest, and do those albums last longer on the Billboard 200?"
- Graphs (3 to 5, high-resolution, no gridlines): (1) average Max RS Rank by genre with 95% CIs, (2) share in the top half by genre with 95% CIs, (3) weeks on the Billboard 200 for Hip-Hop/Rap and New Wave/Indie Rock with 95% CIs.
- Key numbers with 95% CIs (3 to 5): Hip-Hop/Rap 214.8 [177.7, 251.9] against Other 283.5 [245.0, 322.0]; top-half share 63.9% and 42.9% [add CIs from the Excel]; weeks 85.6 [56.3, 114.8] against 57.6 [47.3, 67.9]. [confirm all against the Section 5 tab]
- Message: genres differ a little and the intervals overlap, so no genre is reliably ahead.
- Infographic text at most 80 words, one sources line, CIs drawn on the graphs (cohort feedback), image quality high, one clear message.
- The student builds the image from the Excel tab.
- Phrases: AN2 "According to the Section 5 Infographic tab,..." in the source sentence; AN5 one comparison in the caption. Infographic text stays within 80 words.

## 7B. Four-criteria grid (every paragraph carries all four)

Rule (added in version 3, 23 Dec 2026): no paragraph is "only comprehension" or "only critical". Each paragraph has a lead criterion (the one the paragraph is mainly about) and a short move for each of the other three. Moves are written into sentences that already exist, so each move costs a clause.

What each move means in a data essay:

| Code | Move | Test in one line |
|---|---|---|
| CO | Comprehension: the exact term, what the number means in plain words, and why the method fits the data type | Could a reader who skipped the module say what this number means? |
| AN | Analysis: claim, then number, then reason, then link to the thread (selection, measurement, weak signal, missing data) | Is there a "so" between the number and the claim, and a link to the next or earlier section? |
| CE | Critical evaluation: one strength or weakness of the data, the method or the claim, or a competing reading of the same numbers, with its effect on the conclusion | Does one clause say what could be wrong and what that changes? |
| RE | Reflection: one first-person decision, observation or lesson, tied to a fact that happened (what I chose, kept, saw, could not test, would do next) | Is it a true statement about my own work, in 8 words or fewer? |

Reflection note (REQUIRED to read). The my.wbs table for this module lists Comprehension, Analysis and Critical Evaluation. Reflection is the fourth WBS criterion and the brief does not assess it. I include it as a light touch, so the essay reads as a person who made visible choices, and it never gets its own paragraph. Each RE move is an "I" clause inside an existing sentence. If you want a pure three-criteria essay, delete the RE column and nothing else changes.

Strength rule for CE. Every CE move names a reason and an effect ("because X, so Y changes"). A bare "this is a limitation" scores nothing. Where the data allow it, add the strength side too (what the check supports), so the paragraph weighs both.

| Paragraph | Lead | CO move | AN move | CE move | RE move |
|---|---|---|---|---|---|
| 1.1 P1 data and rows | CO | Each row is one album. Five variables: two continuous, two categorical, one rank. | The five give every method of the module a variable (links to Sections 2 and 3). | The data are secondary and observational, and the module team altered the file, so they show who is on the lists and say nothing about why they are there. | I chose these five (student slot). |
| 1.1 P2 variable bullets | CO | Each bullet: what it measures and its units; 1 is best for Max RS Rank. | Each bullet names the method that uses the variable (Wks in 2.2 and 3; Genre in 2.3; Gender in 2.1). | One limit per bullet, with its effect (band has one Age, so spread is hidden; best-of-three rank looks better than one list). | I cannot rebuild the three single-list ranks, because the file holds only the best. |
| 1.1 P3 population | CE | Population: albums critics judged among the best. | So results cover listed albums only (scope sentence, thread idea 1). | Selection: every album is already a success; the 2003 and 2020 polls differ. | I do not extend the results to all albums. |
| 1.2 pasos 1 a 5 cleaning | CO | Raw 697, cleaned 686, loss 1.58%; what duplicate and invalid mean here. | Duplicates are the only action that changed the row count (Table 2). | Outliers above the 99th percentile are kept because they are valid values, and they pull means up, so Section 2.2 tests the effect. | (OPTIONAL, paso 5) I have left out Release Year, which holds two impossible values (1884 and 2063). |
| 1.2 pasos 6 a 12 missing data | CE | A blank is a missing value; counts after cleaning are Wks 114, Age 4, Genre 161, Gender 10, Rank 7 (raw 164 and 11 for Genre and Gender); each test uses the albums that have the values it needs. | 426 of 686 (62%) enter the regression, which links to Section 3 (thread idea 4). | Albums with no Wks average a Max RS Rank of 280.0 against 237.1 (CIs do not overlap), so missing weeks follow a pattern and complete cases drop lower-ranked albums. | (OPTIONAL) I leave blanks as they are in the main model and test imputation in 3.1. |
| 1.3.1 Wks and opening sentence | CO | Wks, Age and Max RS Rank are whole numbers treated as continuous throughout (brief NB). Mean above median means right skew; the median is the typical value; central 50% in plain words. | Skew leads to Welch in 2.2 and to a caution about means. | Poisson fits poorly (SD 75 against 8), so any count-model reasoning would mislead. | I check this tail before I trust a mean. |
| 1.3.1 Age | CO | Mean 29.66 above median 27 with a long right tail, so the median is the typical value; central 50% is 24 to 31; Poisson-like shape (SD 9.4 against 5.4). | Typical artist is in the mid-twenties at release. | Bands have one Age, so the spread among members is invisible. | I report the median as the typical value. |
| 1.3.1 Max RS Rank | CO | Roughly flat, like a uniform on 1 to 500; lower is better. | Mean 244 is a slightly better rank than the middle (250.5). | The best-of-three rule shifts ranks towards the top, so a flat shape is partly a product of the rule. | I note this before I read any group average. |
| 1.3.2 discrete | CO | Counts and shares; mode is the most common category. | Groups under about 20 cause test problems, which 2.3 checks (thread idea 3). | The lists record who got recorded and canonised (women 1 in 7), which is selection by critics and says little about listeners' taste. | I keep Other and Hip-Hop/Rap as groups even though they are the smallest. |
| 1.3.3 P1 correlations | AN | r shows direction and strength; r squared is the shared share (1%, 0.4%, 0.6%). | Each r is tied to its figure and to the regression that follows, and each pair gets a reason or a reason for its absence (brief), labelled conjecture. | Correlation gives no cause, and Pearson r moves with a few long chart runs. | I read r of -0.10 as weak and expect a weak model. |
| 1.3.3 P2 averages | AN | Lower average rank is better; five genre averages and three gender averages. | The genre gap is larger than the gender gap, which sets up 2.1 and 3. | Averages come from groups of 58 to 509 albums and have no intervals yet, so a gap here can be noise. | I saw Table 7 before I wrote hypotheses 4 and 5 (stated in Section 3). |
| 2.1 P1 | CO | A 95% CI is the range of means that the data support. | Intervals overlap, so the 23.9-rank gap could be sampling error. | The women's interval is wide because n is 100. | I used the class overlap rule first. |
| 2.1 P2 point-counterpoint | CE | Overlapping 95% intervals mean the data cannot separate the two means, so the difference is not statistically reliable. | Point (overlap), counterpoint (overlap is a rough guide), synthesis (the regression agrees, p 0.423). | Greenland et al. (2016) and Wilke (2019) warn that overlap alone misleads; the women's interval spans 57 ranks. | I checked the overlap against the regression. |
| 2.1 Why should you care | AN | Plain reading: no reliable rank gap among listed albums. | Advice follows from the number: no rank-based reason to avoid women artists. | The women's interval runs from 234.5 to 291.4, so equal treatment is not proven. Schmutz and Faupel (2010) fit the 15% share. | I do not read this as proof of equal treatment. |
| 2.2 method and P1 | CO | Welch fits unequal spreads (SD 112.3 and 55.9, n 59 and 115) and two groups of one variable; null in words, two-sided at 5%; p of 0.076 is between 0.05 and 0.10. | Result leads to the check in P2. | The 10% line is a convention, and 5% is the module rule. | I report p as it is and do not call it significant at 5%. |
| 2.2 P2 point-counterpoint | CE | Bootstrap (1,000 resamples) gives a 95% interval of 0.59 to 61.67 weeks. | Point, evidence, counterpoint, synthesis (CE10 frame). | Two albums above the 99th percentile move the gap from 28 to 11 weeks (p=0.285). | I reran the test without them. |
| 2.2 Why should you care | AN | A 28-week gap is the headline number. | Advice: check album-level history before signing. | Treat 28 weeks as an upper bound that a few hits drive. | I would not use genre alone to pick an act. |
| 2.3 | CO | Chi-square fits two categorical variables (top half is a derived category: rank 250 or better, my cut-off, information lost); df, n and p given; one-sample test says genres are unequal. | Top-half share by genre gives a pattern (Hip-Hop/Rap 63.9%, New Wave 42.9%). | The count rule holds (smallest expected 27.55), and the result gives association with no cause. | I checked the count rule before I trusted the p-value. |
| 2.3 Why should you care | AN | Plain reading: critics place Hip-Hop/Rap in the top half more often. | Advice for a curator or label. | The 2020 rebuild may explain part of it (fn 2; conjecture). | I label the rebuild reason as a conjecture. |
| 3 question and hypotheses | CO | Dependent variable, dummy coding, reference group, meaning of a negative sign. | One reason per hypothesis (thread idea 3). | Hypotheses 4 and 5 use Table 7, so they are partly data-led. | I wrote hypotheses 4 and 5 after I saw Table 7 (REQUIRED statement). |
| 3.1 per variable | AN | Order per variable: significance, sign against prediction, b with t and p, size on a 500-place scale. | A prediction without a significant coefficient is reported as not supported. One reason (conjecture) for every variable, including Age and Woman. | A non-significant coefficient shows no detectable relationship, and the interval includes zero. | I do not read non-significant coefficients as effects. |
| 3.1 overall model | CO | R-squared 2.4% (adjusted 1.3%); F and p; standard error 147.9 ranks; worked example (259.9). | 97.6% unexplained, so the model describes the data and does not predict. Who would care: a label or critics' panel (a weak guide, a list of variables to add). | Wasserstein and Lazar (2016): p says nothing about size. Out-of-sample R-squared is -4.3%. | I use the model to describe. Release Year is my next variable. |
| 3.1 assumptions | CE | Residuals centre on zero, are not normal, have similar spread; largest predictor correlation -0.23. | Lumley et al. (2002): with 426 albums the p-values should be close to reliable. | Albums by one artist may share traits and make the standard errors too small. | I cannot test the dependence with this data. |
| 3.1 robustness | CE | Complete cases (426) and imputation (679) answer different questions. | Point-counterpoint: no result at 5% against two results; sample size drives the gap. | Imputation assumes data missing at random (Sterne et al., 2009). | I ran both and report both. |
| 4 summary | AN | Each sentence carries its number and its section. | Take-away: loose link with longevity and traits; genre has the most signal; advice for a label. | Weak signal everywhere (R-squared 2.4%), so the advice is a weak guide. | What I would do first with more time (add Release Year). |
| 4 data quality and limits | CE | Each limit named exactly (selection, measurement, missing data with the 280.0 against 237.1 evidence, omitted variables, design). | Each limit has its effect on the conclusion. | The 2014 counting change fits the 195-week figure, and it stays a conjecture. | I could not test the counting change directly. |
| 5 infographic | AN | One question, 3 graphs, 3 numbers with 95% CIs. | The message follows from the CIs. | Overlap, so no genre is reliably ahead. | OPTIONAL: none (80-word limit). |

Word cost. These moves fit inside existing sentences, so each costs a clause. The final figures are in section 5 (2,940 words planned, 60 below the limit). Recount after every block (section 11, step 6).

## 7C. Brief compliance checklist (audit of 23 Dec 2026)

Sources for the audit: assessment brief (pp. 1 to 9), my.wbs marking table (13 Dec 2026 printout), professor's example essay, Week 2 seminar critique template, Week 10 "Writing about data", Cohort Feedback 24-25, and the workbook `IB1500-Music-Section1.xlsx` (numbers recalculated).

| Requirement (source) | Where in this outline | Status |
|---|---|---|
| Dataset type: observational or experimental, primary or secondary (brief 1.1) | 1.1 P1 S2 | Covered |
| Each variable: scale, what it measures; table with Variable, What it measures, Details, Type (brief 1.1) | 1.1 P2 bullets, Table 1 | Covered. Student's saved Table 1 has no group count, so nothing to fix; OPTIONAL typo fixes in the Max RS Rank row |
| Population (brief 1.1); three template questions: measured well, special sample, where results apply (example essay) | 1.1 P2, P3 | Covered |
| Licence and reference of the data (brief, referencing) | Footnote 1 | Open: V0, confirm title and year |
| Number of duplicates stated (brief 1.2) | 1.2 paso 2 | Gap closed: 8 identical, 3 conflicting |
| Action list, sample size table, missing and outlier table (brief 1.2) | 1.2 pasos 1 a 4 y 6, Tables 2 and 3 | Covered. Fix: Table 3 has a raw column (114, 4, 164, 11, 7) and an after-cleaning column (114, 4, 161, 10, 7); the outline mixed the raw counts with after-cleaning sample sizes, and now names both |
| Does missing data follow a pattern, and what does it do to the conclusions (brief, missing data box) | 1.2 pasos 9 a 12, Section 4 | Gap closed: albums with no Wks rank worse (280.0 against 237.1) |
| Decide how to treat discrete numbers and stay consistent (brief 1.3 NB) | 1.3.1 opening sentence | Gap closed |
| Per continuous variable: skew, mean or median, theoretical distribution, central 50%, typical value (brief 1.3) | 1.3.1 | Gap closed for Age (shape missing); numbers confirmed (n 682, 29.66, 27, 9.36, 24, 31) |
| Discrete variables: top category, comment, counts with percentages (brief 1.3) | 1.3.2, Table 5 | Covered |
| Correlation table, scatter plots with trendline, averages by group, bar charts (brief 1.3) | 1.3.3, Tables 6 and 7, Figures 3 and 4 | Covered |
| For each pair: context, strength, reason for the relationship or its absence (brief 1.3) | 1.3.3 | Gap closed: reasons added |
| Section 2: Question, "Why should you care?", advice, no formulas, statistic and p-value (brief 2) | 2.1, 2.2, 2.3 | Covered |
| 2.1: two CIs and a conclusion on whether the difference is reliable (brief 2.1) | 2.1 P1, P2 | Closed with the class overlap rule and the regression Woman coefficient (p 0.423). The CI of the difference was offered and declined on 23 Dec 2026, so no extra Excel block |
| 2.2: 5% test, comparable means (brief 2.2) | 2.2 | Gap closed: null in words, group sizes 59 and 115 |
| 2.3: categorical counts, low-count rule (brief 2.3, cohort feedback) | 2.3 | Gap closed: derived variable stated |
| Regression: question; why each variable and its sign before the run (brief 3) | Section 3 | Covered, with the honest statement that hypotheses 4 and 5 used Table 7 |
| Per variable: significance, sign, as predicted, coefficient and p, meaningful, why (brief 3) | 3.1 per variable | Gap closed: a conjecture for every variable; unsupported predictions stated as such (cohort feedback) |
| Sum-up, worked example, next steps with R-squared (brief 3) | 3.1 overall model | Covered; "who would care" added (cohort feedback) |
| Results table with R-squared in % and # Observations, star note (brief 3) | Table 9 | Covered |
| Conclusion: one statement from each of four sections, one take-away; data quality and limits (brief 4) | Section 4 | Covered |
| Infographic: question, 3 to 5 graphs, 3 to 5 numbers with CIs on the graph, 80 words, sources (brief 5, cohort feedback) | Section 5 | Covered |
| Word count at the start; Harvard footnotes; Excel matches essay numbering; "Computed using ToolPak" (brief) | Header, section 6, section 10 | Covered |
| Reporting format and table, figure and writing rules (Week 10) | Section 4.1 reporting row, section 10 | Gap closed: class format row added |
| Critical Evaluation at 94: evaluate and synthesise arguments, debates, original thought (my.wbs) | Sections 7B and 8, thread ideas 1 to 4 | Covered. Original thought: missing weeks follow a pattern, selection, the 2014 counting change, the 2020 rebuild |

Not covered by anything in the folder: the Week 9 "Regression Examples 2026" PDF is damaged, so I could not read the professor's regression commentary. OPTIONAL: re-download it from my.wbs.

## 8. Debate map (Critical Evaluation)

| Position | Evidence | Strength | Limit |
|---|---|---|---|
| Hip-Hop/Rap albums stay longer on the chart | Welch p=0.076; bootstrap interval 0.59 to 61.67 | Direction agrees in both | No rejection at 5%; gap depends on a few long runs (p=0.285 without the top 1%) |
| Genre has the most signal for Max RS Rank | Chi-square p=0.033; Table 7 averages 214.8 to 283.5 | Same direction in Tables 7 and 8 | p=0.033 is the result most exposed to multiple tests; New Wave p=0.055 in the regression |
| Wks and genre explain rank | R-squared 2.4%; Wks p=0.082; New Wave p=0.055; signs match | Predicted signs | Out-of-sample R-squared -4.3%; Section 4 limits |
| Missing data lowered power | Imputed Wks p=0.028, New Wave p=0.0065 | Uses 679 albums | Assumes missing at random; complete cases drop to 426 |
| Missing weeks are random | Albums with no Wks average 280.0 against 237.1; CIs do not overlap | Direction is clear and uses the module CI rule | The cause (never charted) is a conjecture; the check is in Section 1 Data Cleaning A41:H45 (B45 pending) |
| Women's albums rank worse | Mean difference 23.9 with overlapping 95% CIs; regression Woman coefficient 16.4, p=0.423 | Sign and size agree | Intervals overlap and the regression p-value is far above 0.10 |
| Judgement | The data carry weak signals; genre has the most; the sample is selected | | |

## 9. Number ledger (every figure in the essay has a cell)

| Quantity | Value | Excel location |
|---|---|---|
| Observations before and after cleaning | 697, 686, 1.58% | Section 1 Data Cleaning A1:C2 |
| Duplicates | 8 identical rows removed; 3 conflicting IDs resolved | Data Cleaning E14, A22:A28 |
| Missing counts before cleaning (column B) and after cleaning (column F) | before: 114, 4, 164, 11, 7; after: 114, 4, 161, 10, 7 (confirmed in the student's saved sheet, 23 Dec 2026) | Data Cleaning B14:B19 and F14:F19 |
| Wks: n, mean, median, mode, SD, Q1, Q3, min, max | 572, 64.27, 44.5, 19, 75.14, 20.25, 81, 1, 741 | Descriptive A1:J5 |
| Age: n, mean, median, SD, Q1, Q3, min, max | 682, 29.66, 27, 9.36, 24, 31, 17, 88 (recalculated from Clean Data; confirm against Table 4) | Descriptive A1:J5 |
| Max RS Rank: n, mean | 679, 244.25 | Descriptive A1:J5 |
| Genre counts | 176, 144, 86, 61, 58 | Descriptive A9:C24 |
| Gender counts | 513, 100, 63 | Descriptive A9:C24 |
| Correlations | -0.10, 0.06, -0.08 | Descriptive A26:D30 |
| Average Max RS Rank by genre and gender | 214.8, 226.2, 233.5, 270.0, 283.5; man 239.0, mixed 262.4, woman 262.9 | Descriptive A33:C44 |
| CI men and women, mean | 239.0 [226.4, 251.6] n 509; 262.9 [234.5, 291.4] n 100 | Section 2 CI |
| CI men and women, top-half share | 53.8% [49.5, 58.2]; 48.0% [38.2, 57.8] | Section 2 CI |
| Max RS Rank when Wks is missing or present (REQUIRED Excel add) | 280.0 [255.8, 304.1] n 113; 237.1 [225.0, 249.2] n 566 | Section 1 Data Cleaning A41:H45 (helper columns Clean Data M:N) |
| Group sizes for the t-test | Hip-Hop/Rap n 59, SD 112.3; New Wave/Indie Rock n 115, SD 55.9 | Section 2 T-test |
| Welch test | 85.56, 57.60, diff 27.96, t 1.80, df 73.07, p 0.076 | Section 2 T-test |
| Sensitivity (below 99th percentile 411.44) | t 1.07, df 95.31, p 0.285 | Section 2 T-test or Extras [confirm] |
| Bootstrap | 0.59 to 61.67; 1.8% below zero | Extra B |
| Chi-square, two-sample | 10.49, df 4, p 0.033; n 520; min observed 22; min expected 27.55 | Section 2 Chi-Square |
| Top-half shares | 63.9%, 58.8%, 54.5%, 48.3%, 42.9% | Section 2 Chi-Square |
| Chi-square, one-sample | 105.41, df 4, p<0.001 | Section 2 Chi-Square |
| Regression coefficients | 217.76; -0.178; 0.887; 16.37; -15.50; 33.35 | Section 3 Regression L16:Q22 |
| Regression p-values | 0.082; 0.388; 0.423; 0.486; 0.055 | Section 3 Regression |
| R-squared, adjusted, F, Sig F, SE, n | 2.4%, 1.3%, 2.087, 0.066, 147.87, 426 | Section 3 Regression |
| Residual checks | median -7.3; SD by thirds 149.1, 143.4, 149.2; max correlation -0.23 | Section 3 Regression H:I and summary (OPTIONAL build) |
| Out-of-sample R-squared, RMSE | -4.3%; 144.11 against 141.11 | Extra A |
| Imputation | Wks -0.173 (p 0.028); New Wave 38.3 (p 0.0065); 679 albums | Extra C Pooling |
| Wks by release decade | 45.5, 54.0, 66.5, 62.3, 57.8, 195.1 (n 36 from 2010) | Raw Data check that the Excel does not hold yet [OPTIONAL: add a small table or label as conjecture] |

## 10. Tables and figures map (proposed titles, matched to the Excel before drafting)

| Essay | Proposed title | Excel location |
|---|---|---|
| Table 1 | Variables used and how each is measured | Section 1 Data Cleaning A4:D10 |
| Table 2 | Sample size before and after cleaning | Section 1 Data Cleaning A1:C2 |
| Table 3 | Missing values and issues by variable | Section 1 Data Cleaning A13:F19 |
| Table 4 | Weeks on Billboard, artist age and Max RS Rank: summary statistics | Section 1 Descriptive Statistic A1:J5 |
| Table 5 | Albums by genre and artist gender | Section 1 Descriptive Statistic A9:C24 |
| Table 6 | Correlations between the three continuous variables | Section 1 Descriptive Statistic A26:D30 |
| Table 7 | Average Max RS Rank by genre and by artist gender | Section 1 Descriptive Statistic A33:C44 |
| Table 8 | Genre by top half and bottom half of Max RS Rank | Section 2 Chi-Square |
| Table 9 | Regression of Max RS Rank on five predictors | Section 3 Regression L16:Q22 |
| Figures 1a to 1c | Histograms of weeks on Billboard, artist age and Max RS Rank | Descriptive Statistic |
| Figures 2a, 2b | Albums by genre and by artist gender | Descriptive Statistic |
| Figures 3a to 3c | Scatter plots of the three continuous pairs | Descriptive Statistic |
| Figures 4a, 4b | Average Max RS Rank by genre and by gender | Descriptive Statistic |
| Figures 5, 6 | Mean Max RS Rank and top-half share by gender, with 95% CIs | Section 2 CI |
| Figure 7 | Mean weeks on Billboard by genre, with 95% CIs | Section 2 T-test |
| Figure 8 | Regression coefficients with 95% CIs | Section 3 Regression |
| Figures 9a, 9b (OPTIONAL) | Residual histogram; residuals against predicted values | Section 3 Regression |

Each table and figure carries a title that states the finding or the content, a source line "Computed using ToolPak" where it applies, and the same number as in the Excel.

## 11. Drafting protocol (steps 4 to 8, one block at a time)

For each block (order: 1.1 and 1.2, 1.3, 2.1 to 2.3, 3, 4, 5):
1. I draft the block from this skeleton, with the student slot left as a marked gap.
2. The student fills the slot with a sentence of their own and checks every number against the Excel.
3. Phrase check (section 6A): every paragraph has a signpost for evidence, interpretation and link back, no phrase appears more than twice in the essay, AVOID phrases are absent, and each signpost sits next to a number or a source.
4. Voice scan (section 4.4): B1 words, "-ing" tails, contrast structures, triplets, copula avoidance, "associated with", Conclusion formulas.
5. Paragraph self-check (`templates/paragraph-self-check.md`): one point in the first sentence, evidence, evaluation, link.
6. Four-criteria check (section 7B): each paragraph has a CO, AN, CE and RE move, and each CE move names a reason and an effect. Brief check (section 7C): every requirement of the block is met.
7. Word count against the budget in section 5.

After all blocks:
8. Step 5, stress test with `critical-thinking-logical-reasoning` and `argument-rules.md` (generalisations, statistics, sources).
9. Step 6, `no-ai-slop`, then `humanizer`. Re-check numbers, citations and word count.
10. Step 7, audit with `templates/criteria-self-check.md`; verify the footnotes (DOI resolves, passage found, source opened; signs under E in `ai-writing-signs.md`).
11. Step 8, AI use note: skills invoked, the Firecrawl search agent, `ai-writing-signs.md`, the beyond-module extras (validation, bootstrap, imputation) and external sources with the student's permission. The my.wbs page on generative AI decides the wording.

## 12. Items that block or change the draft

1. REQUIRED. Upload the final saved Excel (table titles, Age and Rank descriptives, Table 1 and Table 3 numbers, chi-square expected counts, group sizes for the t-test, the five audit label fixes, the Pooling check).
2. REQUIRED. Rename the tab `infographic` (the name in the saved workbook) to `Section 5 Infographic`. The repo copy of Table 1 says "Six groups" for Album Genre, and the student's saved sheet says "Genre of album", so no fix is needed there. OPTIONAL: Table 1 pulls the text from Legend!B8, so fix the typos there ("Rolling stones" becomes "Rolling Stone", "three list" becomes "three lists").
3. REQUIRED. Read the my.wbs page on generative AI use and tell me what it allows. The AI use note depends on it.
4. DONE. The Week 5 Probability sheet is no longer in the saved workbook.
5. REQUIRED. Answer the permission question on multiple tests (yes or no, 25 words in Section 4).
6. REQUIRED before submission. Open the pages behind footnotes 2, 3, 4 and 7 and confirm the sentence (V4). Confirm the title and year of the dataset for footnote 1.
7. OPTIONAL. Residual columns and Figures 9a and 9b (the assumption check can run on the numbers alone if the Excel stays as is).
8. REQUIRED Excel add (the essay sentences rest on it): Max RS Rank by missing or present Wks (means, CIs), built in Section 1 Data Cleaning A41:H45 with helper columns Clean Data M:N; the student confirmed rows 43 and 44, and the B45 check is pending. OPTIONAL: expected-count table in Section 2 Chi-Square; Release Year by decade table.
9. OPTIONAL. Upload the ISLR PDF and re-download the damaged Week 9 "Regression Examples 2026" PDF.
10. DECIDED (23 Dec 2026). Permission question on the interval for the difference between women and men: the student said no. The essay stays inside the module and does not raise it again. If the Excel still holds the labels in Section 2 CI W1:W13, deleting them is OPTIONAL.

## 13. Skills and verification

Skills used for this outline: `system-wbs` (method and toolkit), `deep-research-wbs` (source dossier), `scientific-critical-thinking` (appraisal), `critical-thinking-logical-reasoning` (stress test of the thesis and debate map), `anthropic-skills:pdf` and `pdf-converter` (PDF intake), and the reference `ai-writing-signs.md` (voice rules). Verification: inputs read in full (V3), numbers recalculated (V4), sources at V2 and V3 as reported by the search agent with none at V4.
