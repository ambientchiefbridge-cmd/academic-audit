# Audit Report: Drug Use After Emergency Department-Initiated Injectable Buprenorphine: A Secondary Analysis of the ED-INNOVATION Ancillary Safety and Feasibility Trial.

- Work ID: `clin-pmc12937049`
- Track: `clinical-trials`
- DOI: `10.1111/acem.70191`
- PMCID: `PMC12937049`
- Journal: Academic Emergency Medicine (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc12937049` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12937049&retmode=xml` (SHA-256: `1ad72bc967e74be66dd5e54906a0b9752e8221233a97346938431eb11737a1b5`)
- `ctgov_nct03658642` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03658642` (SHA-256: `80bd97d34ee9e3d4c64d5584febd5d5b1458bce8972e3db70259f76b7840df5d`)

The target is a secondary analysis of a nonrandomized, single-arm ancillary safety and feasibility study. A total of 100 adults with opioid use disorder received one 24 mg subcutaneous injection of extended-release buprenorphine (CAM2038) in four urban emergency departments. Daily text-message surveys and urine drug screens (UDS) were used to describe drug use over the following seven days. The audit used the PMC JATS full text as the canonical source. The ClinicalTrials.gov record NCT03658642 in the cache was not compared with the publication in this audit. Supplementary Table S1 and the supplementary figures were not downloaded, and the figure images were not read.

## Audited Claims & Verbatim Quotes

The audit tested the printed claims below. Each quote is taken from the cached JATS text.

1. Table 1 (population characteristics) prints percentages without counts for a population of N = 100, including race ("Other/unknown/refused 9%"), insurance ("Missing/Other 1%") and route of opioid use ("Other/NA/Unknown 2%").
2. Table 2 (concordance between self-report and UDS) prints true positive, false positive, true negative and false negative counts, each with a percentage and its group size. The methamphetamine baseline row reads "77% (26/34) 3% (2/66) 97% (64/66) 23% (8/34)".
3. Results 3.4 repeats the methamphetamine baseline values and states that sensitivities "varied between 0% and 99%" and that specificity was "above 90% for all drugs except cannabis at both baseline and day 7".
4. Results 3.2 and the Abstract state that "98%" of participants reported at least one opioid-free day and "63%" reported no opioid use across all 7 days, with the counts "(98%, 79/81)" and "63% (51/81)".

## Deterministic Forensic Verification

Three checks were sealed: one finding and two clean results. The concordance check covers the eight Table 2 rows that reproduce, with 32 printed percentages. The methamphetamine baseline row is sealed as a separate failing check with four printed percentages. The third check covers the route-of-opioid-use block of Table 1, which prints percentages without counts at N = 100. That block sums to 100 and is recorded as a count-only sum, not a substantive check.

The concordance rows reproduce from their printed counts at whole-number precision. Examples are cannabis baseline 34 / 43 = 79.07% (printed 79%) and cocaine baseline 27 / 38 = 71.05% (printed 71%). Each baseline row sums to 100 participants (for example, cannabis 34 + 3 + 54 + 9 = 100), and each day 7 row sums to 61, as Table 2 implies.

The methamphetamine baseline row fails at whole-number precision. Recomputed, 26 / 34 = 76.47% (printed 77%) and 8 / 34 = 23.53% (printed 23%). The printed 3% (2 / 66 = 3.03%) and 97% (64 / 66 = 96.97%) reproduce. The sealed check is recorded as CONTINGENCY_MARGIN_IMPOSSIBILITY, with headline impact not affecting the headline and tier 3 (rounding) severity.

Sensitivity and specificity intervals were compared by hand with a Clopper-Pearson calculation from the printed counts. The printed intervals reproduce at whole-number precision for the rows checked. For the methamphetamine baseline row, 26 / 34 gives 58.8% to 89.3%, which prints as 59% to 89%, as the paper does. No kernel mode checks a single-rate exact interval, so these intervals are reported as untested by the kernel.

Items the audit did not seal, with the reason:
- Table 1, race and insurance. The race percentages (1, 35, 1, 51 and 9) sum to 97 and the insurance percentages (6, 79, 13 and 1) sum to 99, on N = 100. The paper does not state that every participant answered, does not print a block total, and only says that missing data were not imputed. Unanswered items could explain the shortfall, so it is not sealed.
- Abstract and Results 3.2, the opioid-free-day percentages. The printed 98% (79 / 81) and 63% (51 / 81) reproduce on the 81 participants who completed at least one daily survey, which is the denominator the Results sentence states. The Methods describe a rule of at least four of seven surveys (79 participants) for the pattern analysis. This is a difference in wording between sections and not an arithmetic failure.
- Results 3.4, "varied between 0% and 99%". The printed sensitivities in Table 2 range from 0% to 79%. The 99% in Table 2 is a specificity. No kernel mode tests a stated range.
- Results 3.4, "above 90% for all drugs except cannabis". The printed cannabis specificities are 95% at baseline and 94% on day 7, both above 90%. No kernel mode tests a stated threshold.
- Results 3.2, "significant" reductions in opioid and polydrug use. The paper prints no test statistic, p value or model estimate for these comparisons, and the figure images were not read, so the statement is untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the concordance cells. Sensitivity is the true-positive share of UDS-positive participants, and specificity is the true-negative share of UDS-negative participants. In the methamphetamine baseline row, the UDS-positive group has 34 participants, and the printed 77% would require 26.2 of them, which is not a whole number. The nearest whole count gives 76.5%.

Three alternatives were tested for that row. Truncation gives 76% and 23%. Half-even rounding gives 76% and 24%. A group of 35 with counts 27 and 8 gives 77.1% and 22.9%, but those counts sum to 35, while the row's printed counts sum to 100 with groups of 34 and 66. No alternative reproduces all printed values, so the row remains a discrepancy.

For the Table 1 race and insurance blocks, the alternative is that some participants did not answer. The paper does not rule this out, so neither block is sealed.

## Falsification Checks & Alternative Explanations

The Methods state that concordance was tested with McNemar's test and that Clopper-Pearson intervals were used, and that missing data were not imputed. The sealed finding does not depend on imputation: it is a difference between printed percentages and the printed counts and group sizes beside them.

The one-participant difference between the 62 day 7 screens in the Results and the 61 implied by each day 7 row of Table 2 is explained by the Methods rule that concordance analyses included only participants who self-reported within 3 days of the screen. It is therefore listed as explained and not as a finding.

The printed text claims about sensitivity range and cannabis specificity are not explained by any analysis rule stated in the paper. They are listed above without a verdict because no kernel mode compares a stated range or threshold with printed values.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the cached JATS file. The supplementary Table S1, the supplementary figures and the two figure images were not downloaded or read, so the daily-survey items and the figure-based drug-use results are outside this audit. Individual-level records were not available, so model estimates for the generalized estimating equation analyses could not be recomputed. The ClinicalTrials.gov record and the parent trial publication were not compared with this secondary analysis.

Rows run: 9 Table 2 concordance rows (one with no baseline opioid row), 4 Table 1 demographic blocks, and 2 text-level claims. Checks sealed: 3 (2 REPRODUCED_CLEAN, 1 finding). The finding does not affect the headline and has tier 3 (rounding) severity. Items listed without a verdict: the race and insurance blocks, two text-level range and threshold statements, and the significance claims.
