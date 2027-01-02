# Audit Report: The obesity epidemic and rising diabetes incidence in a low-income racially diverse southern US cohort.

- Work ID: `nutr-pmc5764338`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0190993`
- PMCID: `PMC5764338`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5764338` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5764338&retmode=xml` (SHA-256: `b7a3329754e203716a24de28fda88895bbb082d71fbfbad21650986e91a45609`)

The article reports a prospective cohort (Southern Community Cohort Study) of 24,000 black and 14,064 white adults without diabetes at entry, followed for a median of 4.5 years, with a second follow-up in a subset (12,834 black and 9,718 white participants as stated in the Results). The outcome is medication-treated incident diabetes. The paper prints six tables: demographics (Table 1), cumulative incidence by exposure (Tables 2 and 5), adjusted odds ratios from logistic regression (Tables 3 and 6), and model-projected 20-year percentages (Table 4). No supplementary files were found. The Methods state that persons reporting diabetes without medication were excluded from the primary analysis, and that persons with missing covariate data were excluded from the regression models. The source was read from the cached full-text JATS XML.

## Audited Claims & Verbatim Quotes

The audited claims are the sex-specific odds ratios in Tables 3 and 6, the sex-split cumulative incidence in Tables 2 and 5, and the overall percentages stated in the Results (2,671 (12%) of black participants, 797 (6%) of white participants, 11% and 5% at the second follow-up). Each sealed check quotes the printed table row and the Results sentence that gives the overall figure. One representative quote is the Table 3 row "Female vs male 0.74 (0.67–0.82) <0.0001 0.75 (0.62–0.90) 0.002 0.02", the Table 2 row "Male 7,891 11.6 4,927 5.7 Female 14,724 11.9 8,669 5.9", and the Results sentence "incident medication-treated diabetes was reported by 11% of blacks and 5% of whites". The methods quote used for the odds-ratio checks is "we employed logistic regression models to estimate ORs and 95% CIs for incident diabetes". The abstract figures for BMI 40 or more (11.9 (8.4–16.8) in whites and 4.0 (3.3–4.8) in blacks) were compared by hand with Table 3 and agree within rounding, but they are not bound to a sealed check.

## Deterministic Forensic Verification

Four odds-ratio rows were checked with the log-scale interval midpoint test, using the printed odds ratio, its 95% interval, and the printed p value where one is given. The recomputed two-sided p values from the printed intervals were: white female versus male, Table 3, p = 0.0025 (rounding range 0.0013 to 0.0044) against printed 0.002; white female versus male, Table 6, p = 0.0059 (0.0037 to 0.0089) against printed 0.007; black female versus male, Table 6, p = 0.099 (0.074 to 0.129) against printed 0.11; white hypertension, Table 3, z = 5.59 and p = 2.2 x 10^-8 against printed p below 0.0001. These four checks are sealed as REPRODUCED_CLEAN.

Four sex-split checks test whether the two sex-specific percentages, weighted by their printed denominators, reproduce the overall percentage printed in the text. For the first follow-up, black participants: 7,891 at 11.6% and 14,724 at 11.9% give a weighted mean of 11.80% (rounding range 11.75 to 11.85) against the printed 12%; the counts 2,671 of 22,615 give 11.81%. White participants: 4,927 at 5.7% and 8,669 at 5.9% give 5.83% (5.78 to 5.88) against printed 6%; 797 of 13,596 gives 5.86%. For the second follow-up, black participants: 3,795 at 10.1% and 7,799 at 11.4% give 10.97% (10.92 to 11.02) against printed 11%; white participants: 3,353 at 5.0% and 5,942 at 4.8% give 4.87% (4.82 to 4.92) against printed 5%. The overall denominators (22,615, 13,596, 11,594 and 9,295) are the sums of the printed sex rows. The Table 1 count check is consistent: 2,671 plus 19,944 equals 22,615, and the sex-split implied count of 2,667.5 (rounding range about 2,656 to 2,679) contains 2,671.

Sibling blocks were run with the same weighted-mean check: every block of Table 2 (eight blocks, for black and white participants) and of Table 5 (eight blocks, for both races), 32 block checks in total. Blocks with complete or nearly complete denominators reproduce the overall value within 0.03 percentage points or less: the sex blocks above (complete), and the hypertension block at first follow-up (black 22,607 of 22,615, 8 short; white 13,591 of 13,596, 5 short; deviations of -0.01 and -0.03). Blocks whose denominators fall short of the overall total are listed here and are not sealed. The shortfalls are black BMI 22,302 (313 short), smoking 22,435 (180), alcohol 22,255 (360), healthy eating index 21,089 (1,526), and total activity 22,030 (585); white BMI 13,452 (144), healthy eating index 13,122 (474), and total activity 13,167 (429). Second follow-up blocks also fall short (black healthy eating index 10,840 of 11,594; white alcohol 9,119 of 9,295). The Methods disclose missing covariate data and state that affected persons were excluded from the regression models, but they print no denominator for the Table 2 and Table 5 overall values, so these comparisons are inconclusive. The largest deviation of any block from its overall value is 0.09 percentage points (black BMI, second follow-up), and no block deviates by more than that.

Counts as run: odds-ratio rows, 94 rows run by script (Tables 3 and 6, both race columns); all 94 pass the log-midpoint kernel. One row misses a stricter test based on rounding alone (see open item 1 below). Sealed odds-ratio checks: 4 of the 94 rows. Conservation blocks run: 32 (Tables 2 and 5, each block for each race), 4 sealed (the sex blocks). Substantive sealed checks: 8, all REPRODUCED_CLEAN.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No finding is sealed, so no counterfactual summary is stated. Open item 1 below is the only one of the 94 rows whose odds ratio lies outside the rounding range of its interval midpoint; it passes the kernel. If its printed lower limit were 0.50 rather than 0.56, the interval would be symmetric on the log scale around 0.75 (the recomputed geometric midpoint would be 0.748). This is a possibility only. The paper does not print which value is correct, and the odds ratio could also be the value that is wrong. Interval rounding cannot explain the gap, because the recomputed midpoint of the printed interval is 0.79 with a rounding range of 0.787 to 0.797, while the printed odds ratio is 0.75 with a rounding range of 0.745 to 0.755.

The sensitivity analyses described in the Discussion (self-reported diabetes regardless of medication, and combined follow-ups) are stated to give similar results, but their tables are not printed ("data not shown"), so they cannot be tested.

## Falsification Checks & Alternative Explanations

Open item 1, white participants, alcohol consumption of 1 or more drinks per day, second follow-up (Table 6): the printed odds ratio is 0.75 with a 95% interval of 0.56 to 1.12. On a log scale a symmetric interval places the odds ratio at its geometric midpoint, which here is 0.79. The row was run through the kernel and passes: the odds ratio is 0.31 standard errors from the midpoint, and the kernel flags an interval only from 0.35. The paper names logistic regression in SAS 9.3 but not the interval method, and a profile-likelihood interval need not be symmetric. The row is therefore listed here and is not a finding. Its headline relevance is low: the Results describe second follow-up drinking associations as "generally similar", and the interval includes 1 in both races.

Open item 2, Results: "33% to 45% lower" diabetes risk with education beyond high school compared with less than high school. The printed odds ratios for high school or more versus less than high school are 0.67 (33% lower) in black participants and 0.57 (43% lower, rounding range 42.5 to 43.5%) in white participants. No printed value gives 45%. This is a derived percentage, and it is not sealed.

Open item 3, Results: "up to 40% increased diabetes risk" for current smoking. The printed odds ratios for current smoking are 1.21 in black participants and 1.46 (46% higher) in white participants. The phrase "up to" sets an upper bound that the white estimate exceeds. No single combined estimate is printed, so this comparison is not sealed.

Open item 4, Discussion: "about a 25% excess among current smokers". The printed odds ratios are 1.21 and 1.46; no combined estimate is printed. Not sealed.

Open item 5, Discussion: the majority of participants with BMI 30 or more are expected to have diabetes within two decades. Table 4 prints 32% (white women), 46% (black women), 37% (white men) and 51% (black men) at BMI 30. Table 4 values come from model projections whose inputs are not printed, so they cannot be recomputed. Not sealed.

Open item 6, Results: "over two-thirds (and three-fourths of men), regardless of race" at BMI 40. Table 4 prints 65% for white women, which is below two-thirds (66.7%); the other three values are 68%, 76% and 75%. The printed percentages carry no decimals, so the gap of 1.7 points is reported as printed.

Open item 7: the abstract describes the reference as "20-25 kg/m2" while Table 3 prints "< 25". The numbers match Table 3 by hand, but the reference category differs in wording.

Label note: the BMI row "35-35.9" in Tables 3 and 6 does not match the 35 to 39.9 category used in Table 2 and the Methods. This is a label issue and is not a numeric check.

Alternative explanations for the checks that pass: a sex split can reproduce an overall rate by coincidence when the printed precision is coarse, so each passing check reports its rounding range, and the range includes the printed overall value in every case. The 12% figure for black participants reproduces only with the 22,615 analysis denominator, not the 24,000 entry denominator (2,671 of 24,000 is 11.1%). This matches the Methods exclusion of persons with diabetes who did not take medication, so it is explained rather than a finding: 24,000 less the 1,385 who reported diabetes without medication (4,056 less 2,671) is 22,615.

## Limitations & Scope of Verdict

The verdict covers the eight sealed checks only. Table 1 prints percentages without cell counts, so its percentages cannot be recomputed, and its column totals were checked only as printed. The multi-level block p values in Tables 3 and 6 (education, income, insurance, smoking, alcohol, cholesterol, healthy eating, activity) and the interaction p values do not print the test statistic or its degrees of freedom, so they cannot be tested. The Table 4 projections depend on spline and projection estimates that are not printed. The abstract figures were compared by hand only. The overall percentages used in the sex-split checks are the printed rounded values (12, 6, 11 and 5 percent), so those checks test consistency at the printed precision and are weak tests of the exact overall rate. The derived overall rates (11.81% and 5.86% at first follow-up) are reported above for that reason. No supplement was examined. The cohort's own representativeness and the diagnosis method (self-reported diabetes with medication use) are stated limitations of the paper and are outside the deterministic checks.
