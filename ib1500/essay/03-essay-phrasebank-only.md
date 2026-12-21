Word count: 2,968 (headings, footnotes and numbers in text counted; tables and graphs excluded)

# Section 1: Data

## 1.1 Data description

Data were gathered from multiple sources at various time points during 2003, 2012 and 2020, when Rolling Stone published its lists of the 500 best albums.¹ Data for this study were collected using the Music Dataset of Dalla Riva and Daniels, which the module team altered. Throughout this paper, the term album will refer to one row of the dataset. In observational studies, there is a potential for bias from the way critics and pollsters chose the albums. A quantitative approach was employed since the five variables in Table 1 give two continuous variables, two categorical variables and one rank to explain, which lets me apply every method of the module. Differences between the 2003 poll and the 2020 poll may have influenced Max RS Rank, which combines three differently built rankings.³ Selection onto the lists makes these findings less generalisable to albums that critics did not rank. A limitation of using this kind of data is that it precludes any comparison with unranked albums, because every album is already a success in one sense.
TABLE 1: Variables used and how each is measured
- Wks on Billboard (continuous): The term Wks on Billboard refers to the weeks an album spent on the Billboard 200, a US sales chart that changed its method in December 2014.²
- Age (continuous): The term Age is generally understood to mean the artist's age at release, and a band has one value.
- Album Genre (categorical): A limitation of this study is that someone assigned the five genre categories, so the boundaries are a judgement.
- Artist Gender (categorical): Artist Gender may be divided into three main sub-groups.
  (man, woman, mixed)
- Max RS Rank (dependent, rank): The term Max RS Rank refers to the best rank the album reached on any of the three lists, where 1 is best and 500 is last.

## 1.2 Data cleaning

Table 2 compares the summary statistics for the raw file (697 observations) and the cleaned file (686 observations), a loss of 11 observations (1.58%). To identify duplicate rows, the following parameters were used: the album ID and the full row, and 11 duplicates were removed. A number of issues were identified in Table 3: Soul/Blues/Jazz was spelled inconsistently in 14 rows and Mixed in 11 rows, and one impossible rank (0) was set to blank. The study is limited by the lack of information on 114 values of Wks, 4 of Age, 161 of Album Genre, 10 of Artist Gender and 7 of Max RS Rank, which I left blank. Since the study was limited to albums with all six columns, it was not possible to use more than 426 of 686 albums (62%) in the regression. Another source of uncertainty is Release Year, which I did not use and which holds values from 1884 to 2063, so it needs cleaning before any later use.
TABLE 2: Sample size before and after cleaning
TABLE 3: Missing values and issues by variable

## 1.3 Descriptive statistics

### 1.3.1 Continuous variables

The mean score for Wks on Billboard was 64.27 weeks and the median was 44.5 (Table 4), so the distribution is skewed to the right (Figure 1a). Comparing the two results, it can be seen that the median is the better typical value, and half of the albums spent between 20.25 and 81 weeks on the chart. The most obvious finding to emerge from the analysis is that a few albums stay for years, with a maximum of 741 weeks and a standard deviation (75.14) far above the 8 weeks of a Poisson distribution with mean 64. The mean score for Age was 29.66 and the median was 27, and the long right tail (maximum 88) pulls the mean up (Figure 1b). In the current study, comparing the mean with the median showed that the mean degree of right skew in Age is modest, and half of the artists were between 24 and 31 at release. A comparison of the two results reveals that Max RS Rank has a roughly flat histogram (Figure 1c), with a mean of 244.25, a median of 239 and half of the albums between rank 118 and 371. Notice that Wks has the longest tail (skewness 4.03), so Section 2.2 checks it before trusting a mean.
TABLE 4: Weeks on Billboard, artist age and Max RS Rank: summary statistics
FIGURES 1a to 1c: Histograms of weeks on Billboard, artist age and Max RS Rank

### 1.3.2 Discrete variables

