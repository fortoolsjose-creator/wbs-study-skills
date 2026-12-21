Word count: 2,836 (tables and graphs excluded)

# Section 1: Data

## 1.1 Data description

The data cover albums on Rolling Stone's lists of the 500 greatest albums, published in 2003, 2012 and 2020.¹ Dalla Riva and Daniels compiled the dataset and the module team altered it, so the data are secondary and observational. In this dataset, each row is one album. I use five variables (Table 1) because they give two continuous variables, two categorical variables and one rank to explain, which lets me apply every method of the module.

TABLE 1: Variables used and how each is measured

- Wks on Billboard: weeks on the Billboard 200, a US sales chart. The count depends on the US market, and Billboard changed its method in December 2014.²
- Age: the artist's age at release. A band has one value, which hides the age spread between its members.
- Album Genre: one of five categories. Someone assigned the categories, so the boundaries are a judgement.
- Artist Gender: man, woman or mixed, as credited.
- Max RS Rank: the best rank the album reached on any of the three lists. A lower number is a better rank (1 is best, 500 is last). An album gets three chances, so this best rank tends to be a better number than a rank from one list.

Every album in the population is one that critics judged among the best, so each is already a success in one sense. The 2003 and 2020 lists came from different polls, and the 2020 list was rebuilt from more than 300 ballots.³ Max RS Rank therefore combines three differently built rankings, and my results apply to albums on these lists.

## 1.2 Data cleaning

The raw file has 697 observations and the cleaned file has 686, a loss of 11 (1.58%) (Table 2). I removed 11 duplicate rows and resolved the IDs that carried different information. Table 3 lists the other issues and my actions:

- I made the spelling consistent (Soul/Blues/Jazz in 14 rows, Mixed in 11 rows).
- I set one impossible rank (0) to blank.
- I kept the outliers above the 99th percentile (5 in Wks, 6 in Age), because they are valid values.
- I left missing values blank.

According to Table 3, the cleaned file still has 114 blank values in Wks, 4 in Age, 161 in Album Genre, 10 in Artist Gender and 7 in Max RS Rank. The regression needs all six columns, so it keeps 426 of 686 albums (62%). Albums with missing weeks may differ from the rest, and Section 3 tests how much this matters. Release Year, which I did not use, holds values from 1884 to 2063, so it needs cleaning before any later use.

TABLE 2: Sample size before and after cleaning
TABLE 3: Missing values and issues by variable

## 1.3 Descriptive statistics

### 1.3.1 Continuous variables

According to Table 4, the mean of Wks on Billboard (64.27) is above its median (44.5), so the distribution is skewed to the right (Figure 1a). The median is the better typical value, and half of the albums spent between 20.25 and 81 weeks on the chart. The shape resembles a Poisson distribution, but its standard deviation (75.14) is far above the 8 weeks that a Poisson with mean 64 gives. A few albums stay for years, with a maximum of 741 weeks.

Age has a mean of 29.66 and a median of 27, and the long right tail (maximum 88) pulls the mean up (Figure 1b). The median is again the better typical value, and half of the artists were between 24 and 31 at release. No standard distribution of the module fits this shape closely.

Max RS Rank has a roughly flat histogram (Figure 1c), as a uniform distribution on 1 to 500 would give. The mean (244.25) and median (239) sit close to the middle of the scale, and half of the albums have a rank between 118 and 371. Wks has the longest tail (skewness 4.03), so Section 2.2 checks it before trusting a mean.

TABLE 4: Weeks on Billboard, artist age and Max RS Rank: summary statistics
FIGURES 1a to 1c: Histograms of weeks on Billboard, artist age and Max RS Rank

### 1.3.2 Discrete variables

According to Table 5, Soul/Blues/Jazz is the largest genre (176 albums, 33.5% of 525) and Hip-Hop/Rap (61, 11.6%) and Other (58, 11.0%) are the smallest. New Wave/Indie Rock has 144 albums (27.4%) and Country/Rock n' Roll has 86 (16.4%). The smallest groups are small for later tests, which Section 2.3 checks. Of 676 albums with a gender, 513 are by men (75.9%), 100 by women (14.8%) and 63 by mixed acts (9.3%). Women are about one album in seven. Section 2.1 tests whether this gap in numbers carries over to rank. The mode is Soul/Blues/Jazz for genre and man for gender.

TABLE 5: Albums by genre and artist gender
FIGURES 2a and 2b: Albums by genre and by artist gender

