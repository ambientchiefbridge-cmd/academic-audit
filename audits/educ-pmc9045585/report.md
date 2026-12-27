# Audit Report: Effects of Helicopter Parenting on Tutoring Engagement and Continued Attendance at Cram Schools

- Work ID: `educ-pmc9045585`
- Track: `educational-psychology`
- Journal: Frontiers in Psychology (2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc9045585` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9045585&retmode=xml` (SHA-256: `75c2bf9e4c27a97984b64d88009b4a41080a7a0847fc23bde1b641ecb6d01205`)

The study surveyed 293 valid respondents, junior high students who attend English cram schools in northern Taiwan, using a purposive sample from eight schools (January to February 2019). It measures perceived life and coursework hovering by parents, three dimensions of tutoring engagement (behavioral, emotional and cognitive), and intention to continue attending. Analysis uses confirmatory factor analysis for item screening and a structural equation model for the hypotheses. The source is the PMC JATS XML. Table A1, which gives the item wording, means and SDs for each scale, is in the cached text.

## Audited Claims & Verbatim Quotes

Three claims were sealed as checks that reproduce.

1. Model fit: the article prints "χ2 = 923.92, df = 455" and an RMSEA of 0.060 for 293 respondents (chk-1).
2. Response rate: "300 were returned, giving an overall response rate of 93.75%", from 320 questionnaires (chk-2).
3. Table 3, the correlations among life hovering, coursework hovering, three engagement dimensions and continued attendance (chk-3).

## Deterministic Forensic Verification

Sealed:

- chk-1: the RMSEA recomputed from chi-square 923.92, 455 degrees of freedom and n = 293 is 0.059, which agrees with the printed 0.060 within the kernel's tolerance.
- chk-2: 300 of 320 is 93.75%.
- chk-3: the 6 by 6 matrix is positive semi-definite, with a smallest eigenvalue of 0.28.

Recomputed by hand and in agreement:

- 300 returned less 7 excluded gives 293. The sex shares (146 and 147) and the six weekly attendance shares (10, 30, 56, 77, 53 and 67) fit whole numbers out of 293.
- Table 3 diagonal entries equal the square roots of the Table 2 AVE values.
- The averages of the Table A1 item means are 2.30, 2.07, 3.75, 3.44, 3.52 and 3.64. Table 2 prints 2.30, 2.07, 3.75, 3.44, 3.52 and 3.63, all within rounding.
- Explained variance. The printed paths reproduce every printed R-squared value when the two hovering factors, and the disturbances of the engagement factors, are uncorrelated in the model. Behavioral engagement: 0.25 squared plus 0.25 squared is 0.125 (printed 12%). Emotional: 0.115 (printed 12%). Cognitive: 0.132 (printed 13%). Continued attendance: 0.367 (printed 37%), which gives an f2 of 0.58, as printed.

Not sealed, with reasons:

- Grade shares. "37.9% were seventh graders, 36.7% were eighth graders, and 25.4% were ninth graders." With 293 students, 111 gives 37.9%, but no whole number gives 36.7% or 25.4%. Two of the three shares therefore fail on 293, while all three fit one smaller group: 100, 97 and 67 of 264 is one solution, and 240, 248 and 256 also work. A smaller unstated denominator, such as missing grade data, explains the whole block.
- Two-star mark for life hovering to cognitive engagement (t = -2.56). A two-sided P is at least 0.0103 at any degrees of freedom, which does not reach the 0.01 level. A one-sided P is about 0.005, which does. The hypotheses are directional and the article does not state which form it used.
- Measurement section reliabilities (for example alpha 0.80 for helicopter parenting) differ from Table 2 (0.94). They may describe the scales before items were removed, or the source scales. The article does not say.
- The text prints "FL = 0.70∼78" and says RMSEA "should be less than 1" where 0.10 appears elsewhere. No kernel check applies to these wording errors.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The explained-variance figures depend on how the hovering factors are related in the model. If a correlation of 0.53 between them (the Table 3 value) were included, the same paths would give 0.19, 0.18 and 0.19 for the engagement dimensions. If it is left out, they give 0.125, 0.115 and 0.132, which match the printed 12%, 12% and 13%. The printed figures therefore point to a model without that link. Such a model is a choice about specification. The article does not describe the choice, and a model with the link would report different paths and a different explained variance.

For the RMSEA, the printed chi-square would have to change by more than 100 to move the value from 0.060 to 0.070. For the response rate, 299 or 301 returned questionnaires would give 93.44% or 94.06%.

## Falsification Checks & Alternative Explanations

An ordinary regression check was also run on the Table 3 correlations. It gives an explained variance of 0.437 to 0.457 for continued attendance, against the printed 37%, and it misses the three engagement figures as well. This is not a finding. The article used a structural equation model in AMOS, with latent factors and its own set of links, so an ordinary regression on construct correlations is a different estimator. The printed paths and explained variances agree with each other under the model described above.

For the grade shares, rounding was tested first: 107 and 108 of 293 give 36.5% and 36.9%, and 74 and 75 give 25.3% and 25.6%. Rounding does not close the gap on 293. A smaller denominator does, for all three shares at once.

## Limitations & Scope of Verdict

The verdict covers the text and tables of the PMC JATS XML. The structural model was not refitted, because neither the raw data nor the model syntax is available. Figure 2 was not read from the image. The match between paths and explained variance shows that the printed numbers agree with each other. It does not show that leaving out the link between the two hovering factors was the right choice, and Table 3 prints a correlation of 0.53 between them. The audit does not test the sampling method, the validity of the scales or the study's theory. The survey was cross-sectional, so the direction of the links cannot be checked from these data.
