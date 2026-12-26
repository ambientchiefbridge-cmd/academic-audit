# Audit Report: Single-dose 177Lu-PSMA-617 followed by maintenance pembrolizumab in patients with metastatic castration-resistant prostate cancer: an open-label, dose-expansion, phase 1 trial.

- Work ID: `clin-pmc10667020`
- Track: `clinical-trials`
- DOI: `10.1016/s1470-2045(23)00451-5`
- PMCID: `PMC10667020`
- Journal: The Lancet. Oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc10667020` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10667020&retmode=xml` (SHA-256: `3fc59ec69f65e88cab1167e551aaa92251f1af2f623d450b8420df1d2308afa3`)
- `ctgov_nct03805594` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03805594` (SHA-256: `fb48e149cbe9604e3c77da2ebcef0a2cc945600ce77c2646d98e0762004b49d7`)
- `ctgov_nct05766371` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05766371` (SHA-256: `73431fdaa173e292c9f757c235709f53dc9db00ca7dffca798e86a30847a22d4`)

This audit covers a phase 1, open-label, dose-expansion trial of a single dose of 177Lu-PSMA-617 followed by maintenance pembrolizumab in men with metastatic castration-resistant prostate cancer, published in The Lancet Oncology in 2023. The trial enrolled 43 patients: 18 in Part A, which had three dose schedules of six patients each, and 25 in Part B. The full-text record and the two linked registry records were retrieved and hashed as listed above. The registry records were used only to confirm the trial identifiers. The audit examines the baseline characteristics table (Table 1), the treatment-emergent adverse event table (Table 2), and the percentages quoted in the Results text that refer to those tables.

## Audited Claims & Verbatim Quotes

Ten checks were run and sealed. Four check Table 1 partitions, in which the printed counts for race, HRD status, ECOG status and progression type sum to the printed denominator of 43. Three check single Table 1 percentages against that same denominator: prior abiraterone printed as 12 (30%), prior second-generation antagonist printed as 9 (18%), and visceral metastases printed as 11 (30%). The remaining three check Table 2 flow, one each for xerostomia, diarrhoea and rash at Grade 1-2, comparing the printed overall count with the sum of the four disjoint cohort counts: Part A schedules 1, 2 and 3 and Part B.

Each check is anchored to a verbatim passage of the table in the full-text record, and every literal printed count used in a binding appears in its anchored passage. In addition, every count-and-percentage cell in Table 2 was recomputed against its cohort denominator. All 56 cells reproduce at the rounding shown. Those cells are not sealed as separate checks because they are not claim comparisons, so they are recorded in the examination inventory only as a supporting pass.

## Deterministic Forensic Verification

The four Table 1 partitions reproduce cleanly. Race counts 35, 5, 2 and 1 sum to 43; HRD status counts 37, 3 and 3 sum to 43; ECOG counts 16 and 27 sum to 43; progression type counts 10 and 33 sum to 43. Their printed percentages reproduce as well.

The three single-cell percentages do not reproduce. At a denominator of 43, 12 patients is 27.9%, printed as 30%; 9 patients is 20.9%, printed as 18%; and 11 patients is 25.6%, printed as 30%. The exact values lie outside the rounding interval of the printed figure by 1.6, 2.4 and 3.9 percentage points respectively. The contingency check returns CONTINGENCY_MARGIN_IMPOSSIBILITY for each. The three prior-therapy and visceral rows are sealed as discrepancies, and the partition check on the same block (12, 9 and 22 summing to 43) is recorded as a hand check, which reproduces.

The three Table 2 flow checks return CLAIM_CONSISTENCY_MISMATCH. For xerostomia at Grade 1-2, the four cohort counts sum to 10 while the overall count is printed as 9, a difference of 1. For diarrhoea, the cohort counts sum to 9 against a printed overall of 7, a difference of 2. For rash, the cohort counts sum to 2 against a printed overall of 3, a difference of 1 in the opposite direction.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the single-cell percentage path and the cohort-sum path. For the percentage rows, the count that would reproduce a printed 30% at a denominator of 43 is 13 patients (30.2%), not 12 or 11. No whole-number count out of 43 rounds to 18%, so the printed 18% cannot arise from any count at that denominator. For the flow rows, the printed overall count would be correct only if the cohort counts overlapped or if one cohort count were misprinted. The paper describes the cohorts as disjoint, so neither explanation is stated.

Sensitivity to the denominator was tested. If the denominator were 37, the HRD wildtype count, the visceral row would read 29.7%, which rounds to 30%. If the denominator were 40 or 50, the abiraterone and second-generation rows would round to 30% and 18%. These alternatives are not stated anywhere in the paper, and they would break the partition of the same block at 43. They are therefore recorded as sensitivity bounds only and do not change the verdict.

## Falsification Checks & Alternative Explanations

The Table 1 footnote states only the data format and abbreviations. It does not give a missing-data denominator or a different base for any row, so no benign explanation based on missing data is available from the printed text. The alternative denominators above were tested and rejected for the reasons given.

For Table 2, the most direct alternative is that a patient is counted in more than one cohort. The paper does not describe such an overlap, and the overall cohort is printed as 43, which equals the sum of the four cohort sizes (6, 6, 6 and 25). A second alternative is that the overall column counts a different event definition. The table headings do not indicate that, so it cannot be confirmed from the printed text.

Joint pain is printed as 33% in the Results text and 30% in the Table 2 Grade 1-2 column. The text figure is for any grade. Table 2 prints 13 patients at Grade 1-2 and 1 at Grade 3, so 14 of 43 have an event of any grade, which is 32.6% and rounds to 33% (derived). The two figures agree and there is no discrepancy.

One regression result in the Results text was recomputed by hand. It prints t(48) = −2·95 with p = 0·01. The two-sided p for that t is 0.0049, and 0.0048 to 0.0050 over the rounding of t (derived). That sits just below the 0.005 that would round up to 0.01. The decimals are printed with a middle dot, which cannot be bound to a numeric check, so this row is reported here and not sealed. It is significant at 0.05 under either value.

## Limitations & Scope of Verdict

The verdict is limited to the ten sealed checks. The supplementary material was not downloaded, and no person-level records are available. The overall-cohort best-response partition (2, 20, 12 and 9 of 43) adds up by hand but is not sealed, because two of its counts are printed as words. The 22 of 43 progression-free patients at six months and the median progression-free survival interval are recorded as untested, because the interval method is not stated.

Among the sealed checks, the nearest row to its rounding boundary is the abiraterone percentage, which is 1.6 percentage points outside its rounding interval. The three Table 2 flow differences are whole-patient differences of 1, 2 and 1, so no rounding can account for them. The headline efficacy and safety conclusions of the trial are not assessed here, and the findings are classified as not affecting the headline.

Ten of ten checks were run and sealed. Ten rows are present in the examination inventory with their check identifiers. Discrepancies that could not be sealed are listed above with their reasons.
