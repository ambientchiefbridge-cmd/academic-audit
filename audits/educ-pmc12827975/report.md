# Audit Report: Exploring the multifaceted learning benefits of video gaming among female university students in Saudi Arabia

- Work ID: `educ-pmc12827975`
- Track: `education-policy`
- DOI: `10.1038/s41598-025-32603-9`
- PMCID: `PMC12827975`
- Journal: Scientific Reports (published 2026-01-15)

## Target Work & Canonical Source Anchors

The target is an exploratory qualitative study of semi-structured interviews with female university students in Saudi Arabia about skills they attribute to video gaming. The canonical source is the PMC JATS XML, `pmc_pmc12827975`, recorded in `source_snapshot.json`. Precheck found three tables, two figures and two supplement files. The precheck reported no retraction, expression of concern, PubPeer item or prior scrutiny. It found one funding statement and no declared conflict of interest, and it found no registered trial or code repository.

The paper states that 50 students were initially involved, that 37 unique responses were analysed, and that 13 were excluded for incomplete interviews or lack of consent. Table 1 gives N = 37 for the demographic counts. Table 2 gives game habits and device and play-style counts. Table 3 gives thematic quotations. Figure 1 (thematic analysis steps) and Figure 2 (recruitment flow) were not used for any value.

Values are labelled as printed (stated in the paper), derived (recomputed by the audit from printed counts), or read from a table cell. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The Results state that 37 university students were in the sample, aged 18 to 25 in the Abstract and Table 1. The Results also state that the most common years of study were the second (27 percent) and third (21.6 percent). The device percentages are stated in the Results as 64.8 percent of participants favouring PCs, 56.7 percent using PlayStation, and 29.7 percent using iPads. The play-style sentence states that 78.3 percent preferred a combination of solo and group play, and that 5.4 percent played solo. The Methods state that the analysis was descriptive and not inferential. The verbatim passages are stored in the `source_locator` and `additional_locators` fields of `proof.json`.

## Deterministic Forensic Verification

Rows run: ten kernel checks were sealed in `proof.json`. Six are clean checks (chk-1 through chk-6) and four are arithmetic findings (chk-7 through chk-10).

Table 1 demographic counts (chk-1 to chk-4, all clean). The age counts (4, 3, 3, 6, 13, 5, 2, 1) sum to 37, and each printed percentage reproduces at N = 37 to one decimal, with the age-22 cell printed as an integer (35, derived 35.1). The university major counts (14 rows) sum to 37 and reproduce. The year-of-study counts (3, 10, 8, 7, 6, 3) sum to 37 and reproduce. The GPA counts (0, 3, 13, 10, 11) sum to 37 and reproduce. The clean result covers the count sums; the cells printed as 8.10 are treated next.

Table 1 cells printed to two decimals (chk-10, finding). Nine cells print a count of 3 with 8.10 percent: ages 19 and 20, Audiology and Balance, Information systems, Occupational therapy, Pharmacy, years 1 and 6, and GPA 2. The derived value is 3/37 = 8.108 percent, which is 8.11 at the two decimals printed. The gap of 0.008 points exceeds the half-unit of 0.005. The cells agree with 8.1 at one decimal.

Table 2 play-style counts (chk-5, clean). Solo 2, with groups 6 and both 29 sum to 37. The printed percentages 5.4 and 16.2 reproduce. The printed percentage for both, 78.3, does not reproduce (see chk-7).

Sample flow (chk-6, clean). The 37 analysed responses plus the 13 excluded participants equal the 50 initially involved. The Methods statement of 13 excluded participants and the Results statement of 13 excluded students agree.

Table 2 device percentages (chk-7, chk-8, chk-9; all three findings). Each device is a separate yes or no item for each respondent, so the GRIM test applies with items per score equal to one. The three printed percentages are not the mean of any integer count of respondents out of 37 when rounded to three decimals on the proportion scale. PC at 64.8 would need 24 of 37, which gives 0.649 rather than 0.648. PlayStation at 56.7 would need 21 of 37, which gives 0.568 rather than 0.567. Both at 78.3 would need 29 of 37, which gives 0.784 rather than 0.783. The one-decimal rounding of these counts is 64.9, 56.8 and 78.4.

Rows not sealed. The Table 2 means and standard deviations for years of play (8, SD 4.26), days per week (5, SD 2.06) and hours per day (6, SD 1.95) were not sealed. The printed means have no decimal places, so no precision can be bound to them. The Results sentence gives 1.94 for the hours standard deviation, which differs from the printed 1.95 by 0.01. That equals the combined rounding tolerance of two values printed to two decimals (0.005 each), so the kernel does not flag it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three device and play-style cells, the derived proportions are 24/37 = 64.86 percent, 21/37 = 56.76 percent and 29/37 = 78.38 percent. The one-decimal rounding of each is 64.9, 56.8 and 78.4. The printed values 64.8, 56.7 and 78.3 are lower by 0.06, 0.06 and 0.08 points. Each printed value equals the truncation of the derived proportion to one decimal. The half-unit tolerance at one decimal is 0.05 points, so each difference lies outside tolerance.

The other one-decimal percentages in Tables 1 and 2 match their counts under both rounding and truncation. The cells where the two methods differ are the three device and play-style cells above and the nine Table 1 cells printed as 8.10. All twelve are consistent with truncation, and the paper states no rounding rule. The same three values are repeated in the Results text (64.8 percent, 56.7 percent and 78.3 percent), so the error appears in both places.

The age-22 cell prints 35 rather than 35.1. This is an integer rounding that lies inside the tolerance for integer printing, so it is not a finding. The Nintendo Switch count prints 8 rather than 8.1, which is also within integer tolerance.

## Falsification Checks & Alternative Explanations

For each finding the benign alternatives were rerun. The first alternative is that the denominator is not 37. No denominator other than 37 reproduces all three printed values, and the paper's other percentages use 37. The second alternative is that the items are not binary. The device item lists devices a respondent uses, so each device is a yes or no item and items per score is one. The third alternative is a rounding convention other than half-up. A truncation convention would explain all twelve cells and is compatible with every other cell, so it is the most likely source of the differences. The paper states no such convention. None of these alternatives appears in the list of non-findings, so the four checks remain sealed, at the minor-rounding severity tier.

The sample-flow statements (50 initially, 37 analysed, 13 excluded) reconcile without any excluded participants being unaccounted for. This is recorded as a pass.

The qualitative claims in Table 3 and the narrative about skills are not tested. Quotation attribution by participant code (for example P1 and P26) cannot be checked against the transcripts, which are not in the source snapshot. The Abstract statement that 67 percent of the Saudi population engages in gaming is an external figure with no data in the bundle, so it was not tested.

No neutral-language concern was identified in the report. The findings concern rounding and not the substance of the qualitative results.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the sample-flow sentences, and the descriptive percentages in Results. It does not cover the qualitative themes, the quotations, the interview guide, or the supplementary Table S1, which was not in the source snapshot. The verdict does not evaluate the study's conclusions about transferable skills, which the paper itself describes as exploratory.

The findings are percentage truncations in three cells of Table 2, the matching Results sentences, and nine cells of Table 1. They do not change any count or the sample size. The headline impact is recorded as does not affect the headline finding, because the paper's stated aim is qualitative, and the percentages are descriptive context.

Every derived number in this report is a recomputation from printed counts. The denominator of 37 is printed in Table 1 and in the Results sentence. The audit has not seen the interview transcripts, the coding frame or the supplementary material, so it cannot confirm how the participant counts or quotations were coded.
