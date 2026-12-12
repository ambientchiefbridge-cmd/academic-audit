# Audit Report: Ropeginterferon alfa-2b-njft treatment in essential thrombocythemia across different driver mutations: results from a North American, single-arm, multicentre study (EXCEED-ET).

- Work ID: `clin-pmc13267617`
- Track: `clinical-trials`
- DOI: `10.1016/j.lana.2026.101529`
- PMCID: `PMC13267617`
- Journal: Lancet regional health. Americas
- Registration: `NCT05482971`

## Target Work & Canonical Source Anchors

The audited article reports EXCEED-ET, a phase 2b, open-label, single-arm, multicentre trial of ropeginterferon alfa-2b-njft in essential thrombocythemia at 28 sites in the United States and Canada. The Results text states that 106 patients were screened and 91 enrolled and treated. The canonical source is the PMC JATS XML recorded in the source snapshot (`pmc_pmc13267617`). The precheck found three tables (Table 1 baseline demographics, Table 2 allele-burden changes, Table 3 treatment-emergent adverse events), three figures, and one supplement entry.

The ClinicalTrials.gov record NCT05482971 was retrieved from the cache. Its enrollment is listed as 91 with type ACTUAL, which agrees with the article. The registry primary outcome text differs in wording from the article's primary endpoint, discussed under Limitations.

## Audited Claims & Verbatim Quotes

The audit tested whether printed counts, denominators and percentages agree, and whether the sex, race, risk and symptom-stratum counts sum to the printed N. Items 2 to 5 below are recorded observations and are not counted checks. The verbatim sources, extracted with `desk.py quote`, are:

1. Table 1 sex and race rows: "Sex — no. (%) Female 57 (62.6) Male 34 (37.4) Race — no. (%) Caucasian 71 (78.0) Black or African American 5 (5.5) Asian 7 (7.7) Hispanic 3 (3.3) Other 5 (5.5)" (`.//table-wrap[@id='tbl1']`).
2. Results, race-stratified response: "Response was observed in 41/71 (57.2%; 95% CI: 44.6%, 69.7%) of Caucasian, 4/7 (53.0%; 95% CI: 12.8%, 93.2%) of Asian, 5/5 (100%; 95% CI: 47.8%, 100.0%) of Black/African American, and 2/3 (66.7%; 95% CI: 9.4%, 99.2%) of Hispanic patients" (`.//sec[@id='sec3']`).
3. Results, prior hydroxyurea users: "the rate of the objective modified ELN response at both Months 10 and 13 was 33.4% (8/24; 95% CI: 12.7%, 54.1%)" (`.//sec[@id='sec3']`).
4. Results, thromboembolic events: "thromboembolic events occurred in 3/91 (3.4%) of patients" (`.//sec[@id='sec3']`).
5. Discussion, enrolment composition: "EXCEED-ET specifically enrolled patients with ET in the US and Canada with 78.0% (71/92) being Caucasians and 7.7% (7/91) being of Asian origin" (`.//sec[@id='sec4']`).
6. Statistical methods: "Categorical outcomes were summarized with counts and exact 95% CI" (`.//sec` in the statistics section), with the same paragraph stating "Missing data for the primary efficacy endpoint were imputed by assuming missing at random (MAR) 30 using multiple imputation (MI) methodology."

The Results also state "71/91 (78.0%)" for White participants, so the same article gives the 78.0 percent figure with denominator 91 in one place and denominator 92 in the Discussion.

## Deterministic Forensic Verification

Seven contingency checks were run with the `contingency` kernel (`verify_contingency`), and all seven returned REPRODUCED_CLEAN. The Table 1 batch covered 25 count/percentage pairs at denominator 91, and the Table 3 batch covered 71 pairs at denominator 91. At a denominator of 91 one patient is 1.1 percentage points, so each printed one-decimal percentage identifies a single count and the batches are discriminating. Printed values are the counts, denominators and percentages in the text and tables. Derived values are the recomputed exact shares and the sums of the stratum counts.

| Check | Content | Kernel verdict |
|---|---|---|
| chk-t1-sex-margin | Female 57 plus male 34 | REPRODUCED_CLEAN |
| chk-t1-race-margin | Race categories sum to 91 | REPRODUCED_CLEAN |
| chk-t1-ipset-margin | IPSET-t counts sum to 91 | REPRODUCED_CLEAN |
| chk-t1-mpnsaf-margin | MPNSAF TSS counts sum to 91 | REPRODUCED_CLEAN |
| chk-t1-pct-batch | 25 Table 1 pairs at N = 91 | REPRODUCED_CLEAN |
| chk-t3-pct-batch | 71 Table 3 pairs at N = 91 | REPRODUCED_CLEAN |
| chk-text-clean-pairs | 11 Results pairs with printed denominators | REPRODUCED_CLEAN |

