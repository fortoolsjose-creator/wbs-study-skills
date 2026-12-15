# Guide, part 4A: sheet "Section 1 Descriptive Statistic", tables (Mac Excel)

Blocks: A continuous (A1:J5), B discrete (A9:C24), C correlation (A26:D30), D averages by group (A33:C45), E histogram bins (A48:D94).
Charts follow in part 4B.
Key formulas: AVERAGE, MEDIAN, MODE.SNGL, STDEV.S, QUARTILE.EXC(range,1/3), MIN, MAX, COUNT on Clean Data B (Wks), C (Age), F (Rank); COUNTIF with absolute range $D$2:$D$687 so it fills down; CORREL 3x3; AVERAGE and COUNT on Group Data; bins with COUNTIF("<"&upper)-COUNTIF("<"&lower), last bin "<=".
Checks: Wks 64.271, 44.5, 19, 75.1415, 20.25, 81, 1, 741, n 572. Age 29.6613, 27, 26, 9.3597, 24, 31, 17, 88, n 682. Rank 244.2504, 239, 453, 144.5132, 118, 371, 1, 499, n 679.
Genre counts 176, 144, 86, 61, 58 (525, blank 161). Gender 513, 100, 63 (676, blank 10).
Correlations: Wks-Age -0.0782, Wks-Rank -0.1001, Age-Rank 0.0594.
Averages: genre 233.517, 270.0143, 226.1765, 214.7869, 283.5 (n 176, 140, 85, 61, 58); gender 239, 262.92, 262.3833 (n 509, 100, 60).
Bins sums: Wks 572, Age 682, Rank 679.
