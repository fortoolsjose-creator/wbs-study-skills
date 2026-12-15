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

## Step 4. Recode
Edit > Find > Replace (Ctrl+H). Tick Match entire cell contents. Replace All.
4.1 `Soul/Blues/Jaz` with `Soul/Blues/Jazz`: 14 replacements. Without Match entire cell contents the correct entries become Jazzz.
4.2 `Mxed` with `Mixed`: 11 replacements.

## Step 5. Delete 11 duplicate rows, bottom to top
For each: Name box `676:676`, Enter (row selected), check column A, Home > Delete.
676 What's Going On (keep 427); 670 Beauty Behind the Madness (keep 35); 557 Master of Puppets (keep 280); 548 Ramones (keep 475); 522 Bookends (keep 325); 482 On the Beach (keep 155); 376 Tapestry (keep 581, has the rank); 357 Nilsson Schmilsson (keep 79); 318 Dusty in Memphis (keep 131); 299 First Take (keep 570, has Member Count); 236 That's the Way of the World (keep 592, has gender).

## Step 6. Checks
Last row: A1, Cmd+Down gives A687. In H1:H8 type, compare, then Edit > Clear > All on H1:H8:
`=COUNTIF(A2:A687,"*")` 686; `=COUNTBLANK(B2:B687)` 114; `=COUNTBLANK(C2:C687)` 4; `=COUNTBLANK(D2:D687)` 161; `=COUNTBLANK(E2:E687)` 10; `=COUNTBLANK(F2:F687)` 7; `=COUNTIF(D2:D687,"Soul/Blues/Jazz")` 176; `=COUNTIF(E2:E687,"Mixed")` 63.
Save with Cmd+S.
