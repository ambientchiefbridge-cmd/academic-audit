# Audit Report: Stress sensitization among severely neglected children and protection by social enrichment.

- Work ID: `clin-pmc6920417`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-019-13622-3`
- PMCID: `PMC6920417`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6920417` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6920417&retmode=xml` (SHA-256: `f8ddbadd0cc58898af2596e7039c023d91d9ac214fa91dfbe9ab0abe3a76d55b`)
- `ctgov_nct00747396` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00747396` (SHA-256: `86a6e9e443c23bdb9fdf2de1d1f8522dfa83c4541294b839dcc70acf0ffa1646`)

The paper reports a longitudinal randomized trial of foster care versus care-as-usual for children reared in Bucharest institutions (the Bucharest Early Intervention Project, registered as NCT00747396), with a never-institutionalized comparison group. Printed sample sizes: 136 children randomized; 142 with life-event data (care-as-usual 48, foster care 50, never-institutionalized 44); 149 with age-16 outcome data (49, 52, 48); overlap N = 134 (47, 48, 39). The intent-to-treat analysis uses N = 95. Derived by addition from the printed group values: 47 + 48 = 95 and 47 + 48 + 39 = 134. The cached sources are the JATS full text and the ClinicalTrials.gov record. The supplementary files and the figure images were not read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The primary claim is that more stressful life events at age 12 predicted higher externalizing problems at age 16 among ever-institutionalized children (Table 2, B = 0.11, 95% CI [0.01, 0.20]) and among care-as-usual children in the intent-to-treat analysis (Table 3, B = 0.18, 95% CI [0.01, 0.36]), with no association among foster care children (B = 0.02, 95% CI [-0.09, 0.12]).

The paper states the primary outcome as: "Thus, the primary outcome was externalizing problems at age 16." Its limitations state: "replication using diagnostic interviews is warranted."

The Table 4 caption reads "Descriptive statistics and sample demographics for study groups at age 12." Its printed cells were checked as counts with printed percentages: Sex (Male 45.5% (20/44), 56.3% (27/48), 48.0% (24/50)); Ethnicity (Romanian 94.9% (37/39), 48.9% (23/47), 58.3% (28/48)); and the number of stressful life events (0 = 11.4% (5/44), 2.1% (1/48), 12.0% (6/50)).

The ClinicalTrials.gov record lists 23 primary outcomes, including "Changes in Psychiatric Symptomatology in adolescence", described as the "Diagnostic Interview Schedule for Children -IV" with time frame "12 years, 16 years". Its two secondary outcomes are the Lab-TAB and the Bruininks-Oseretsky Test-2.

## Deterministic Forensic Verification

Rows run: 3 sealed checks, all reproduced. They are contingency checks on the three printed blocks of Table 4 (sex, ethnicity and life events). Each block has counts, group denominators and printed percentages. Every printed percentage reproduces from its count and denominator at its printed decimals (6 cells for sex, 9 for ethnicity, 24 for life events). Every count column sums to its group denominator (44, 48, 50; ethnicity 39, 47, 48). A registry comparison was made by reading the record and is reported, unsealed, under Falsification Checks below.

Derived, not sealed: the pooled life-event distribution (0 = 8.5%, 1 = 19.0%, 2 = 19.7%, 3 = 19.0%, 4 = 7.0%, 5 = 8.5%, 6 = 7.7%, 7+ = 10.6%) equals the Table 4 counts summed across groups (12, 27, 28, 27, 10, 12, 11, 15; total 142) at printed precision. The dependent and independent distributions in the text are consistent with a denominator of 142 at printed precision, but their counts are not printed, so they were not sealed.

Table 2 and Table 3, checked by hand, not sealed. Each B lies at the midpoint of its CI within rounding. The printed stars match Wald z tests from the CI: Ever total p = 0.023 (*), Ever independent p = 0.004 (**), CAU total p = 0.044 (*), CAU independent p = 0.004 (**). All other printed coefficients are non-significant at the Wald level. regression_consistency without a printed SE or t statistic tests CI containment only, so these rows were not counted as substantive checks.

