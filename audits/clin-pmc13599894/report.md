# Audit Report: MedDRA adoption and adverse event reporting quality in gastrointestinal and abdominal surgery randomised controlled trials: a cross-sectional analysis.

- Work ID: `clin-pmc13599894`
- Track: `clinical-trials`
- DOI: `10.1136/bmjopen-2026-117978`
- PMCID: `PMC13599894`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

- `pmc_pmc13599894` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13599894&retmode=xml` (SHA-256: `f86def2b596a05961692f69cfc9287978285a6da4a16ba6e5bc6cf46a474aa3e`)
- `ctgov_nct00401375` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00401375` (SHA-256: `0a46a5e2663add965c22b10d2871d468a41da67ee5748164b7d06663446a83ee`)
- `ctgov_nct00528970` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00528970` (SHA-256: `e7d185dbdf8a348a77b42daa9a6ab9e8b4676a0770181491f6d5c2305460b712`)
- `ctgov_nct03852524` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03852524` (SHA-256: `14cccdeca186d900ee089fa0717945bace67ce5e96046bca0e8985e4846bdc96`)

The target is a cross-sectional analysis of 116 gastrointestinal and abdominal surgery randomised controlled trials registered on ClinicalTrials.gov with results posted between September 2009 and December 2024, each with an associated peer-reviewed publication. It compares adverse event (AE) reporting in the registry with the publication. It reports the prevalence of MedDRA documentation, univariable predictors of MedDRA use (Table 5), and score comparisons by MedDRA group (Tables 3 and 4). All numbers in this audit come from the JATS full text. The three ClinicalTrials.gov records above were retrieved for source anchoring; the registry-level comparisons were not recomputed from them. The online supplemental files and the OSF data deposit were not downloaded, so the supplemental tables are untested.

## Audited Claims & Verbatim Quotes

Abstract, Results: "Among 116 included trials, only 22 (18.8%) explicitly documented MedDRA use."

Results, transparency paragraph: "Trials without any reported MedDRA use had a median transparency index of 3.5 (IQR 1.0-6.0)." Table 3, row for the same group: "No MedDRA use 94 2.0 (0.0-5.0) 0.0 (0.0-1.0) 2.0 (0.0-5.0)". The extraction tool prints en dashes as hyphens; no range is used in any binding.

Table 1: "SAE participant counts 23 (19.8) 93 (80.2) 0 (0.0)", continuing through the seven domains.

Table 2, first block: "CT.gov only 18 11 (61.1) 14 (77.8) 10 (62.5)" through "No MedDRA use 94 80 (85.1) 47 (90.4) 55 (82.1)". Second block: "CT.gov only 18 16 (88.9) 13 (81.2) 8 (80.0) 17 (94.4)" through "No MedDRA use 94 85 (90.4) 57 (93.4) 21 (100.0) 90 (95.7)".

Methods: "Trials lacking data in both sources for each specific dimension were omitted from that dimension's denominator and therefore did not contribute to percentage calculations."

Claims checked: the abstract prevalence (22 of 116); the Results median for trials without MedDRA use; the seven Table 1 domains; the SAE participant and OAE threshold rows of Table 2 by group; and the overall rows of the four remaining Table 2 outcomes.

## Deterministic Forensic Verification

The sealed proof has 10 checks: two FINDING_CONFIRMED (chk-01, chk-02) and eight REPRODUCED_CLEAN (chk-03 to chk-10). The verifier reports ok: true for this bundle.

chk-01, contingency, abstract prevalence: 22 of 116 trials is 19.0% (exact 18.966%). The printed 18.8% is outside the half-unit rounding interval [18.75, 18.85) at one decimal, by 0.116 percentage points. The printed value is reproduced only with a denominator of 117 (22/117 = 18.80%). The paper states 116 included trials in the abstract, the Results, Table 1 and Table 2. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.

chk-02, claim consistency, matched mode: the Results text gives a median Harms Transparency Index of 3.5 (IQR 1.0-6.0) for the 94 trials without MedDRA use. Table 3 gives 2.0 (0.0-5.0) for the same group, on the same endpoint, scale, population and unadjusted basis. The difference is 1.5 points against a tolerance of 0.1 (two half-units at one decimal). The text value equals the Overall row of Table 3 (3.5, IQR 1.0-6.0). Verdict: CLAIM_CONSISTENCY_MISMATCH.

chk-03, contingency, Table 1: seven domains, each with concordant, discordant and neither-reported counts summing to 116. All 18 printed percentages reproduce at one decimal with denominator 116. Verdict: REPRODUCED_CLEAN.

chk-04, chk-07 and chk-09, contingency, Table 2 group rows for SAE participants, OAE participants and OAE threshold. These are the outcomes in which no MedDRA group has trials that did not report the outcome, so each group's denominator is its printed N. Concordant counts are derived as N minus discordant. All 12 group percentages reproduce. Verdict for each: REPRODUCED_CLEAN.

chk-05, chk-06, chk-08 and chk-10, contingency, Table 2 overall rows for SAE events, mortality, OAE events and treatment discontinuation. The denominator is the sum of the discordant count (Table 2) and the concordant count (Table 1). The printed percentages reproduce: 64/73 = 87.7%, 67/87 = 77.0%, 73/80 = 91.25% printed 91.2, and 30/32 = 93.75% printed 93.8. The last two sit exactly on a rounding boundary and are accepted under half-even rounding. The paper does not state its rounding rule; half-up would print 91.3 and 93.8. Verdict for each: REPRODUCED_CLEAN.

