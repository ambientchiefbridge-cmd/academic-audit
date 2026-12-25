# Audit Report: Clinical correlation of influenza and respiratory syncytial virus load measured by digital PCR

- Work ID: `nutr-pmc6720028`
- Track: `nutrition-epi`
- Journal: PLoS One (2019)
- PMCID: `PMC6720028`

## Target Work & Canonical Source Anchors

The paper measures influenza A, influenza B and respiratory syncytial virus (RSV) loads in nasopharyngeal washes from pediatric patients with hematologic malignancies, solid tumours or sickle cell disease, using digital PCR. It reports 137 samples from 42 patients (64 influenza samples from 23 patients and 73 RSV samples from 19 patients) collected from 2014 to 2017, and compares viral loads by symptoms, lower respiratory tract infection (LRTI), oxygen use, ICU admission, coinfection and antiviral treatment.

The canonical source is the PMC JATS XML for PMC6720028, retrieved from NCBI E-utilities (`pmc_pmc6720028`, `jats_xml`, SHA-256 `1066b673a226acc551c3d2b393c40588f9bc6dce516412e48f7145c372c13a2e`). Each quoted passage was matched against that cached XML. The three tables are printed in the cached XML as cell text, so table cells were checked as printed. The supplementary material was not retrieved, and the figures were not read.

## Audited Claims & Verbatim Quotes

The demographic paragraph of the Results states: "The analysis included 137 samples from 42 patients (64 samples from 23 patients with influenza virus infection and 73 samples from 19 patients with RSV infection)." It also gives the diagnosis counts: "By diagnosis, 25 (59.52%) patients had leukemia, 10 (23.80%) had solid tumors, 6 (14.28%) had SCD, and 1 (2.38%) had hemophagocytic lymphohistiocytosis."

The sample-flow sentence states: "Of 137 samples initially positive in BioFire FilmArray analysis, 19 (13.86%) were below the established limit of quantification by dPCR and were considered negative: 2 (8.0%) for influenza A, 7 (17.95%) for influenza B, and 10 (13.69%) for RSV."

The LRTI paragraph states: "Lower respiratory tract infection (LRTI) developed in 13 (30.95%) patients: 7 (53.85%) had influenza B and 6 (46.16%) had RSV infections. Only 11 (26.9%) patients required oxygen during admission."

The statistical methods state: "Statistical analysis was performed using the chi-squared test or Fisher's exact test, as appropriate, for categorical data."

## Deterministic Forensic Verification

Eleven checks were sealed. Six are text percentages checked against their printed counts and denominators. Two are printed p-values in Table 1 checked against the printed group counts. Three are Table 1 blocks whose row percentages reproduce.

Discrepancies sealed as findings:

- `chk-1`: 10 of 42 is 23.8095%, which rounds to 23.81; the text prints 23.80.
- `chk-2`: 6 of 42 is 14.2857%, which rounds to 14.29; the text prints 14.28.
- `chk-3`: 6 of 13 is 46.1538%, which rounds to 46.15; the text prints 46.16. The Table 1 cell prints 46.15.
- `chk-4`: 19 of 137 is 13.8686%, which rounds to 13.87; the text prints 13.86.
- `chk-5`: 10 of 73 is 13.6986%, which rounds to 13.70; the text prints 13.69.
- `chk-6`: 11 of 42 is 26.19%, which rounds to 26.2; the text prints 26.9. No integer denominator reproduces 26.9% from 11 counts.
- `chk-10`: Table 1 leukemia row, printed p 0.02. The chi-squared test on the printed counts gives 0.0126, and the exact test gives 0.0148. Both round to 0.01. Read as a p-value for the whole diagnosis block, the values are 0.0535 and 0.0346, or 0.027 and 0.026 without the single HLH patient.
- `chk-12`: Table 1 coinfection row, printed p 0.84. The chi-squared test gives 0.8634 and the exact test gives 0.9230.

Passing checks sealed as REPRODUCED_CLEAN:

- `chk-7`: Table 1 race block, seven printed percentage cells against row totals 20, 19 and 3.
- `chk-8`: Table 1 diagnosis block, ten printed percentage cells against row totals 25, 10, 6 and 1.
- `chk-9`: Table 1 initial-symptom rows (LRTI, oxygen, ICU), six printed percentage cells against row totals 13, 11 and 5.

Rows run: 6 text percentages, 7 Table 1 percentage cells in the race block, 10 in the diagnosis block, 6 in the symptom rows, and 9 printed p-values in Table 1. Rows sealed: all 6 text percentages, 3 blocks, and 2 of the 9 p-values. The remaining p-values were not sealed for the reasons given below.

The Table 1 p-values for gender (printed 1), death (printed 0.49), LRTI (printed 0.02) and antiviral therapy (printed below 0.001) were recomputed with both stated tests. For LRTI and antiviral therapy both tests reproduce the printed value. For gender and death one test reproduces it and the other does not: gender gives chi-squared 0.94 and exact 1.00, and death gives chi-squared 0.28 and exact 0.4925. Because the paper does not say which test was used for which row, these two were not sealed as findings.

The oxygen row, printed p 0.03, gives 0.0473 (chi-squared) and 0.0466 (exact) across the three virus groups. Influenza A and B combined against RSV gives 0.033 by chi-squared, which rounds to the printed value. The table does not state which comparison was made, so this row is not sealed.

