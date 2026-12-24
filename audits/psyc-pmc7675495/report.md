# Audit Report: Increased risk of COVID-19 infection and mortality in people with mental disorders: analysis from electronic health records in the United States.

- Work ID: `psyc-pmc7675495`
- Track: `psych-behavior`
- DOI: `10.1002/wps.20806`
- PMCID: `PMC7675495`
- Journal: World psychiatry : official journal of the World Psychiatric Association (WPA)

## Target Work & Canonical Source Anchors

The target is a 2021 World Psychiatry research report that uses a US electronic health record database (Explorys) to estimate how a recent mental-health diagnosis relates to COVID-19 infection, death and hospitalization. The population is 61,783,950 patients aged 18 and older. Of these, 11,240,580 had a lifetime mental-disorder diagnosis and 1,307,720 had a recent one. Among 15,110 patients with COVID-19, 5,450 had a lifetime diagnosis and 3,430 a recent one. The only source used is the PMC JATS full text; no registry record applies to this work. The precheck found one table, three figures, and no supplement files, and no retraction flag.

- `pmc_pmc7675495` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7675495&retmode=xml` (SHA-256: `0ed0b246e374381c4b1a6027dfbb46349bff53c0d1c8917c7215c5d869c12479`)

## Audited Claims & Verbatim Quotes

The paper's principal claim is that a recent mental-disorder diagnosis is associated with higher odds of COVID-19 infection after adjustment, with the abstract quoting "adjusted odds ratio, AOR=7.64, 95% CI: 7.45‐7.83" for depression. The Results text reports death and hospitalization rates for patients with COVID-19 and a recent diagnosis, including "Among the 3,430 adults with both COVID‐19 and a recent diagnosis of a mental disorder, 290 died (death rate of 8.5%)". Table 1 prints the population counts that define every denominator, including the gender block "Female 33,654,480 (54%)" and the ethnicity block "Unknown 7,959,570 (12%)". The Methods state that adjusted odds ratios were computed with the Cochran‐Mantel‐Haenszel method and that proportions were compared with two-sided tests with continuity correction. All quotations were copied from the output of `desk.py quote`.

## Deterministic Forensic Verification

Sixteen checks were sealed. Nine are FINDING checks and seven are REPRODUCED_CLEAN checks. The overall verdict is FINDING_CONFIRMED, so the two-check minimum for a clean verdict does not apply, but the seven clean checks are substantive: four proportions from the Results text, one population share from Table 1, and two adjusted odds ratios run through the log-scale midpoint test.

Sealed findings:

| Check id | Kernel verdict | Printed | Recomputed |
|---|---|---|---|
| chk-t1-gender-column-sums | CONTINGENCY_MARGIN_IMPOSSIBILITY | Gender rows against Total row | Study-population sum 61,784,480 (higher by 530); lifetime sum 11,240,660 (higher by 80) |
| chk-t1-age-column-sums | CONTINGENCY_MARGIN_IMPOSSIBILITY | Adult plus senior against Total row | Study-population sum 61,830,250 (higher by 46,300); lifetime sum 11,254,990 (higher by 14,410); recent sum 1,309,450 (higher by 1,730) |
| chk-t1-male-covid-lifetime-pct | CONTINGENCY_MARGIN_IMPOSSIBILITY | 1,710 (32%) of 5,450 | 31.38% |
| chk-t1-unknown-ethnicity-pct | CONTINGENCY_MARGIN_IMPOSSIBILITY | 7,959,570 (12%) of 61,783,950 | 12.88% |
| chk-s5-schizophrenia-lifetime-pct | CONTINGENCY_MARGIN_IMPOSSIBILITY | 275,950 (0.5%) of 61,783,950 | 0.4466%, which rounds to 0.4 |
| chk-text-covid-denominator-15120 | CLAIM_CONSISTENCY_MISMATCH | 15,120 COVID-19 patients (Results) | 15,110 (Table 1, same population); difference 10 |
| chk-text-death-rate-by-sex | RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY | Death rate 5.7% overall, 6.6% men, 3.4% women | Men and women combine to 4.69% |
| chk-text-hosp-rate-by-sex | RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY | Hospitalization rate 20.8% overall, 21.6% men, 16.5% women | Men and women combine to 18.56% |
| chk-text-death-rate-by-diagnosis | RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY | Death rate 5.7% overall, 8.5% with and 4.7% without a recent disorder | The two groups combine to 5.56% |

Sealed clean checks: 290 of 3,430 gives 8.45%, reproducing 8.5%; 940 of 3,430 gives 27.41%, reproducing 27.4%; 120 of 1,460 gives 8.22%, reproducing 8.2%; 380 of 1,460 gives 26.03%, reproducing 26.0%; 11,240,580 of 61,783,950 gives 18.19%, reproducing 18.2%; the AOR interval for depression (7.64, 7.45 to 7.83) has a geometric midpoint of 7.6376, which rounds to the printed 7.64, and the interval for African American versus Caucasian patients with depression (3.78, 3.58 to 3.98) has a midpoint of 3.7747, within the verifier's half-unit rounding tolerance of the printed 3.78.

Other checks were run without sealing. The ethnicity block sums to 51,313,780, which is 10,470,170 short of the study-population total. Because the block states no exhaustiveness rule and has no other or multiracial category, no conservation check was sealed. All other printed percentages in the gender, age and ethnicity blocks reproduce at their printed rounding, except the cells sealed above and one cell that rounding of the counts can explain: 2,380 (70%) of 3,430 is 69.39%, but every printed count is a multiple of ten, and counts rounded to ten allow a share up to 2,385/3,425 = 69.64%, which rounds to 70. For the same reason, gender-row differences of 10 in the recent, COVID-19 and recent COVID-19 columns are not separate findings. The log-scale midpoint function returned no anomaly for any of the 18 printed odds ratios with intervals. The sum comparisons rest on treating the two-category age block and the three-category gender block as partitions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the Table 1 findings is that the printed subgroup rows do not sum to the printed Total row in two columns. Gender rows exceed the study-population total by 530 and the lifetime total by 80. Age rows exceed the study-population total by 46,300, the lifetime column by 14,410 and the recent column by 1,730, while the COVID-19 age sums match exactly. If counts were rounded to ten, a three-row sum could differ from its total by at most 20 and a two-row sum by at most 15, so rounding does not account for these gaps.

The rate findings rest on one identity: an overall rate equals the size-weighted average of the rates in its parts. With 6,090 men and 8,980 women, death rates of 6.6% and 3.4% give 4.69%, and hospitalization rates of 21.6% and 16.5% give 18.56%. Rounding every rate up and counting all 40 patients outside those two rows as events raises these only to 5.00% and 18.83%, still below 5.7% and 20.8%. The same identity reproduces the rates for patients with a recent mental disorder: 8.44% against the printed 8.5%, and 27.45% against 27.4%. The combined figures of 4.69% and 18.56% are close to the 4.7% and 18.6% printed for COVID-19 patients with no mental disorder. The paper does not say whether the sex-specific rates describe that smaller group.

For the percentage findings, the printed value is compared with the count over the printed denominator. The printed 32% for the male COVID-19 and lifetime cell is 31.38% at 5,450, and at most 31.497% if both counts were rounded to ten. Rounding to 12% requires a value below 12.5%, whereas the exact value for the unknown ethnicity cell is 12.88%.

For the text denominator, a 10-patient difference is small. The result depends on which count applies to the death and hospitalization rates. If the Table 1 count of 15,110 applies, the comparator denominator for patients without a mental disorder is 11,680; if 15,120 applies, it is 11,690. The printed outcome counts for that comparator are not given, so its rates cannot be recomputed directly. The death rate can still be tested by weighting: 8.5% of 3,430 and 4.7% of 11,680 give 5.56% overall, and 5.61% at the top of the rounding ranges, under either denominator. A printed 5.7% needs at least 5.65%.

Rounding bounds. The printed 0.5% for schizophrenia allows a value in [0.45, 0.55). The exact value 0.4466 lies below the lower bound by about 0.003 percentage points, a small departure at the scale of the printed precision. The verifier flagged it under its half-unit tolerance, so it is recorded as a minor rounding-scale mismatch.

## Falsification Checks & Alternative Explanations

Gender and age sums. The benign alternative is that the subgroup rows are not exhaustive, so their sums need not equal the Total. The gender block contains an explicit Unknown row, and the age block lists the two age categories that partition adults, so the rows are treated as exhaustive. Under that reading the sums should equal the totals, and they do not.

Percentage checks. For each percentage, the alternative tested was a different denominator. The only denominator printed for these columns is the Total row value, and rounding the counts to ten does not reach the printed value for any sealed cell.

Rates by sex and by diagnosis. The alternatives tested were rounding of every rate, the 40 patients outside the male and female rows, and the 15,120 denominator. None closes the gaps. For the diagnosis split, the Results call the comparison group patients with no mental disorder, which could mean no lifetime diagnosis. The Discussion settles this for the death rate by calling the same 4.7% group "COVID‐19 patients without a recent mental disorder", so the two groups make up the whole. The matching hospitalization split (27.4% and 18.6%, combining to 20.60% against 20.8%) has no such definition in the text and is recorded as inconclusive.

Text denominator. The alternative is that the death and hospitalization rates use a different denominator, for example patients with a recorded outcome. The paper does not state such a denominator, so this reading is recorded but not supported by the text. The check stays sealed because the same population is described with two different counts.

Schizophrenia lifetime percentage. The alternative is that the text uses a different base, such as patients with any recorded diagnosis. The sentence states its denominator as the study population, so no other base is stated. The recent figure for schizophrenia, 0.04%, reproduces from the same total, which is consistent with a shared denominator.

Clean checks. Each clean check was tested against the same rounding rules used for the findings. The four text proportions reproduce from the printed counts and denominators, and the two odds-ratio intervals reproduce at their printed precision.

## Limitations & Scope of Verdict

This verdict covers the single Table 1 and the Results and Abstract sentences that quote table values or odds ratios. It does not cover the figures (Figures 1 to 3), which were not read as images, and no supplement was listed by the precheck. The 4.7%, 18.6%, 5.7% and 20.8% rates cannot be recomputed directly because the outcome counts are not printed; the sealed checks show only that they do not fit together, not which one is off. The ADHD lifetime figure (2.7% from N = 400) computes to 2.65% from the printed count, and the text counts appear rounded, so it is recorded as inconclusive rather than sealed. The overall verdict is FINDING_CONFIRMED, the severity tier is table arithmetic, and the headline impact is recorded as unclear because the abstract's 4.7% comparator death rate is part of a mismatch whose source cannot be identified. The odds ratios for infection do not use these figures.