Rows run in the kernel: 24 (7 in Table 1, 12 group rows, 4 overall rows, and the abstract row). Percentages run: 35. Sealed checks: 10, of which two are mismatches.

Not run through the kernel, reconciled by hand: the group rows for SAE events, mortality, OAE events and treatment discontinuation. Their denominators (trials reporting the outcome) are not printed, so the cells cannot be bound to source values. The implied values are as follows. SAE events: 14/18, 1/1, 2/2 and 47/52, with neither-reported counts 0, 0, 1 and 42 summing to Table 1's 43. Mortality: 10/16, 1/1, 1/3 and 55/67, with neither-reported counts 2, 0, 0 and 27 summing to 29. OAE events: 13/16, 1/1, 2/2 and 57/61, with neither-reported counts 2, 0, 1 and 33 summing to 36. Treatment discontinuation: 8/10, 1/1 and 21/21 for three groups, with the publication-only trial not evaluable.

Discrepancy not sealed: the publication-only treatment discontinuation cell is printed as 0 (0.0). Under the table footnote, that trial has no evaluable denominator; Table 1 counts 84 neither-reported trials for this outcome, and the Any MedDRA use row (9 of 11, 81.8%) reproduces only if the publication-only trial is excluded. A percentage cannot be computed from a zero denominator, so the printed value is not a checkable percentage. The cell should read as not evaluable.

Not deterministic, not sealed: the Wilcoxon p values in Table 4 (12 values across three outcomes and four comparisons) and the Hodges-Lehmann intervals. No test statistic is printed, so no p value can be recomputed from the printed values.

Not deterministic, not sealed: the seven odds ratios in Table 5. The printed intervals are asymmetric on the log scale. For example, the industry OR of 29.32 (8.94 to 118.50) has a ratio of 3.28 from the lower limit and 4.04 to the upper limit. The paper does not state whether p values come from a Wald test or a likelihood-based test. Wald-implied p values computed from the printed intervals differ from the printed values: US site 0.062 against 0.050, phase 4 0.164 against 0.139, AE burden 0.065 against 0.061. No kernel mode tests a likelihood-based p value, so these rows are not sealed.

Not sealed: the Cochran-Armitage trend p value (0.085) for MedDRA adoption by year, because no yearly counts are printed. Figures 1 and 2 are image-only and were not read. The online supplemental tables were not downloaded.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the abstract prevalence, the printed 18.8% matches 22 of 117 trials, which is not the paper's denominator. At 116 trials, no count rounds to 18.8% at one decimal: 21/116 = 18.1% and 22/116 = 19.0%. The conclusion that fewer than 20% documented MedDRA use holds at either the printed or the recomputed value.

For the Results transparency median, the paper gives 3.5 in the text and 2.0 in Table 3 and in the Discussion. The printed values do not show which is correct. The Overall row of Table 3 is 3.5, so the text value may have been taken from that row. Either reading leaves the Table 4 p values and the Table 5 odds ratios unchanged, because they are reported separately.

For the treatment discontinuation column, the Any MedDRA use row (9 of 11, 81.8%) and the Overall row (30 of 32, 93.8%) reproduce only if the publication-only trial is excluded from the evaluable denominator. If the trial were evaluable with no discontinuation, the Any row would be 9 of 12 (75.0%) and the Overall row 30 of 33 (90.9%). Neither value is printed, and Table 1 fixes the evaluable total at 32, so the exclusion reading is the one consistent with the printed totals.

## Falsification Checks & Alternative Explanations

Abstract prevalence (chk-01). The only benign alternative tested was a different denominator. Denominator 117 appears nowhere in the paper, so it cannot be adopted. The footnotes of Tables 1 and 2 define no other denominator for the overall MedDRA count. The printed value is not a one-digit change from 19.0%, so a single-digit transcription error does not explain it.

Transparency median (chk-02). The reading that Table 3 is correct and the Results sentence took its value from the Overall row is consistent with the printed values. The reading that the Results sentence is correct is not consistent with Table 3 or with the Discussion, which gives 2.0 for the same group.

Table 2 group and overall rows (chk-04 to chk-10). The reconciliations depend on the stated footnote: trials that did not report an outcome in either source are excluded from its percentage denominator. Under that footnote the neither-reported counts reproduce Table 1 exactly for every outcome. The kernel checks pass only under that reading.

Table 4 and Table 5. The paper states univariable logistic regression with complete-case analysis and no imputation. The test and interval methods are not identified beyond that, so the rows above are reported as not deterministic.

Wording. The abstract describes the US-site association as significantly higher at p = 0.050. That wording depends on a significance threshold the paper does not state. It is not a numerical discrepancy, so it is not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed JATS text, Tables 1 to 5, and the Results and Discussion text. It does not cover the online supplemental files, the OSF deposit, the figures as images, or the registry records for the 116 trials. The kernel checks test internal arithmetic and reconciliation between printed tables. They do not test whether the underlying registry and publication counts are correct at source. The composite scores are described by the paper as investigator-developed and unvalidated, and this audit does not assess their validity.

Two discrepancies are sealed. Both are small and descriptive, and neither changes the direction of the reported association. The Table 1 domains and the Table 2 outcomes agree with one another under the stated footnote. The items listed above under not sealed are not deterministic from the printed values, so they are reported here as unresolved rather than as clean or as findings.