The race block, printed p 0.27, gives 0.2336 (chi-squared) and 0.3301 (exact) on the 3 x 3 counts. Fisher's exact test on White and African American patients in the influenza B and RSV groups gives 0.27. The rows and groups compared are not stated, so this row is not sealed.

The ICU row, printed p 0.49, was recomputed as 0.41 (chi-squared) and 0.58 (exact). It was not sealed because the not-listed count 16 (19 minus 3) has no printed token in the cached source, so the kernel cannot bind it.

Near-threshold rows: `chk-10` (the chi-squared value 0.0126 sits 0.0024 below the 0.015 edge at which 0.02 would be printed), and `chk-1` through `chk-5` (each printed value differs from the exact value by 0.0057 to 0.0095 points, against a half-unit of 0.005). `chk-6` is far from threshold.

Not sealed, with reasons:

- Coinfection count in the text: "Twenty-two patients had coinfection" against the Table 1 coinfection row, which sums to 24 across the three groups. A patient counted in two groups would explain the difference, but the paper does not state the counting unit.
- Overlap of groups: the text states five influenza and RSV coinfections, while 23 influenza and 19 RSV patients sum to the 42 analysed. Under the stated counts, the union is 23 + 19 - 5 = 37, not 42. No kernel mode tests overlap.
- Denominators 25 and 39 for the influenza A and B percentages (8.0% and 17.95%) are derived from the printed 64 influenza samples, not printed, so these percentages were checked by hand only.
- RSV specificity 86.66%: no counts are printed, so the value cannot be bound.
- Table 2 odds ratios: each lies within the rounding bounds of the geometric midpoint of its printed CI, checked by hand. No kernel mode was run on them.
- Table 2 viral-load means for influenza B: the oxygen row prints 5.72 with a CI of 1.14 to 12.59, and the ICU row prints 7.18 with a CI of 7.13 to 21.49. Neither mean is at the centre of its interval. With a negative lower limit both would be (5.725 and 7.18), which suggests that minus signs are missing. Without standard errors no kernel mode tests the symmetry of a mean CI.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed percentage, the exact value was computed from the printed count and denominator, and rounded to the printed number of decimals using half-up rounding. Each mismatch is larger than the half-unit of the printed decimals. The kernel also checked whether any integer denominator reproduces the printed value. For `chk-1` through `chk-5` none does, so the printed values are not a different base. For `chk-6` none does either, which points to a typing error rather than a denominator choice.

For each of the two sealed p-values, the chi-squared statistic on the printed 2 x 3 counts was computed by the kernel, and an exact Freeman-Halton test was enumerated separately. Comparisons of influenza A and B combined against RSV were also run. The printed value differs from every recomputed value at two decimals, so the mismatch does not depend on which stated test or grouping was used. For the row comparisons the significance decision at alpha 0.05 is unchanged.

The headline impact is recorded as not affecting the headline. The sealed discrepancies sit in descriptive percentages and in baseline comparisons of patient characteristics across virus groups. The viral-load comparisons that carry the paper's main claims are reported with means and CIs that cannot be recomputed from the printed values, so they were not tested.

## Falsification Checks & Alternative Explanations

For each sealed percentage, the alternatives considered were: a different denominator (checked by scanning all integer denominators, and none reproduces the printed value), a missing-data exclusion (no missing-data footnote is printed for Table 1, and footnotes a and b define LRTI and antiviral therapy), and a different rounding convention (half-even gives the same result at these values). None of these clears a finding.

For each sealed p-value, the alternatives considered were: the chi-squared test and the exact Freeman-Halton test, each stated in the Methods as an option; a continuity correction, which does not apply to a 2 x 3 table; and a covariate-adjusted model, which the Methods do not describe. None of these reproduces the printed value at the printed precision, so none clears a finding.

The passing blocks (`chk-7` to `chk-9`) were tested against the same alternatives, and they reproduce on the printed row totals. Their denominators are the row totals, not the group sizes. For the race and diagnosis blocks, the column sums reproduce the group sizes of 10, 13 and 19.

Two text statements were not tested as findings because they depend on information the paper does not state. The first is the coinfection count, which depends on how coinfected patients are counted across virus groups. The second is the overlap of influenza and RSV patients, which depends on whether the 23 and 19 patient counts include the five coinfected patients. Neither can be decided from the printed text.

## Limitations & Scope of Verdict

The verdict covers only printed numbers in the cached main text and the three tables as printed in the cached XML. The supplementary material, the figures and the raw dPCR data were not retrieved or read. Every table p-value that depends on the choice of test or comparison is reported rather than sealed.

The kernel computes the chi-squared test for a 2 x 3 table but not the exact test, so the exact values in the counterfactual summaries were computed separately. That computation uses the exact hypergeometric probabilities for all tables with the printed margins. Those values are reported as derived and are not part of the sealed kernel result.

The sealed findings are arithmetic and rounding discrepancies in printed text and in printed p-values. They do not test whether the viral-load measurements are valid, whether dPCR is an appropriate method, or whether the clinical conclusions follow. The headline impact is recorded as not affecting the headline for the reasons stated above.