The four Table 1 stratifications tested as margin checks (sex, race, IPSET-t risk and MPNSAF TSS) sum to the printed N of 91. The hydroxyurea (24 plus 67) and thrombosis-history (15 plus 76) rows also sum to 91 by inspection but were not run as checks. Every one of the 107 percentage pairs in the three batches lies within 0.05 points of its exact count share.

Five text percentages were also compared with their printed count fractions and are recorded here without being counted. 41/71 gives 57.746 percent against the printed 57.2. 4/7 gives 57.143 percent against 53.0. 8/24 gives 33.333 percent against 33.4. 3/91 gives 3.297 percent against 3.4. 71/92 gives 77.174 percent against 78.0, while 71/91 gives the printed 78.0 and the Results and Table 1 use 91. The values 5/5 and 2/3 are consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets the five recorded text percentages against the shares computed from the printed counts. The printed confidence intervals for three of them were examined to see whether the percentages behave like raw count fractions. For 41/71 the printed interval 44.6 to 69.7 has centre 57.15 and half-width 12.55; a Wald interval for the raw fraction is 46.3 to 69.2 and a Clopper-Pearson exact interval is 45.4 to 69.4. For 4/7 the printed interval 12.8 to 93.2 has centre 53.0 and half-width 40.2; the raw Wald interval is 20.5 to 93.8 and the exact interval is 18.4 to 90.1. For 8/24 the printed interval 12.7 to 54.1 has centre 33.4 and half-width 20.7; the raw Wald interval is 14.5 to 52.2 and the exact interval is 15.6 to 55.3. In each case the printed interval is symmetric about the printed percentage rather than the count share, and it is wider than a Wald interval at the printed percentage (half-widths 11.5, 37.0 and 18.9). This pattern is what a model-based or multiply imputed estimate with its own standard error would produce, and the Methods state that missing primary-endpoint data were handled by multiple imputation.

The printed subgroup difference of 4.2 points (57.2 minus 53.0) compares with 0.6 points from the raw counts. The article's statement that the responses were similar holds under either set of values.

## Falsification Checks & Alternative Explanations

Each counted check cites the statistics-section sentence on categorical summaries as its methods quote. The margin checks rely only on printed integers, so rounding cannot affect them. The percentage batches allow plus or minus 0.05 points around each printed value, and all pairs fall inside that bound.

For the five recorded text percentages, two benign explanations remain open. The first is that they are model-based estimates: the symmetric, wider-than-Wald intervals described above fit that reading, and the article does not state which estimator was used for each subgroup. The second is a transcription slip; the 71/92 and 3.4 percent values in particular look like single-character differences from 71/91 and 3.3 percent. Because neither explanation can be excluded from the printed text, these values were not treated as defects.

## Limitations & Scope of Verdict

The audit covers the arithmetic of the printed tables and Results counts. Not counted as kernel checks, but seen during the review, are the following.

1. The sentence "28 patients (31.1%) achieved a durable ELN response" gives no denominator. With 91 patients the value is 30.8 percent (28/91 = 30.769). The printed value matches 28/90 (31.111), which is not described in the article.
2. Table 2 CDKN2A row: the absolute change is printed as mean 13.1 and median -13.1 with a single patient. For one patient the mean and median are equal, and the printed signs also conflict with the printed relative change of -31.0 percent.
3. The primary endpoint rate of 60.2 percent is an MI-based estimate. No whole-number count over 91 gives 60.2 (54/91 = 59.3 and 55/91 = 60.4). This is consistent with the stated imputation.
4. The Table 2 mean VAF changes have CI-derived p-values that agree with the printed values within endpoint-rounding bounds, assuming n = 20 (JAK2), 25 (CALR) and 8 (MPL) and a t-based interval. The test type is not stated, so this was not run as a kernel check.
5. Registry: the registry enrollment (91) matches the article. The registry primary outcome describes peripheral blood count remission over a 32-week window, while the article's primary endpoint is a durable modified ELN response at Months 10 and 13. No registry history snapshot was retrieved, so `registry_diff` was not run.

The figures and the supplement (Table S1 and Fig. S1) were not examined, and no value was read from a figure image. The verdict is REPRODUCED_CLEAN on the seven checks listed. The five text percentages are recorded observations, and the audit makes no statement about how they were produced.
