# Audit Report: Bortezomib with standard chemotherapy for children with acute myeloid leukemia does not improve treatment outcomes: a report from the Children's Oncology Group.

- Work ID: `clin-pmc7327649`
- Track: `clinical-trials`
- DOI: `10.3324/haematol.2019.220962`
- PMCID: `PMC7327649`
- Journal: Haematologica

## Target Work & Canonical Source Anchors

- `pmc_pmc7327649` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7327649&retmode=xml` (SHA-256: `43ec3848124b980e4475eab41466586aba057f5ac7ada2c8b59a0b6689f4b182`)
- `ctgov_nct01371981` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01371981` (SHA-256: `e3a8952bee4602e3527d39f86c94ed2f064cd2748c7c9aed6637136ec9b981f0`)

The paper reports the Children's Oncology Group phase III trial AAML1031, which randomized children with newly diagnosed de novo acute myeloid leukemia to standard chemotherapy with or without bortezomib. Enrollment ran from February 2011 to January 2016, and the data were frozen on December 31, 2017. The cached JATS XML for PMC7327649 carries the full article text. Its four tables and two figures are present only as image references: the cell contents of the tables and the consort diagram were not retrieved, so no value below was read from a table or figure image. The ClinicalTrials.gov record for NCT01371981 was used only for the registry comparison in the falsification section. Its primary outcome is event-free survival, and it lists an enrollment count of 1,645, which covers all arms and is not the same population as the paper's cohort.

## Audited Claims & Verbatim Quotes

The text states the following counts, which were used for the arithmetic checks. Each quote below was verified against the cached XML.

- Exclusions: "A total of 132 patients were excluded: 32 patients not meeting eligibility criteria, 102 patients with HAR FLT3 ITD who either enrolled (n=60) or did not enroll (n=42) on the phase I sorafenib treatment arm that concluded enrollment on July 31, 2017; this left 1,097 patients eligible for analysis."
- Enrollment: "1,231 patients were enrolled on the AAML1031 study."
- Randomization: "1,097 patients were randomized to standard chemotherapy (n=542) or standard chemotherapy with bortezomib (n=555)" (abstract), and "555 participants were randomized to the bortezomib arm and 542 to the control arm" (Results).

The Results text also gives remission rates (89% vs 91%, P=0.531 in the abstract), 3-year event-free survival (44.8±4.5% vs 47.0±4.5%, P=0.236), 3-year overall survival (63.6±4.5 vs 67.2±4.3, P=0.356), and toxicity P values for peripheral neuropathy (P=0.006) and intensive care unit admission (P=0.025). None of these can be recomputed from the text alone, for the reasons given below.

## Deterministic Forensic Verification

Fourteen rows were examined by hand and are listed in the examination inventory: two discrepancy rows (both tied to chk-1), five untested identities or unsupported tests, one explained derived consistency, five unavailable items, and one registry wording comparison that is inconclusive. Three count or percentage identities hold exactly (542 + 555 = 1,097; 60 + 42 = 102; 78% + 22% = 100%). The excluded-patient total against its printed components does not hold (sum 134, printed 132), and the enrolled-minus-analysed difference gives the same 134 against the same printed 132.

The printed components 32 and 102 sum to 134 (32 + 102 = 134). The printed total is 132. The enrolled and analysed counts also imply 134 (1,231 − 1,097 = 134). The sealed check, chk-1, is a flow check on the exhaustive, disjoint exclusion groups: parts 32 and 102, printed total 132, unit people. It returns a mismatch of 2 against the printed total. Because the mismatch closes if one digit is changed (134 to 132), it is reported here as a count-sum discrepancy in the text rather than as a substantive finding about the trial's outcomes. Its headline impact is recorded as does not affect the headline: the exclusion count is not an input to the EFS or OS comparisons.

The second identity that uses the same printed 132 (1,231 − 132 = 1,099 against the printed 1,097 analysed) re-expresses the same printed value and is counted once, as chk-1. The count of checks sealed in this report is one.

Rows not sealed, with the reason for each:

