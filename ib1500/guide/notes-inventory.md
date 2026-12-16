# Inventory of notes and explanatory text in the Excel file

Source: `ib1500/music/IB1500-Music-Section1.xlsx` (reference workbook, same cell addresses as the rebuild unless stated) and the assessment brief (`1ae35a66-Assesment.pdf`, read as text).

Status codes
- **REQ**: the brief asks for it.
- **LABEL**: short label needed to read a table. Keep.
- **OPT**: note added by me. The brief does not ask for it. Safe to delete.
- **SCAF**: build scaffolding (how-to steps, check values). Never goes in the submitted file.

## What the brief asks for in the Excel file (verbatim sources)
1. "if ToolPak is used clearly indicate that with 'Computed using ToolPak.'" (general rules and Section 1).
2. Section 1 cleaning: identify duplicates and resolve conflicting IDs; for each variable identify missing values, detect issues, count problematic observations, decide actions; "apply data cleaning steps and document your action list"; "calculate the sample size before and after cleaning and calculate the % loss".
3. Missing data: "you should document what you did".
4. Numbers and titles for tables and figures so the essay can reference them ("assign numbers and titles to tables and figures").
5. Formulas readable and clickable (no pasted numbers when a formula can be used).
6. Section 2: the Excel "should contain your estimations for the tests (the values of statistics and p-values) and should clearly indicate the data that was used in the tests".
7. Infographic section: the Excel "should show how you estimated each statistic" and the confidence intervals mentioned.

The teacher's Week 4 solutions Excel contains no explanatory notes: only titled tables, formulas and charts.

## Inventory by sheet

### Section 1 Data Cleaning
| Cell(s) | Content | Status |
|---|---|---|
| A1:C2 | Sample size before, after, % loss | REQ |
| A5:E10 | Variable table (name, description, type, interpretation) | OPT (supports the essay description) |
| A13:F19 | Issue table: missing, type of issue, count, action | REQ |
| C14:C19, E14:E19 | Type of issue and Action texts (short, teacher style in the rebuild) | REQ |
| A22:A28 | Action list (6 short lines in the rebuild) | REQ |
| B31:B38 | Outlier limits (IQR and 99th percentile) | OPT (calculation evidence, keep if you cite them) |

### Group Data
| Cell | Content | Status |
|---|---|---|
| L1 | "Max RS Rank values copied from Clean Data after filtering..." | OPT |

### Section 1 Descriptive Statistic
| Cell | Content | Status |
|---|---|---|
| A7 | Rule: mean vs median and histogram shape decide the measure | OPT |
| A33 | Block title "AVERAGE Max RS Rank BY GROUP (Tables 5 and 6)" | REQ (table numbers and titles) |
| A45 | "Note: Max RS Rank 1 = best..." | OPT |
| Charts | Figure 1a to 4b titles | REQ (figure numbers and titles) |

### Week 5 Probability (class material, the brief does not ask for this sheet)
| Cell | Content | Status |
|---|---|---|
| A1, A12, A30, A40 | Part and question titles | LABEL |
| A41 | Definition of events A and B | LABEL |
| A27 | "Check: joints sum to 1" | OPT |
| A28 | Note about slide 13 of the seminar | OPT |
| C55 | "Sample estimate. The formal test is the chi-square..." | OPT |
| A56 | "Rows used: observations with both Gender and Rank..." | OPT |

### Section 2 CI
| Cell | Content | Status |
|---|---|---|
| D6 | Note on rank direction, T.INV and z = 1.96 | OPT |
| A513 | Data source note | OPT (headers already show the data) |
| Charts | Figure 5 and Figure 6 titles | REQ |

### Section 2 T-test
| Cell | Content | Status |
|---|---|---|
| H12 | "99th percentile of Wks (Clean Data)" | LABEL |
| F13 | "Sensitivity check: without values above the 99th percentile" | LABEL |
| F24 | H0 and H1 sentence | OPT (hypotheses belong in the essay) |
| F26 | "Means with 95% CI (for Figure 7)" | LABEL |
| A119 | Data source note | OPT |
| Chart | Figure 7 title | REQ |

### Section 2 Chi-Square
| Cell | Content | Status |
|---|---|---|
| A1 | Table title | LABEL |
| A2 | Which observations are excluded (blanks) | OPT (supports the missing-data documentation) |
| A20 | "Expected = row total * column total / grand total" | OPT |
| A39 | H0 and H1 sentence | OPT |
| A41 | One-sample chi-square title | LABEL |
| A52 | Note on why Genre x Artist Gender was not used | OPT |

### Section 3 Regression
| Cell(s) | Content | Status |
|---|---|---|
| K24 | "Computed using ToolPak" | REQ |
| U1:U8 | How-to steps and check values block | SCAF |
| U23 | Chart helper | SCAF |
| U30 | Worked example (Hip-Hop/Rap, man, 25, 50 weeks) | OPT |
| U34 | Significance-stars note | OPT in Excel (the brief asks for it under the essay table) |
| Chart | Figure 8 title | REQ |

### Extras (beyond the module, permission given)
| Sheet and cell(s) | Content | Status |
|---|---|---|
| Extra 1 Validation I24 | "Computed using ToolPak" | REQ |
| Extra 1 Validation I27:I32 | How-to steps and Python robustness line | SCAF |
| Extra 1 Validation AD10 | Check values block | SCAF |
| Extra 2 Bootstrap D12 | Check values block | SCAF |
| Extra 2 Bootstrap D18, D19 | Notes on pasted resamples and Python run | OPT |
| Extra 3 Imputed Data A709, L709, W709, AH709, AS709 | "Computed using ToolPak" (one per imputed set) | REQ |
| Extra 3 Imputed Data A682 | Yellow-cell how-to | SCAF |
| Extra 3 Pooling A17 | Check values block | SCAF |
| Extra 3 Pooling A26 | Note on degrees of freedom truncation | OPT |
| Extras Notes A1:A18 | What, why, how, assumptions for the three extras | OPT (recommended: explains the work beyond the module to the marker) |

## Totals
- REQ items: cleaning table, issue table, action list, sample size and % loss, table and figure titles, 7 "Computed using ToolPak" labels (K24, I24 and five in Extra 3 Imputed Data).
- Everything marked OPT can be deleted without changing any calculation.
- Everything marked SCAF stays out of the submitted file.
