# Audit Report: Patterns and clinical consequences of discontinuing HIV preexposure prophylaxis during primary care.

- Work ID: `nutr-pmc6376610`
- Track: `nutrition-epi`
- DOI: `10.1002/jia2.25250`
- PMCID: `PMC6376610`
- Journal: Journal of the International AIDS Society (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6376610` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6376610&retmode=xml` (SHA-256: `4edb74712d81d6fad233c6eccfcba30294ac1181d4c7edb54590edc8bb17213b`)

The target work is a retrospective chart review of 663 patients prescribed HIV preexposure prophylaxis (PrEP) at a Boston community health centre between 2011 and 2014, followed through 2015. The text states that 302 discontinuation events occurred and that 602 patients entered the Cox proportional hazards models after 61 were excluded. The printed tables used in this audit are Table 1 (baseline characteristics, N = 663), Table 2 (reasons for discontinuation, 302 events), Table 3 (seroconversions) and Table 4 (factors associated with time to discontinuation, n = 602). Only the JATS full text was cached and analysed.

## Audited Claims & Verbatim Quotes

The Results state the event total: "In total, there were 302 PrEP discontinuation events (Table 2 )."

The Cox sample is described as: "There were 602 patients included in the Cox proportional hazards models after excluding 61 patients for the following reasons".

The Results also give the distribution of discontinuation counts: "with 28% having one discontinuation, 6% having two discontinuations, 1% having three discontinuations, and <1% having four discontinuations."

Table 2 prints the first-discontinuation reason row as "Decrease in HIV risk perception 84 (35.2) 13 (25.5) 1 (10.0) 1 (50.0) 99 (32.8)". Table 4 prints the age block header "Age (n, %) 18 to 24 37 (9.8) 28 (15.7) 10 (25.0) 2 (33.3)" and the race block row "Hispanic or Latinx 22 (5.9) 12 (6.7) 5 (12.5)".

## Deterministic Forensic Verification

Three contingency margin checks were run, and all three return REPRODUCED_CLEAN.

1. Table 2 (contingency, 12 reasons by four discontinuation numbers). The row sums of the four printed columns equal the printed Total column in all 12 rows, and the column sums equal the printed N values 239, 51, 10 and 2. The total is 302, matching the text.
2. Table 4, age block (contingency, four age groups by five discontinuation groups). The column sums equal the printed headers 376, 178, 40, 6 and 2, which total 602.
3. Table 4, race and ethnicity block (contingency, five rows by five columns). The column sums equal the same headers.

Printed values are the counts, column headers, row totals and percentages above. Derived values are the column and row sums, the patient counts with exactly one to four discontinuations (188, 41, 8 and 2), their percentages of 663, and the crude proportion ratio of 1.68 for ages 18 to 24 against ages 30 to 39. No values were read from a figure image. The Kaplan-Meier figure was not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the event counts in Table 2 and the group sizes in Table 4 feed the three margin checks.

The margin checks depend only on printed counts, so no rounding bounds change the outcome. The largest sensitivity concerns the percentages. Two printed percentages differ from their exact values by less than one percentage point. The first-discontinuation percentage for decreased HIV risk perception is printed as 35.2, while 84 of 239 is 35.146% (derived), a difference of 0.054 percentage points. The non-Hispanic White share in Table 1 is printed as 72.6, while 481 of 663 is 72.550% (derived), a difference of 0.05 percentage points. Under the rule used here, a printed percentage is counted as a defect only when it differs from the exact value by more than one percentage point, because differences at the last printed digit can come from rounding conventions. Neither difference was counted. Without that tolerance, the contingency percentage test would flag both values, so the tolerance choice bears on the verdict and is disclosed here.

The hazard ratios in Table 4 cannot be recomputed from the printed counts, because the Cox models use person-time and robust variance estimators that are not printed. A containment test was run on the log scale for ten printed hazard ratios and their 95% intervals, and each point estimate lay inside its interval. That test is not counted as a verdict check because it does not test the estimate itself.

## Falsification Checks & Alternative Explanations

Each check cites a sentence from the Results (the `methods_quote` field in proof.json), which states the total of 302 events or the 602 patients in the Cox models. The margin checks would fail if the printed totals were inconsistent with the printed cells, and they did not.

Alternative explanations for the two percentage differences include rounding conventions, a denominator that differs slightly from the printed N, or a typographical error in one cell. The printed data cannot distinguish these.

A reconciliation with the text also holds. The seven seroconversions in Table 3 (one at baseline or before initiation, two while using PrEP, four after discontinuation) match the text. Footnote c of Table 2 states that four seroconversions were attributed to other causes and one was excluded, leaving two events in the seroconversion row, which matches the printed count of 2.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three contingency margin checks. It does not cover the hazard ratios, the Kaplan-Meier estimates, the median times, or any person-time figure, because these cannot be recomputed from the printed numbers. It does not cover the Table 4 covariate blocks for gender, relationship status and insurance, which were reconciled by hand but not submitted as kernel checks. The discontinuation-date estimation rule in the Methods was not tested. The cached text is the JATS full text only, and the figure and supplementary materials were not examined. Two printed percentages were recorded and not counted, as described above.
