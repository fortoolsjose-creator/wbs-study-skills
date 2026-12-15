# Guide, part 1: set up the workbook, flag duplicates, build Clean Data (Mac Excel)

Conventions: "Name box" is the small box left of the formula bar. Type exactly what is shown in `code`, then press Enter. Straight quotes only.

## Step 0. Set up
0.1 Open `82720512-Music-Dataset_2.xlsx` (sheet Data; sheet Legend can be ignored). Click Enable Editing if shown.
0.2 File > Save As. Name `IB1500-Music-MyBuild`, format Excel Workbook (.xlsx). Save. Work only in this copy.
0.3 Double-click the tab Data, type `Raw Data`, Enter.
0.4 Check: headers in row 1: A ID, B Release Year, C Album Genre, D Artist Gender, E Wks on Billboard, F Peak Billboard Position, G Age, H Max RS Rank, I Member Count, J Debut and Album. Click A1, press Cmd+Down: A698 (697 albums).

## Step 1. Flag duplicate IDs in Raw Data
1.1 K1: `Duplicate ID? (formula)`
1.2 K2: `=IF(COUNTIF($A$2:$A$698,A2)>1,"duplicate","")`
1.3 Click K2, Cmd+C. Name box `K3:K698`, Enter, Cmd+V, Esc.
1.4 Check: M1 `=COUNTIF(K2:K698,"duplicate")` gives 22 (11 IDs, each twice). Delete M1.

## Step 2. Build Clean Data
2.1 Click + at the bottom, rename the new sheet `Clean Data`.
2.2 Copy six columns from Raw Data (Name box range, Cmd+C, go to Clean Data, click the target cell, Cmd+V, Esc):
A1:A698 to A1; E1:E698 to B1; G1:G698 to C1; C1:C698 to D1; D1:D698 to E1; H1:H698 to F1.
2.3 Check headers: A ID, B Wks on Billboard, C Age, D Album Genre, E Artist Gender, F Max RS Rank. Row numbers still match Raw Data.

## Step 3. Impossible rank
Name box `F272`: value 0 (A272 is New Boots & Panties!! by Ian Dury and the Blockheads). Press Delete.

## Step 4. Recode (Find and Replace, Clean Data)
4.1 Select column D (Album Genre). Edit > Find > Replace (Ctrl+H). Options: Match entire cell contents on. `Soul/Blues/Jaz` with `Soul/Blues/Jazz`, Replace All: 14 replacements. Without Match entire cell contents the correct entries become Jazzz.
4.2 Select column E (Artist Gender). `Mxed` with `Mixed`: 11 replacements.
4.3 Interim checks (any free cell, delete after): `=COUNTIF(D2:D698,"Soul/Blues/Jazz")` 180; `=COUNTIF(E2:E698,"Mixed")` 63.

## Step 5. Delete 11 duplicate rows with helper columns and a filter
Remove Duplicates keeps the first row of each pair, which loses data in 3 pairs (gender, Member Count, rank). Rule used instead: in each pair delete the row with more blanks in Raw Data A:J; on a tie delete the later row.
5.1 Clean Data G1 `dup`, G2 `=IF(COUNTIF($A$2:$A$698,A2)>1,"duplicate","")`, fill down to G698. H1 `raw blanks`, H2 `=COUNTBLANK('Raw Data'!A2:J2)`, fill down to H698. I1 `delete`. Check K1 `=COUNTIF(G2:G698,"duplicate")` 22.
5.2 Data > Filter. G1 drop-down: only `duplicate` (22 rows).
5.3 Type `x` in column I of rows 236, 299, 318, 357, 376, 482, 522, 548, 557, 670, 676. Check K1 `=COUNTIF(I2:I698,"x")` 11.
5.4 Filter G back to all. Filter I only `x` (11 rows). Select A2:I698, Home > Delete (arrow) > Delete Sheet Rows. Turn the filter off (Data > Filter).
5.5 Check G: `=COUNTIF(G2:G687,"duplicate")` 0. Delete columns G:I and K1 (Edit > Clear > All).

## Step 6. Checks
Last row: A1, Cmd+Down gives A687. In H1:H8 type, compare, then Edit > Clear > All on H1:H8:
`=COUNTIF(A2:A687,"*")` 686; `=COUNTBLANK(B2:B687)` 114; `=COUNTBLANK(C2:C687)` 4; `=COUNTBLANK(D2:D687)` 161; `=COUNTBLANK(E2:E687)` 10; `=COUNTBLANK(F2:F687)` 7; `=COUNTIF(D2:D687,"Soul/Blues/Jazz")` 176; `=COUNTIF(E2:E687,"Mixed")` 63.
Save with Cmd+S.