Table 5 compares the summary statistics for genre: Soul/Blues/Jazz is the largest group (176 albums, 33.5% of 525), New Wave/Indie Rock has 144 (27.4%), Country/Rock n' Roll 86 (16.4%), Hip-Hop/Rap 61 (11.6%) and Other 58 (11.0%). Figure 2b presents the breakdown of albums according to gender: of 676 albums with a gender, 513 are by men (75.9%), 100 by women (14.8%) and 63 by mixed acts (9.3%). The important point is that women are about one album in seven, and Section 2.1 tests whether this gap in numbers carries over to rank.
TABLE 5: Albums by genre and artist gender
FIGURES 2a and 2b: Albums by genre and by artist gender

### 1.3.3 Relationships between variables

Albums with more weeks on the chart show a modest correlation between Wks and Max RS Rank (r = -0.10, 1% shared), and Age has a negligible link with Max RS Rank (r = 0.06, 0.4% shared) and with Wks (r = -0.08, 0.6% shared) (Table 6, Figures 3a to 3c). Physically, this means that Hip-Hop/Rap has the best average Max RS Rank (214.8; Table 7), then Country/Rock n' Roll (226.2), Soul/Blues/Jazz (233.5), New Wave/Indie Rock (270.0) and Other (283.5), while men have 239.0, mixed acts 262.4 and women 262.9, and a lower number is better.
TABLE 6: Correlations between the three continuous variables
TABLE 7: Average Max RS Rank by genre and by artist gender
FIGURES 3a to 3c: Scatter plots of the three continuous pairs
FIGURES 4a and 4b: Average Max RS Rank by genre and by gender

# Section 2: Confidence intervals and hypothesis tests

## 2.1 Confidence intervals

Question: The first question in this study sought to determine whether albums by women have a different Max RS Rank from albums by men.

The mean score for men was 239.0 (95% CI 226.4 to 251.6, n = 509) and the mean score for women was 262.9 (95% CI 234.5 to 291.4, n = 100) (Figure 5). Comparing the two results, it can be seen that the intervals overlap, and the share of albums in the top half (rank 250 or better) is 53.8% for men (49.5% to 58.2%) and 48.0% for women (38.2% to 57.8%) (Figure 6). Several reports have shown that overlapping intervals can still hide a real difference (Greenland et al., 2016; Wilke, 2019).⁴ A comparison of the two results reveals a difference of 23.9 ranks for women minus men (95% CI -7.1 to 55.0), and the interval contains zero. However, the observed difference between women and men in this study was not significant.

Why should you care? These results are consistent with those of other studies and suggest that gender shapes the chance of consecration in popular music (Schmutz and Faupel, 2010), with women at 15% of the albums.⁵ A note of caution is due here since the interval runs from 7 ranks better to 55 ranks worse for women, so the data cannot separate a rank gap from no gap. An implication of these findings is that both the number of women on the lists (100 albums against 513 by men) and the rank gap should be taken into account when a label scouts acts.
FIGURE 5: Mean Max RS Rank by artist gender, with 95% CIs
FIGURE 6: Share of albums in the top half by artist gender, with 95% CIs

## 2.2 t-test

Question: The present study was designed to determine the effect of genre (Hip-Hop/Rap or New Wave/Indie Rock) on the weeks an album spends on the Billboard 200.

T-tests were used to analyse the relationship between genre and weeks on Billboard, and I chose Welch's version because the two groups have standard deviations of 112.3 and 55.9. The mean score for Hip-Hop/Rap (n = 59) was 85.56 weeks and the mean score for New Wave/Indie Rock (n = 115) was 57.60 weeks, a difference of 27.96. No significant differences were found between Hip-Hop/Rap and New Wave/Indie Rock at 5% (t = 1.80, df = 73.07, p = 0.076), and the p-value lies between 0.05 and 0.10. These findings suggest that Hip-Hop/Rap albums lean towards longer chart runs, and a bootstrap with 1,000 resamples gives a 95% interval of 0.59 to 61.67 weeks for the difference. These data must be interpreted with caution because Wks has a long right tail, and without the two Hip-Hop/Rap albums above the 99th percentile (411 weeks) the difference falls to 11.10 weeks (t = 1.07, df = 95.31, p = 0.285).

Why should you care? A reasonable approach to tackle this issue could be to check an album's own chart history before signing.
FIGURE 7: Mean weeks on Billboard by genre, with 95% CIs

## 2.3 Chi-square test

Question: The second aim of this study was to investigate the effects of genre on whether an album sits in the top half or the bottom half of Max RS Rank.

