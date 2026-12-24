# Audit Report: Helping primary care providers recognize and respond to medication non-adherence and drug-drug interactions: A randomized-controlled clinical utility trial in a value-based care setting.

- Work ID: `clin-pmc12991271`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0344906`
- PMCID: `PMC12991271`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12991271` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12991271&retmode=xml` (SHA-256: `966a1fba71037a7b15bcb07985227223e3c7b78c04a64b13823dcaf03c5a9557`)
- `ctgov_nct05658653` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05658653` (SHA-256: `2a66b913c1d86818b1e10e907d6df33906c311e6b434160ac3b8824bc540a1d7`)

The target is a pre-post randomized trial of primary care providers caring for six simulated chronic-disease cases (heart failure and COPD). The paper reports 139 completers: 70 in the control arm and 69 in the intervention arm (Table 1, header row `N 70 69`). The randomized design is described as about 75 participants per arm, and recruitment ran from August to December 2022. The ClinicalTrials.gov record for NCT05658653 lists a study start of 2022-08-16 and a first-submission date of 2022-12-02. The paper states that the registration was posted after study commencement. The publication timeline is received 2025-05-28, accepted 2026-02-25, published 2026-03-16. Funding came from Aegis Sciences Corporation, which employs one co-author. The pre-audit scan found no retraction notice and no prior scrutiny flag.

## Audited Claims & Verbatim Quotes

The audited surface is the baseline table (Table 1), with the binary outcome rows of Tables 2 and 3 recomputed by hand. The printed N in the table header is quoted verbatim as `Control Intervention P value N 70 69`. The printed row percentages audited against that N include `Practice Setting Urban 33.8% 27.9%`, `Region Northeast 11.8% 10.3%`, `Participant in CMS Quality Program Yes 58.8% 50.0%` and `Employed by Practice 98.5% 95.6%`. The gender and age rows, quoted as `Gender Male 30.0% 26.1%` and `Age Group <40 30.0% 33.3%`, were used as sibling controls. The Methods sentence used as the methods anchor is `Summary statistics were calculated for all variables.` The headline claim, quoted from the Results, is that intervention providers were more likely to make the correct diagnosis of MNA (control 10.0% vs intervention 80.0%, p < 0.001). That claim was not recomputed as a deterministic check. It is a difference-in-differences from Table 2 and depends on an unadjusted logistic model with participant-clustered standard errors that the paper does not report in full.

## Deterministic Forensic Verification

Ten `supplement_conservation` checks (denominator_conservation, declared missing = 0) were run on Table 1 and all ten are sealed. Table 1 prints percentages only, so every count below is derived by solving the printed percentages for whole numbers.

Four checks reproduce: gender and age in both arms (`chk-1` to `chk-4`) sum exactly to 70 and 69. Six checks fail: control practice setting 23 + 40 + 5 = 68 against 70 (`chk-5`); intervention practice setting 19 + 42 + 7 = 68 against 69 (`chk-6`); control region 8 + 40 + 8 + 12 = 68 (`chk-7`); intervention region 7 + 37 + 7 + 17 = 68 (`chk-8`); control CMS participation 40 + 5 + 23 = 68 (`chk-9`); and intervention CMS participation 34 + 8 + 26 = 68 (`chk-10`). None of the printed percentages in the control rows can be produced by a whole count out of 70, and none in the intervention rows by a whole count out of 69. Between 55 and 75, 68 is the only group size that fits every value in a row, with one exception, the control West region cell described next.

The printed Table 1 p-values support 68 as the denominator actually used. An uncorrected chi-square on the 68-per-arm counts gives 0.683 for practice setting, 0.774 for region, 0.506 for CMS participation and 0.310 for employed by practice. All four equal the printed values. The same test on 70 and 69 gives the printed 0.608 for gender, 0.892 for APP and 0.293 for age.