### 1.3.3 Relationships between variables

According to Table 6, albums with more weeks on the chart have slightly better ranks (r = -0.10), which shares about 1% of the variation. Similarly, Age has a negligible link with Max RS Rank (r = 0.06, 0.4% shared), and Wks and Age are almost unrelated (r = -0.08, 0.6% shared). Figures 3a to 3c show the three scatters.

Table 7 gives the average Max RS Rank by group (lower is better). By genre, Hip-Hop/Rap has 214.8, Country/Rock n' Roll 226.2, Soul/Blues/Jazz 233.5, New Wave/Indie Rock 270.0 and Other 283.5. By gender, men have 239.0, mixed acts 262.4 and women 262.9. The gender gap is small next to the genre gap. These tables give weak signals for the regression and show the genre pattern that my hypotheses in Section 3 use.

TABLE 6: Correlations between the three continuous variables
TABLE 7: Average Max RS Rank by genre and by artist gender
FIGURES 3a to 3c: Scatter plots of the three continuous pairs
FIGURES 4a and 4b: Average Max RS Rank by genre and by gender

# Section 2: Confidence intervals and hypothesis tests

## 2.1 Confidence intervals

Question: Do albums by women have a different Max RS Rank from albums by men?

Albums by men average a Max RS Rank of 239.0 (95% CI 226.4 to 251.6, n = 509) and albums by women average 262.9 (95% CI 234.5 to 291.4, n = 100) (Figure 5). The intervals overlap, so the gap of 23.9 ranks could be sampling error. The share of albums in the top half (rank 250 or better) is 53.8% for men (49.5% to 58.2%) and 48.0% for women (38.2% to 57.8%) (Figure 6). These intervals overlap too.

Overlapping intervals can still hide a real difference.⁴ Greenland et al. (2016) and Wilke (2019) agree that overlap is only a rough guide, and the interval for the difference gives a better answer. Women minus men is 23.9 ranks (95% CI -7.1 to 55.0), and the interval contains zero.

Why should you care? Women are 15% of the albums, which is consistent with Schmutz and Faupel's (2010) finding that gender shapes the chance of consecration in popular music.⁵ Among albums already on the lists, the data cannot separate a rank gap from no gap, because the interval runs from 7 ranks better to 55 ranks worse for women. A label scouting acts should not read this as proof of equal treatment. The clearer difference is the number of women on the lists: 100 albums against 513 by men.

FIGURE 5: Mean Max RS Rank by artist gender, with 95% CIs
FIGURE 6: Share of albums in the top half by artist gender, with 95% CIs

## 2.2 t-test

Question: Do Hip-Hop/Rap and New Wave/Indie Rock albums spend a different number of weeks on the Billboard 200?

Welch's two-sample test fits because the two groups have different spreads (standard deviations 112.3 and 55.9) and I compare one variable across two groups. Hip-Hop/Rap albums (n = 59) average 85.56 weeks and New Wave/Indie Rock albums (n = 115) average 57.60, a difference of 27.96. Welch's test gives t = 1.80, df = 73.07 and p = 0.076. The p-value lies between 0.05 and 0.10.

The direction favours Hip-Hop/Rap. A bootstrap with 1,000 resamples agrees on the direction: the 95% interval for the difference is 0.59 to 61.67 weeks, and 1.8% of resamples fall below zero. However, Wks has a long right tail, and a few very long chart runs can move a mean. Without the two Hip-Hop/Rap albums above the 99th percentile (411 weeks), the difference falls to 11.10 weeks (t = 1.07, df = 95.31, p = 0.285). While the test leans one way, the check shows the gap depends on a handful of albums.

Why should you care? A label that picks a genre for chart longevity has weak evidence for choosing between these two. I therefore advise checking an album's own chart history before signing, and treating the 28-week gap as a figure that a few hits inflate.

FIGURE 7: Mean weeks on Billboard by genre, with 95% CIs

## 2.3 Chi-square test

Question: Is the genre mix different in the top half and the bottom half of Max RS Rank?

The chi-square test fits because both variables are categorical. A two-sample test of genre by top or bottom half (n = 520) gives chi-square = 10.49, df = 4 and p = 0.033, so I reject independence at 5%. The smallest observed count is 22 and the smallest expected count is 27.55, so the class rule of about 20 holds. According to Table 8, the share of albums in the top half is 63.9% for Hip-Hop/Rap, 58.8% for Country/Rock n' Roll, 54.5% for Soul/Blues/Jazz, 48.3% for Other and 42.9% for New Wave/Indie Rock. A one-sample test shows that the genres are not equally common (chi-square = 105.41, df = 4, p < 0.001).

