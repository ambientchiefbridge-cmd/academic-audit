# Audit Report: Burden of rheumatoid arthritis among US Medicare population: co-morbidities, health-care resource utilization and costs.

- Work ID: `appl-pmc6649951`
- Track: `applied-econ`
- DOI: `10.1093/rap/rky005`
- PMCID: `PMC6649951`
- Journal: Rheumatology advances in practice

## Target Work & Canonical Source Anchors

- `pmc_pmc6649951` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6649951&retmode=xml` (SHA-256: `a6228bdc718c0d42d17bf2875bfa85b7231ed19ec64b9e72db62f7eccaec5a80`)

The paper is a retrospective cohort analysis of Medicare fee-for-service beneficiaries aged 65 years or older, with claims data from 2010 to 2013. Each of 115,867 patients with rheumatoid arthritis (RA) was matched 1:1 to a patient without RA on age, sex, race and region. Table 1 reports baseline characteristics, common co-morbidities, RA-related therapies, and relative risks with 95% intervals. Table 2 reports generalized linear model (GLM) adjusted costs. The precheck found two tables, four figures and no supplement. The figures were not used for any number in this report, because their values are shown only as images.

## Audited Claims & Verbatim Quotes

The audited numbers are the printed counts and percentages of Table 1, the printed relative-risk intervals of Table 1, the cohort totals in the Results text, and the cost figures in the Results and Table 2. Each sealed check quotes its source passage in `source_locator`. One example is the matching sentence: "Each RA cohort patient was matched (1:1) with a patient without RA". The Results state 3,156,628 beneficiaries identified, 2,924,894 excluded, and 231,734 in the sample. Subtracting gives 231,734, which equals 2 times 115,867, so the statements agree with one another. The text gives general symptoms as 50.3% in the RA cohort and soft-tissue disorders as 17.4% in the control cohort. These round the two-decimal table values 50.25 and 17.35, and are listed under near-threshold items below.

## Deterministic Forensic Verification

Nine checks were sealed, all passing. Four are count-sum reconciliations of Table 1 blocks against the main-text cohort size of 115,867, using the `supplement_conservation` denominator rule: age (4 rows, sum 115,867), sex (2 rows), race (6 rows), and region (5 rows). Each block sums exactly to 115,867 with no declared missing or excluded count. The other five checks are log-midpoint tests of printed relative-risk intervals whose width exceeds 0.05: anemia 2.81 (2.76, 2.86), esophageal disease 2.36 (2.32, 2.40), soft-tissue disorders 2.61 (2.58, 2.65), cataract 1.94 (1.91, 1.97), and hypothyroidism 1.99 (1.96, 2.02). All five passed.

Rows run and passed, counted from the sealed checks and the recomputation: 17 count rows in four blocks (17 passed, 4 checks sealed); 9 intervals from the five wide-interval rows (5 sealed, 5 passed). The percentage recomputation described next was run on all 60 printed percentage cells (34 demographic, 20 co-morbidity, 6 therapy) and all 60 reproduce.

Every printed percentage in Table 1 was recomputed by hand as count divided by 115,867 and compared with its printed value at its printed decimals. All 34 demographic percentages reproduce. All 20 co-morbidity percentages reproduce, and so do the 6 RA-related therapy percentages. These are not sealed. The gate cannot bind space-separated counts such as "25 653", or the cohort n "115 867", as literal values, and the `contingency` check needs those bindings.

All ten printed relative-risk intervals were also recomputed from the counts, as the ratio of RA to control counts with a Wald interval on the log scale. Each printed point estimate and each printed bound matches at two decimals. The paper does not state its interval method, so this is reported and not sealed. The five narrow intervals (width 0.05 or less) were not counted, because a midpoint check on a narrow interval is containment-only.

Table 2 was checked for additivity. Inpatient/ED, outpatient and pharmacy costs do not sum to the printed totals. For the control group the components sum to 1,602 + 2,091 + 2,523 = 6,216, against a printed total of 6,712. For the RA group they sum to 3,973 + 7,109 + 4,928 = 16,010, against a printed total of 16,374. The Methods describe total cost as estimated with log10-transformed GLMs, and no passage states that the adjusted components add to the total. This difference is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check failed, so no counterfactual value is needed. Rounding bounds are the printed precision of each value: a one-decimal percentage has a half-unit of 0.05, and a two-decimal percentage has a half-unit of 0.005. The largest gap between a recomputed and a printed percentage was 0.0496 points for the demographic rows (Northeast, 16.9496 recomputed, 16.9 printed). That value is inside the half-unit of 0.05. For the co-morbidity rows the largest gap was 0.0046 points (41.7254 recomputed, 41.73 printed), and for the therapy rows it was 0.0356 points (39.6644 recomputed, 39.7 printed). Derived values, such as the recomputed percentages, are marked as derived. Printed values are the counts, percentages, intervals and totals that appear in the paper. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Three alternatives were considered for the items that did not seal. For the text values 50.3% and 17.4%, the likeliest explanation is that the text rounds the paper's own two-decimal table values. Rounded from the exact counts, those values would be 50.2% and 17.3%. A claim-level comparison against the printed table values passes, so these two values are near-threshold and not findings. For the Table 2 non-additivity, the likeliest explanation is that the total is a separate model estimate, which the Methods describe. For the co-morbidity and therapy percentages, every row reproduces on a denominator of 115,867, so no other denominator is needed.

The following were not sealed, because the kernel cannot test them or a benign explanation remains:

- The text gives ischemic heart disease (27.5% RA, 14.5% control) and peripheral vascular disease (21.0% RA, 9.6% control). Neither appears in Table 1. The printed ten rows are ordered by RA percentage, and both conditions fall below the tenth row (28.26%), which is consistent with their omission.
- The Methods give a data window of 1 January 2010 to 31 December 2013. The Results give 1 January 2011 to 31 December 2013 for the identified cohort. No printed number depends on which start year applies.
- Inpatient length of stay, emergency department costs, and the 0.96 and 0.40 inpatient/ED visit rates appear only in the text or in Figures 3 and 4. They were not tested.
- The Abstract calls RA-related costs "approximately half" of the RA-cohort total ($11,587 of $20,919, or 55.4%), and outpatient costs "nearly half" of total costs ($9,022 of $20,919, or 43.1%). These are wording choices, and no kernel applies to them.
- The p values printed as "<0.0001" or "<0.001" were not recomputed. No test name or statistic is printed for them, except that the Table 2 standard errors are consistent with p < 0.001.

## Limitations & Scope of Verdict

This verdict covers the printed Table 1 and Table 2 values, the Results and Abstract numbers that repeat them, and the relative-risk intervals of Table 1. The analysis used the cached full text from PubMed Central. The figures were not read as images, and no supplementary file was available. The Medicare fee-for-service population is not the whole Medicare population, as the paper itself notes. REPRODUCED_CLEAN means that all sealed checks reproduced. It does not assess the causal reading of the cost differences, the case definition, or the adjustment model, and those cannot be recomputed from printed values. The percentage recomputations above are hand checks and are not part of the sealed count.
