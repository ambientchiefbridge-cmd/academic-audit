# Audit Report: Perceived performance anxiety in advanced musicians specializing in different musical genres

- Work ID: `huma-papageorgi-2011-55e02d`
- Track: `humanities`
- DOI: `10.1177/0305735611408995`
- PMCID: none (open-access PDF source only)
- Journal: Psychology of Music, 41(1), 18-41 (Papageorgi, Creech and Welch, 2011/2013 issue)

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF cached as `pdf_huma-papageorgi-2011-55e02d` (`oa_pdf`), retrieved from `https://discovery.ucl.ac.uk/id/eprint/1494969/1/Psychology_of_Music_2013_Papageorgi_18_41.pdf` with SHA-256 `5293b4242926d91bf7e413f604cc3b09a525bbd4c8b7df62bd3dd9baacc08cad`. The PDF runs 25 pages and contains roughly 12,100 words. The study is a cross-sectional questionnaire survey of 244 musicians (70 percent undergraduates in UK higher education, 30 percent portfolio career musicians). Respondents were classified into four genre groups (classical 48 percent, popular 27 percent, jazz 18.4 percent, Scottish traditional 6.6 percent). Analyses are paired t-tests, mixed-model ANOVAs, a multivariate ANOVA, and two hierarchical multiple regressions. The sample size stated in the Methods is the anchor for the GRIM check below.

## Audited Claims & Verbatim Quotes

The audited claims are the printed test statistics that can be recomputed from their stated degrees of freedom, plus one single-item mean that is tested for arithmetic feasibility at the stated sample size. The sample size quote is taken from the Methods section.

The sample-size anchor reads: "Respondents to the survey were 244 musicians." The paired-samples test is described as "A paired-samples t-test on the composite performance anxiety score for each type of performance," and the reported result is "[t(233) = 14.18, p < .0001]." The gender main effects are reported as "[F(1, 217) = 16.82, p < .0001, partial eta2 = .072]" for group performance anxiety and "[F(1, 217) = 8.36, p = .004, partial eta2 = .037]" for solo performance anxiety. The single-item mean checked by GRIM is "M = 4.61, SD = 1.55," the immediately-before-solo-performance value. Each quote was extracted with the verified locator tool and is stored in `proof.json`.

## Deterministic Forensic Verification

Four checks were run and all four reproduce. Each recomputed p-value is my own computation from the stated statistic and degrees of freedom, using two-sided tails. The t test gave p of about 2.5 x 10^-33, consistent with the printed p < .0001. The F(1, 217) = 16.82 test gave p of about 5.8 x 10^-5, consistent with the printed p < .0001. The F(1, 217) = 8.36 test gave p of about 0.0042, which rounds to the printed .004. The GRIM check treats the 7-point single-item response as integer-valued. At n = 244, the mean 4.61 corresponds to 1125 / 244 = 4.6107, which rounds to 4.61, so the printed value is attainable.

Several other printed values did not reconcile exactly. These were not counted as findings. The F(2, 466) = 4.16 test prints p < .0001, but I recompute p of about 0.0162 from the same statistic and degrees of freedom; the decision (significant at .05) is unchanged. The printed partial eta-squared of .05 is about 0.0175 when computed from F and df. The F(3, 217) = 2.72 test prints p = .04, and the recomputed value is about 0.0454; the F(3, 217) = 2.88 test prints p = .03 against a recomputed 0.0369. The F(3, 232) = 2.52 test prints p = .05 against a recomputed 0.0587, and the text calls it borderline. I am unsure how that last one should be classified because it sits on the decision boundary.

The regression statistics are internally inconsistent in ways I could not attribute to a single cell. For the solo model, F(12, 100) = 7.94 does not fit R-squared = .51 at 12 numerator degrees of freedom, where the value would be about 8.67. It does fit R-squared near .508 at 13 numerator degrees of freedom, matching the 13 predictors listed in Table 4, and the printed adjusted R-squared of .44 also fits n = 114 for R-squared near .505 to .508. The solo block increments (.003, .438, .04) sum to .481, short of the printed final R-squared of .51. For the group model, F(10, 101) = 6.80 does not fit the printed R-squared of .43 (computed range 7.47 to 7.78 across R-squared rounding). The same F, R-squared and adjusted R-squared of .37 all fit a denominator df of 90 (n = 101), so the printed df of 101 is the cell that disagrees. The block increments (.07 plus .331 equals .401) still do not reconcile with the printed R-squared of .43. Table 4 and Table 5 text is garbled in the extracted PDF, so I could not confirm which cell carries the error.

The Methods report a genre-level mean age structure. The genre means (29.1, 21.2, 23.8, 26.8) weighted by the printed genre shares give about 25.84, against the printed overall mean of 25.75. The status-level split (21.5 and 35.9, weighted 70 and 30 percent) reproduces 25.75 within rounding. The denominator for the genre means is not disclosed, so I did not count this. Smaller text-versus-table differences were also noted: the group mean of 8.63 in the text against 8.61 in Table 2, and the solo one-hour SD of 1.61 against 1.61 with mean 3.94 versus 3.93 in the ANOVA paragraph. None of these changes a conclusion.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path: printed statistic and degrees of freedom, then the recomputed p-value, then the comparison with the printed p. For the GRIM check, the path runs from the sample size of 244 to the nearest attainable mean.

The checked values are printed in the paper. The recomputed p-values, partial eta-squared values, and GRIM attainability are derived from those printed values. No values were read off a figure image. Figures 1 through 3 were not used. Rounding sensitivity was bounded for the regression statistics only. For the solo F statistic, R-squared between .505 and .515 yields F(13, 100) between 7.85 and 8.17. For the group F statistic, R-squared between .425 and .435 yields F(10, 101) between 7.47 and 7.78. Neither range reaches the printed 6.80. At R-squared .43 and df 10 and 90, F is about 6.79, and the adjusted R-squared is about .37 at n = 101, so the group F and adjusted R-squared agree with one another under a single alternative denominator. The block increments do not follow from that reading, so the regression section is not fully reconciled.

For the GRIM check, a counterfactual value that would not reproduce is any mean whose nearest attainable value at n = 244 differs from the printed value. None of the single-item means tested at n = 244 (4.61, 3.46, 3.30, 2.62, 3.93, 3.94, 2.69, 3.23) produced such a difference, so the sensitivity result is that the GRIM check is not sensitive at this sample size for two-decimal means.

## Falsification Checks & Alternative Explanations

The methods quote for each check was taken from the paper: the paired-samples t-test description, the multivariate ANOVA description, and the Methods statement of 244 respondents. The most plausible alternative explanation for the uncounted F-test p-value differences is that the authors used a different sample for the time-by-genre analyses, or applied a correction that the text does not describe. The regression discrepancies could arise from missing data in the regression sample (the implied n of about 112 to 114 is far below 244) or from a typesetting error during extraction. Neither explanation is confirmed by the text. Because the verdict rests only on the four checks that reproduce, the uncounted items do not change it.

## Limitations & Scope of Verdict

This audit covers the statistics printed in the open-access PDF text. The text layer was extracted with pdftotext. Table 3, Table 4 and Table 5 are garbled in that extraction, and no page image renderer was available, so table cells were read only where the text layer was legible. The regression findings therefore rest on in-text values and could not be verified against table cells. Methods details, such as the exact handling of missing data and the outcome of the multivariate model, are not fully stated, so the recomputations assume the printed degrees of freedom. The verdict REPRODUCED_CLEAN applies only to the four listed checks. It does not assert that the uncounted discrepancies are errors, and it does not evaluate the study's conclusions about performance anxiety.