A p value <0.05 was considered significant. Areas where significant differences have been found include genre and the top half and bottom half of Max RS Rank (n = 520, chi-square = 10.49, df = 4, p = 0.033), so I reject independence at 5%. Table 8 compares the summary statistics for genre by half: the share in the top half is 63.9% for Hip-Hop/Rap, 58.8% for Country/Rock n' Roll, 54.5% for Soul/Blues/Jazz, 48.3% for Other and 42.9% for New Wave/Indie Rock. One interesting finding is that the genres are not equally common (chi-square = 105.41, df = 4, p < 0.001).

Why should you care? Genre appears to be linked to critical favour in this dataset, with Hip-Hop/Rap in the top half more often than New Wave/Indie Rock. A possible explanation for this might be that the 2020 rebuild gave rap more room than the 2003 list.³ These findings suggest several courses of action for a curator or label that follows critical favour.
TABLE 8: Genre by top half and bottom half of Max RS Rank

# Section 3: Regression analysis

Question: The purpose of this investigation is to explore the relationship between album characteristics and Max RS Rank. Regression analysis was used to predict the Max RS Rank (the dependent variable), where a lower number is a better rank, so a negative coefficient means a better rank.
Hypotheses with predicted signs (set before the regression; reference group: men and mixed acts in the other three genres):
1. It can thus be suggested that Wks on Billboard has a negative sign, because albums with long chart runs reach many listeners, which may sway critics.
2. Hence, it could conceivably be hypothesised that Age has a positive sign, because the lists favour rock-era albums by artists in their twenties.
3. The hypothesis that will be tested is that Woman (1 for a woman, 0 otherwise) has a positive sign, because women are 15% of albums.
4. This observation may support the hypothesis that Hip-Hop/Rap (1 or 0) has a negative sign, because the 2020 list gave rap more room and Table 7 shows its low average rank number.
5. It is possible, therefore, that New Wave/Indie Rock (1 or 0) has a positive sign, because Table 7 shows a high average rank number for this genre.

A limitation of this study is that I wrote hypotheses 4 and 5 after I saw Table 7.

## 3.1 Results

Multiple regression analysis revealed that the five variables explain 2.4% of the variation in Max RS Rank (adjusted 1.3%), with F = 2.09 and p = 0.066 and a standard error of the regression of 147.9 ranks (Table 9, n = 426). There is some evidence that Wks on Billboard may affect Max RS Rank (b = -0.178, t = -1.74, p = 0.082), where 100 more weeks go with a rank 17.8 places better. Another possible explanation for this is that a long chart run puts an album in front of more critics. Age made no significant difference to Max RS Rank (b = 0.887, p = 0.388, 95% CI -1.13 to 2.90). This study has been unable to demonstrate that being a woman changes Max RS Rank (b = 16.37, p = 0.423, 95% CI -23.78 to 56.52). On the question of Hip-Hop/Rap, this study found that b = -15.50 (p = 0.486), and the 95% interval (-59.20 to 28.20) contains zero. It is difficult to explain this result, but it might be related to the 2020 list giving rap more room, which is a conjecture. The most interesting finding was that New Wave/Indie Rock albums rank about 33 places worse than the reference genres, other things equal (b = 33.35, t = 1.93, p = 0.055). The results of this study show that all five signs match my predictions and no coefficient reaches 5%. In general terms, this means that a p-value does not measure the size or importance of an effect (Wasserstein and Lazar, 2016),⁶ and these coefficients are small on a 500-place scale. As an example, consider a man with a New Wave/Indie Rock album, 100 weeks on the chart and age 30, who has a predicted Max RS Rank of 217.76 - 0.178 × 100 + 0.887 × 30 + 33.35 = 259.9. In general, therefore, it seems that the model suits description of the data, with 97.6% of the variation unexplained. Further research should be undertaken to investigate the effect of Release Year, Peak Billboard Position, Member Count, and Debut and Album, which I did not select, and Release Year comes first because Section 4 gives a reason.