- Remission 89% vs 91% (P=0.531): the arm denominators are not printed in the text, so no percentage can be tested against counts.
- EFS 44.8±4.5% vs 47.0±4.5% (P=0.236) and OS 63.6±4.5 vs 67.2±4.3 (P=0.356): the main text does not state the test. The paper does not say in the text what the ± values are. A simple Wald comparison that reads them as standard errors gives a two-sided p of about 0.73 for EFS (z = −0.35) and about 0.56 for OS (z = −0.58). These values are shown only to indicate that the printed P values cannot be reproduced by that method; the paper's test is not stated, so no check was sealed.
- Remission at the end of Induction II (about 84% of 1,097 and 90% of the 1,024 evaluable patients): the derived counts are consistent with each other (0.84 × 1,097 = 921.5; 0.90 × 1,024 = 921.6). The difference of 73 patients (1,097 − 1,024) is not explained in the text. This is a derived consistency and not a kernel check.
- Peripheral neuropathy (P=0.006) and intensive care admission (P=0.025): the counts and tests appear only in tables that were not retrieved.
- Tables 1 to 4 and Figure 1: not retrieved; no value from them is used.

Printed values are the exclusion components, the total, the enrolled and analysed counts, and the randomized arm sizes. Derived values are the sums and differences above and the Wald values. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The implied excluded count is 134 on every printed route: the components (32 + 102), the enrolled and analysed counts (1,231 − 1,097), and the eligible count against enrollment. The printed total of 132 is the only value that differs.

Two benign alternatives were rerun under the same flow check, because the paper does not rule them out.

- Overlap of 2 patients between the eligibility group and the HAR group. Then 32 + 102 − 2 = 132 matches the printed total. However, 1,231 − 132 = 1,099, which does not match the printed 1,097 analysed.
- Eligibility component of 30 instead of 32. Then 30 + 102 = 132 matches the total, with the same mismatch against 1,097.

Neither alternative reconciles all printed totals at once. The value that reproduces the components and both printed totals is 134. Which printed number is wrong, or whether the paper counts a group differently from its text, cannot be determined from the text. The sensitivity bound for the sum check is exact (integer counts, no rounding tolerance), so the mismatch of 2 is not a rounding effect.

## Falsification Checks & Alternative Explanations

- Rounding: the three printed counts are integers, so the half-unit tolerance is zero. The mismatch is not a rounding effect.
- Overlap and eligibility alternatives: described above; neither removes the conflict with the printed 1,097 and 1,231.
- Abstract wording: the abstract describes the 1,097 patients as "randomized", while the Results describe 1,097 as "eligible for analysis" after exclusions. Both descriptions use the same number, so this is a wording difference and was not sealed.
- Registry comparison: the registry primary outcome is event-free survival in patients without HAR FLT3/ITD mutations, measured at three years. The paper's EFS definition lists death, refractory disease, or relapse, while the registry definition lists induction failure, relapse, secondary malignancy, or death. The registry record is the current version (last updated in 2026), not the version in force before publication, and its enrollment count (1,645) covers all arms. The definitional difference is recorded here and was not sealed, because the difference concerns the wording of the outcome, not a printed number.
- Survival P values: the test is not stated in the main text, so an alternative test (log-rank, Cox, or a Wald comparison of the printed standard errors) could give a different result. No check was sealed on these values.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic of the printed exclusion counts in the text of PMC7327649. It does not assess the trial's efficacy or toxicity conclusions.

The four tables and two figures are present in the cache only as image references and were not retrieved. The Online Supplementary Appendix, which the paper cites for the test methods, was not retrieved. As a result, no remission, survival, or toxicity value in the tables could be checked, and the reported P values could not be recomputed. The registry record is the current ClinicalTrials.gov version and not the pre-publication version, so registry comparisons are limited to the wording of the primary outcome.

The verdict of FINDING_CONFIRMED rests on one sealed check (chk-1, tier 2, does not affect the headline). It records a mismatch between the printed excluded total and its printed components; it does not establish how the discrepancy arose.