Three single percentages also miss and are not sealed, because a percentage check needs a printed count and these counts are derived. Control West region is printed 17.7%, while 12/68 = 17.647%, which rounds to 17.6%. Employed by practice is printed 98.5% and 95.6%; no whole count out of 70 or 69 gives those values, and they equal 67/68 and 65/68.

Payer rows are not sealed: they fit no whole-number group size from 55 to 75 and the paper does not say what they are percentages of. The APP row reproduces as 50/70 and 50/69 but has no printed complement to sum.

Tables 2 and 3 were recomputed by hand and are not sealed, because their counts are not printed. Each arm contributes three cases per participant per round, which is 210 and 207. The Table 2 round-1 comparison (75/210 against 72/207) gives an uncorrected chi-square p of 0.842, as printed. The Table 3 comparisons do not reproduce the same way. Round 1 (63/210 against 76/207) gives 0.146 uncorrected, 0.177 with Yates correction and 0.148 by Fisher's exact test, against a printed 0.152. Round 2 (75/210 against 110/207) gives 0.0003, 0.0005 and 0.0004, against a printed 0.001. None of these gaps moves a result across 0.05. The Table 3 control variant B round-1 value is printed 21.2%, while the 71 cases implied by Table 2 give 15/71 = 21.13%, which rounds to 21.1%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that fits the table is item-level missing data: two control participants and one intervention participant with no recorded answer for practice setting, region, CMS participation and employment. With 68 per arm the six failing sums close and the four printed p-values reproduce. The paper does not report this. Table 1 has no note on missing answers and prints N as 70 and 69 for all rows.

The kernel has zero tolerance for partition sums, because counts are integers. The shortfall is 2 participants in the control arm and 1 in the intervention arm, in every affected block.

Difference-in-differences arithmetic, read from the printed Table 2 and Table 3 values, reproduces for the overall rows (37.6 and 10.7) and for the variant rows of Table 3 (25.8, 28.3 and -20.8). For the Table 2 variant-B row the printed 38.1 differs from the 38.0 computed from the four printed cells by 0.1. Four one-decimal values each carry up to 0.05 of rounding, so the bound on the computed difference is plus or minus 0.2. This difference is within that bound and is not a finding.

## Falsification Checks & Alternative Explanations

Missing answers. This is the most likely explanation and the audit does not rule it out. Declaring 2 control and 1 intervention participants as missing would make all six failing checks pass. Those numbers come only from the shortfall itself, so entering them as declared missing data would test nothing. The checks are sealed as findings because the paper prints N = 70 and 69 and never states a smaller denominator for these rows. The finding is an unreported denominator, not an error in the 68-person percentages.

Arm size of 68 throughout. This does not fit, because gender, age and APP reproduce at 70 and 69 and not at 68.

Categories that overlap or are incomplete. The printed percentages in each affected block total 100.0 to 100.1, so an unlisted category does not explain the gap.

Rounding. No whole count out of 70 or 69 gives the printed percentages in these rows at one decimal, so rounding does not explain them.

The denominators of 210 and 207 cases per round are derived from the printed number of cases per participant (three per round) and the arm sizes. The paper states three cases per participant per round, so the derivation is supported by the text.

## Limitations & Scope of Verdict

The verdict covers the deterministic checks listed above and nothing else. The supplementary files, including the S3 data file, were not analyzed; they could show whether answers were missing. The difference-in-differences logistic models with participant-clustered standard errors cannot be recomputed from the printed text, so the headline effect estimates are not verified here. The Table 1 p-values were matched with an uncorrected chi-square, although the paper does not name the test used for baseline comparisons. The variant-level cells in Tables 2 and 3 do not state per-cell denominators, so they could not be bound to a count. The findings concern baseline table arithmetic and do not change the Table 2 or Table 3 comparisons, which use case-level counts. The headline impact is therefore recorded as not affecting the headline finding, and the severity tier is tier 2 table arithmetic for the sealed rows.