Why should you care? Critics put Hip-Hop/Rap in the top half more often than New Wave/Indie Rock. This is an association in this dataset and gives no cause. A curator or label that follows critical favour can use genre as a guide, with the caution that the 2020 rebuild gave rap more room than the 2003 list.

TABLE 8: Genre by top half and bottom half of Max RS Rank

# Section 3: Regression analysis

Question: Which album characteristics go with a better Max RS Rank? Max RS Rank is the dependent variable. A lower number is a better rank, so a negative coefficient means a better rank. I set five hypotheses before I ran the regression, each with its predicted sign:

1. Wks on Billboard, negative: albums with long chart runs reach many listeners, which may sway critics.
2. Age, positive: the lists favour rock-era albums by artists in their twenties, so I expect older artists to rank worse.
3. Woman (1 for a woman, 0 otherwise), positive: women are 15% of albums, so I expect their albums to rank worse.
4. Hip-Hop/Rap (1 or 0), negative: the 2020 list gave rap more room, and Table 7 shows the lowest average rank number for this genre.
5. New Wave/Indie Rock (1 or 0), positive: Table 7 shows a high average rank number for this genre.

The reference group is men and mixed acts in the other three genres. Hypotheses 4 and 5 use Table 7, which I saw before I wrote them.

## 3.1 Results

Table 9 (n = 426) gives Wks on Billboard b = -0.178 (t = -1.74, p = 0.082). The sign matches my prediction, and the p-value lies between 0.05 and 0.10. 100 more weeks go with a Max RS Rank 17.8 places better, a small shift on a 500-place scale. One possible explanation is that a long chart run puts an album in front of more critics.

Age has b = 0.887 (p = 0.388). The sign matches, and the 95% interval from -1.13 to 2.90 contains zero, so I find no detectable relationship.

Woman has b = 16.37 (p = 0.423). The sign matches, and the 95% interval from -23.78 to 56.52 is wide because the data hold few albums by women.

Hip-Hop/Rap has b = -15.50 (p = 0.486). The sign matches, and the 95% interval (-59.20 to 28.20) contains zero. Table 7 shows the genre's low average rank, and the 2020 list giving rap more room may explain it. This is a conjecture.

New Wave/Indie Rock has b = 33.35 (t = 1.93, p = 0.055). The sign matches, and the p-value lies between 0.05 and 0.10. These albums rank about 33 places worse than the reference genres, other things equal.

All five signs match my predictions and no coefficient reaches 5%.

R-squared is 2.4% (adjusted 1.3%), so the model explains 2.4% of the variation in Max RS Rank. The F-test gives F = 2.09 and p = 0.066, so the five variables together give a p-value between 0.05 and 0.10. The standard error of the regression is 147.9 ranks. Wasserstein and Lazar (2016) state that a p-value does not measure the size or importance of an effect,⁶ and these coefficients are small on a 500-place scale. For example, a man with a New Wave/Indie Rock album, 100 weeks on the chart and age 30 has a predicted Max RS Rank of 217.76 - 0.178 × 100 + 0.887 × 30 + 33.35 = 259.9. With 97.6% of the variation unexplained, I use the model to describe the data. Next steps use variables I did not select: Release Year, Peak Billboard Position, Member Count, and Debut and Album. Release Year comes first, because Section 4 gives a reason.

The residuals centre on zero (median -7.3) and look roughly symmetric, but their histogram is flat-topped, so they are not normal (Figure 9a). Their spread is similar across low, middle and high predicted ranks (standard deviations 149.1, 143.4 and 149.2; Figure 9b). The largest correlation between two predictors is -0.23, so collinearity is small. Lumley et al. (2002) argue that regression stays valid in large samples without normal outcomes,⁷ so with 426 albums the p-values should be close to reliable. Despite this check, albums by the same artist may share traits, which would make the standard errors too small. I cannot test this with these data.

A 70/30 split (298 training and 128 test albums) gives an out-of-sample R-squared of -4.3% (RMSE 144.1 against 141.1 for the training mean), so the model predicts worse than the average. With 679 albums and multiple imputation, Wks has b = -0.173 (p = 0.028) and New Wave/Indie Rock has b = 38.3 (p = 0.0065).⁸ This assumes the data are missing at random. The complete-case model finds no result at 5% and the imputed model finds two. The imputed model uses 679 albums against 426, which narrows the standard errors. Both models agree on small effects, and neither predicts well.

