# Guide, part 2: sheet "Section 1 Data Cleaning" (Mac Excel)

Sheet name exact: `Section 1 Data Cleaning` (place it between Raw Data and Clean Data, optional).
Typed formulas use only class functions: COUNTIF, COUNTBLANK, QUARTILE.EXC, PERCENTILE.EXC.

## A. Top table (A1:C2)
A1 `Number of observations before cleaning`; B1 `Number of observations after cleaning`; C1 `% loss after cleaning`.
A2 `=COUNTIF('Raw Data'!A2:A698,"*")` 697; B2 `=COUNTIF('Clean Data'!A2:A687,"*")` 686; C2 `=(A2-B2)/A2` format Percentage with 2 decimals: 1.58%.

## B. Variable table (A4:D10)
Headers A4 `Variable Name`, B4 `What it measures`, C4 `Details`, D4 `Type`. Rows 5 to 10: ID, Wks on Billboard, Age, Album Genre, Artist Gender, Max RS Rank (texts as in the chat message).

## C. Outlier limits (A30:B38), built before the issue table because D15 and D16 read B35 and B36
B31 `=QUARTILE.EXC('Raw Data'!E2:E698,1)` 20; B32 `=QUARTILE.EXC('Raw Data'!E2:E698,3)` 81; B33 `=B32-B31` 61; B34 `=B32+1.5*B33` 172.5;
B35 `=PERCENTILE.EXC('Raw Data'!E2:E698,0.99)` 403.52; B36 `=PERCENTILE.EXC('Raw Data'!G2:G698,0.99)` 68.12;
B37 `=COUNTIF('Raw Data'!E2:E698,">"&B34)` 34; B38 `=COUNTIF('Raw Data'!E2:E698,"<"&PERCENTILE.EXC('Raw Data'!E2:E698,0.01))` 0.

## D. Issue table (A13:F19)
B: COUNTBLANK of Raw Data (A, E, G, C, D, H rows 2:698): 0, 114, 4, 164, 11, 7.
D14 `=COUNTIF('Raw Data'!K2:K698,"duplicate")/2` 11; D15 `=COUNTIF('Raw Data'!E2:E698,">"&B35)` 5; D16 `=COUNTIF('Raw Data'!G2:G698,">"&B36)` 6;
D17 `=COUNTIF('Raw Data'!C2:C698,"Soul/Blues/Jaz")` 14; D18 `=COUNTIF('Raw Data'!D2:D698,"Mxed")` 11; D19 `=COUNTIF('Raw Data'!H2:H698,"<1")` 1.
F: COUNTBLANK of Clean Data (A, B, C, D, E, F rows 2:687): 0, 114, 4, 161, 10, 7.

## E. Action list (A21:A28), analytical version: action, reason, evidence
A21 `Action list (action, reason and evidence)`. A22, A25, A26, A27, A28 are formulas that join text and counts with `&` (D14, D17, D18, D19, F15, F17, D15, D16). A23 and A24 are typed text.
Each text piece inside a formula stays under 255 characters (Excel limit). Line 7 points to the sensitivity check in Section 2 T-test (F13).