The correlation between Wks and Age and every other pair of predictors was tested using the correlation matrix, and the largest is -0.23, so collinearity is small. A comparison of the two results reveals that the residuals centre on zero (median -7.3) and look roughly symmetric, though their histogram is flat-topped (Figure 9a), and their spread is similar across low, middle and high predicted ranks (standard deviations 149.1, 143.4 and 149.2; Figure 9b). Lumley et al. (2002) further support the idea of regression staying valid in large samples without normal outcomes,⁷ so with 426 albums the p-values should be close to reliable. An additional uncontrolled factor is the possibility that albums by the same artist share traits, which would make the standard errors too small, and I cannot test this with these data.

Changes in training and test fit were compared using a 70/30 split (298 training and 128 test albums), which gives an out-of-sample R-squared of -4.3% (RMSE 144.1 against 141.1 for the training mean), so the model predicts worse than the average. The current study found that multiple imputation with 679 albums gives Wks b = -0.173 (p = 0.028) and New Wave/Indie Rock b = 38.3 (p = 0.0065),⁸ which assumes the data are missing at random. This inconsistency may be due to the 679 albums against 426, which narrows the standard errors.
TABLE 9: Regression of Max RS Rank on five predictors (n = 426, R-squared 2.4%). Rows: Intercept 217.76 (SE 33.25, t 6.55); Wks -0.178 (0.102, t -1.74, p 0.082)*; Age 0.887 (1.026, p 0.388); Woman 16.37 (20.43, p 0.423); Hip-Hop/Rap -15.50 (22.23, p 0.486); New Wave/Indie Rock 33.35 (17.31, t 1.93, p 0.055)*. Note: * p<0.1, ** p<0.05, *** p<0.01.
FIGURE 8: Regression coefficients with 95% CIs
FIGURE 9a: Histogram of regression residuals
FIGURE 9b: Residuals against predicted Max RS Rank

# Section 4: Conclusion

This study has shown that Wks on Billboard has a long right tail (median 44.5 weeks), the genres differ in size (Soul/Blues/Jazz holds 33.5% of albums) and women make up 15% of albums. The second major finding was that the mean Max RS Rank is 239.0 for men and 262.9 for women, and the intervals overlap. The research has also shown that Hip-Hop/Rap albums spend 28 more weeks on the chart than New Wave/Indie Rock albums on average (p = 0.076), a gap that falls to 11 weeks without two albums. One of the more significant findings to emerge from this study is that genre differs between the top and bottom half of the ranking (p = 0.033). The results of this investigation show that five variables explain 2.4% of the variation in Max RS Rank, and no coefficient reaches 5%. Taken together, these findings do not support strong recommendations to rely on any of these five variables, so a label should treat genre as a weak guide and look at an album's own history.

The generalisability of these results is subject to certain limitations. For instance, all albums are on Rolling Stone lists, so ranks run from 1 to 500 and the results cover ranked albums only. The scope of this study was limited in terms of the rank, because Max RS Rank takes the best of three lists built by different polls and Wks comes from a US chart that changed its counting in December 2014. One source of weakness in this study which could have affected the measurements of Wks was the counting change, since albums released in 2010 or later average 195 weeks on the chart, against 46 to 67 weeks for each earlier decade. We must wait for more precise data to see if this is true, because the data hold no direct test. The regression was limited by the loss of 38% of albums, and the imputed model changes the p-values, so conclusions are less reliable for albums with missing weeks. It was not possible to assess Release Year; therefore, it is unknown if Release Year and the three unused variables drive both rank and weeks. This suggests a weak link may exist between genre and rank, and the data are observational, so they show association and give no cause. With a small sample size, caution must be applied, as the findings might not be transferable to Hip-Hop/Rap and Other, which have only 61 and 58 albums.

# Section 5: Infographic

Question: The first question in this study sought to determine which genres Rolling Stone critics rank highest and whether those albums last longer on the Billboard 200.
INFOGRAPHIC TEXT:
The mean score for Hip-Hop/Rap was 214.8 (95% CI 177.7 to 251.9) and the mean score for New Wave/Indie Rock was 270.0 (95% CI 246.6 to 293.5). Comparing the two results, it can be seen that Hip-Hop/Rap albums average 85.6 weeks (95% CI 56.3 to 114.8) on the chart against 57.6 weeks (47.3 to 67.9). These results therefore need to be interpreted with caution.
(Graphs 1 to 3 as in the Excel file: average rank by genre, weeks by genre, rank by gender.)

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