TABLE 9: Regression of Max RS Rank on five predictors (n = 426, R-squared 2.4%). Rows: Intercept 217.76 (SE 33.25, t 6.55); Wks -0.178 (0.102, t -1.74, p 0.082)*; Age 0.887 (1.026, p 0.388); Woman 16.37 (20.43, p 0.423); Hip-Hop/Rap -15.50 (22.23, p 0.486); New Wave/Indie Rock 33.35 (17.31, t 1.93, p 0.055)*. Note: * p<0.1, ** p<0.05, *** p<0.01.
FIGURE 8: Regression coefficients with 95% CIs
FIGURE 9a: Histogram of regression residuals
FIGURE 9b: Residuals against predicted Max RS Rank

# Section 4: Conclusion

Wks on Billboard has a long right tail (median 44.5 weeks), the genres differ in size (Soul/Blues/Jazz holds 33.5% of albums) and women make up 15% of albums. The mean Max RS Rank is 239.0 for men and 262.9 for women, and the intervals overlap. Hip-Hop/Rap albums spend 28 more weeks on the chart than New Wave/Indie Rock albums on average (p = 0.076), a gap that falls to 11 weeks without two albums, and genre differs between the top and bottom half of the ranking (p = 0.033). Five variables explain 2.4% of the variation in Max RS Rank, and no coefficient reaches 5%. Critical rank has a loose link with chart longevity and with artist traits, and genre gives the clearest signal, in the chi-square test only. A label should therefore treat genre as a weak guide and look at an album's own history before relying on any of these five variables.

All albums are on Rolling Stone lists, so ranks run from 1 to 500 and the results cover ranked albums only. Max RS Rank takes the best of three lists built by different polls, and Wks comes from a US chart that changed its counting in December 2014. For example, albums released in 2010 or later average 195 weeks on the chart, against 46 to 67 weeks for each earlier decade. This fits the counting change, and it is a conjecture because the data hold no direct test. 38% of albums leave the regression, and the imputed model changes the p-values, so conclusions are less reliable for albums with missing weeks. Release Year and the three unused variables may drive both rank and weeks. The data are observational, so they show association and give no cause. Hip-Hop/Rap and Other have only 61 and 58 albums.

# Section 5: Infographic

Question: Which genres do Rolling Stone critics rank highest, and do those albums last longer on the Billboard 200?

The Hip-Hop/Rap average of 214.8 (95% CI 177.7 to 251.9) overlaps the interval of every other genre, so no genre is reliably ahead. The estimates come from the Section 5 Infographic tab of the Excel file.

INFOGRAPHIC (your image): 3 graphs, 3 key numbers with 95% CIs, text of at most 80 words. Suggested key numbers: Hip-Hop/Rap average rank 214.8 [177.7, 251.9]; New Wave/Indie Rock 270.0 [246.6, 293.5]; weeks on chart, Hip-Hop/Rap 85.6 [56.3, 114.8] against New Wave/Indie Rock 57.6 [47.3, 67.9].

---

FOOTNOTES

1. Dalla Riva, C. and Daniels, M. (n.d.) Music Dataset [Excel file]. CC BY 4.0. Supplied on the IB1500 module page and altered by the module team.
2. Billboard Staff (2014) 'Billboard 200 makeover: album chart to incorporate streams and track sales', Billboard, 19 November.
3. Fine, J. (2020) 'Remaking Rolling Stone's 500 Greatest Albums List', Rolling Stone, 22 September.
4. Greenland, S. et al. (2016) 'Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations', European Journal of Epidemiology, 31, pp. 337-350; Wilke, C.O. (2019) Fundamentals of Data Visualization, ch. 16. Sebastopol: O'Reilly Media.
5. Schmutz, V. and Faupel, A. (2010) 'Gender and cultural consecration in popular music', Social Forces, 89(2), pp. 685-707.
6. Wasserstein, R.L. and Lazar, N.A. (2016) 'The ASA statement on p-values: context, process, and purpose', The American Statistician, 70(2), pp. 129-133.
7. Lumley, T. et al. (2002) 'The importance of the normality assumption in large public health data sets', Annual Review of Public Health, 23, pp. 151-169.
8. Sterne, J.A.C. et al. (2009) 'Multiple imputation for missing data in epidemiological and clinical research: potential and pitfalls', BMJ, 338, b2393.