Table 1, not sealed, with the arithmetic shown. Using the printed means and SDs of dependent events (M 1.19, SD 1.21), independent events (M 1.94, SD 1.69) and total events (M 3.22, SD 2.48), and the printed correlation of dependent with independent events (r = 0.36): (a) the sum of the component means is 3.13, and the printed total mean is 3.22; (b) the variance identity for an exact split gives SD(total) of about 2.39 to 2.42, against the printed 2.48; (c) the identity-implied correlations are r(dependent, total) of about 0.73 to 0.74 (printed 0.75) and r(independent, total) of about 0.85 to 0.86 (printed 0.87). Table 1 prints no N per variable, the open-ended categories (4+, 5+, 7+) have no numeric value stated, and the paper does not state whether the total is the sum of the coded parts on the same sample. No kernel mode tests component means or variances, so these were not sealed.

Rows that sit near a threshold: Table 2 total (B = 0.11; CI midpoint 0.105) and Table 3 CAU dependent (B = 0.09; midpoint 0.095) lie on the rounding boundary and are consistent with it. Table 1 r(dependent, total) = 0.75 and r(independent, total) = 0.87 are outside the identity ranges listed above. The sensitivity-analysis interaction for total events (B = 0.003, CI [0.00, 0.01], p = 0.08) is consistent with the printed CI at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the Table 1 means, SDs and correlations, the Table 2 and 3 coefficients and CIs, and the Table 4 counts. Derived values are the group sums, the identity-implied ranges and the Wald p-values.

For the Table 1 mismatch, the sum of the printed component means is 3.13 and the printed total mean is 3.22. At n = 142, the printed total mean corresponds to a total event sum of 457 (or 458), while the printed dependent and independent means correspond to sums of 169 and 275 (or 276). The component sum is therefore 444 to 445. The gap of 12 to 14 events is the size of the discrepancy in counts. If the open-ended categories were coded at values above their floor (for example 4+ coded above 4 and 5+ coded above 5), the component sums would rise, and if the total were coded differently from its parts, the gap would change. The printed values do not fix those codings, so no single counterfactual value is determined. The total mean that would reproduce from the component means on the same sample is 3.13 (444 / 142).

## Falsification Checks & Alternative Explanations

Registry comparison. The paper's stated primary outcome, externalizing problems at age 16 from a bifactor factor score of caregiver and teacher MacArthur Health and Behavior Questionnaire ratings, is not among the ClinicalTrials.gov primary outcomes by name. The registered list includes "Changes in Psychiatric Symptomatology in adolescence", measured by the Diagnostic Interview Schedule for Children-IV at 12 and 16 years. The paper does not report that measure, and its limitations say that replication with diagnostic interviews is still needed. The paper does not disclose any change to the registered outcomes. A full-text search of the cached JATS found only the identifier in Methods and the interview remark in Limitations.

Why the registry difference is not a finding. The paper describes itself as a follow-up: the formal randomized trial ended at 54 months of age, and the age-12 and age-16 assessments came later. The registered list covers the whole project, with 23 primary outcomes over many ages. One paper from such a project does not have to report every registered outcome, and it may name its own analysis outcome. The registered entry for psychiatric symptomatology at 12 and 16 years covers the same broad construct with a different instrument. The registry kernel compares outcome names by shared words, so a mismatch there is a lead that needs reading and does not settle the question. Only the current version of the record is cached, so earlier versions were not compared.

Registration timing. The record gives a study start of 2000-09 and a first submission of 2008-09-04, about eight years later. The paper gives its own start as April 2001. Registration therefore came after enrollment but before the age-12 and age-16 data used here were collected. The paper does not comment on this. It is stated here as context for readers.

Other alternatives. The Table 4 denominator for ethnicity (39 never-institutionalized children, against 44 for the other rows) is not explained in the text. The denominators reproduce the printed percentages, so this does not change the check result. The registry start date (2000-09) differs from the paper's statement that the study began in April 2001. No kernel mode tests start dates, so this is recorded here and not sealed. The Table 4 note states z-tests between groups without printed statistics. Two of these tests were recomputed by hand: 0 events (CAU 1/48 against foster 6/50, p = 0.057) and 1 event (5/48 against 12/50, p = 0.076). Both are non-significant, consistent with the note.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It covers the three Table 4 checks only, and those do not bear on the headline result. The headline regression coefficients could not be re-estimated, because no analysis file or microdata are in the cached sources. The Table 1 inconsistencies are reported but not sealed, because they depend on an unstated sample and unstated numeric codings of open-ended categories. The supplementary material was not available, so the classification of dependent and independent events and the alternative stress-generation model were not examined. This audit makes no claim about intent. Whether the change of instrument between the registry and the paper matters is a question for a domain specialist with access to the protocol and earlier registry versions.
