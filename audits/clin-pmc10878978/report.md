# Audit Report: Lymph-node-targeted, mKRAS-specific amphiphile vaccine in pancreatic and colorectal cancer: the phase 1 AMPLIFY-201 trial.

- Work ID: `clin-pmc10878978`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02760-3`
- PMCID: `PMC10878978`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10878978` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10878978&retmode=xml` (SHA-256: `1a101d48abf48f6c2d6b0db734fdcfa29fc7989efc3766d4dd9b069337a045d2`)
- `ctgov_nct04853017` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04853017` (SHA-256: `bc16da026f2d8522ec7d306e8cf463dc2ba4ef45a0c215a04898bc1d71ede6fe`)
- `ctgov_nct05726864` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05726864` (SHA-256: `416c0d72e49c599d23008b3ec57db4509e3176f715607271cdfed8aacef8bdf1`)

The audited paper reports a phase 1 multi-cohort trial of the ELI-002 2P vaccine in 25 patients with minimal residual disease after locoregional treatment of pancreatic or colorectal cancer. The dose cohorts contain 3, 6, 5, 5 and 6 patients, as printed in the column headers of Table 1. The data cutoff is printed as 6 September 2023. The JATS full text is the primary source for every quotation used. The two registry records are pinned in the source snapshot, but no sealed check compares them with the paper.

## Audited Claims & Verbatim Quotes

The audit covers the printed counts and printed percentages in five categorical blocks of Table 1 (female sex, race, ECOG performance status, initial diagnosis and disease stage at screening), plus the Results sentence that splits the 25 patients into above-median and below-median T cell responders. Each sealed check is anchored to its JATS table (`.//table-wrap[@id='Tab1']`) or to its Results section (`.//sec[@id='Sec2']`) through `desk.py quote`, and the verified locator is stored in `proof.json`.

The anchored labels are "Female sex, n (%)", "Race, n (%)", "ECOG PS, n (%)", "Initial diagnosis, n (%)" and "Disease stage at screening" in Table 1, and "n = 13/25, 52%" in the Results text. The methods quote attached to every sealed check is the Statistical analysis sentence stating that categorical variables were summarized using frequency counts and percentages.

The Results sentence prints the above-median group as n = 13/25 (52%) and the below-median group as n = 12/25 (48%). The two group sizes sum to the printed total of 25.

## Deterministic Forensic Verification

Kernel runs: 11. Sealed checks: 6 (`chk-1` to `chk-6`). Each sealed check uses the `contingency` kernel with the printed counts, the printed row totals or cohort sizes, the printed column totals and every printed percentage attached to those counts. All six returned REPRODUCED_CLEAN with no anomalies.

- chk-1, female sex: five cohort rows with female and derived male counts. Column totals are 15 (printed Overall) and 10 (the male denominator printed in the text as 8/10). Six percentages reproduce.
- chk-2, race: Asian, White and Not reported columns. Twelve percentages reproduce.
- chk-3, ECOG performance status 0 and 1. Eleven percentages reproduce.
- chk-4, initial diagnosis PDAC and CRC. Ten percentages reproduce.
- chk-5, disease stage I to II and III to IVa. Twelve percentages reproduce.
- chk-6, above-median and below-median split. Two percentages reproduce (52 and 48).

Kernel runs reported but not sealed, all clean: the three yes-only Table 1 rows (systemic therapy, surgery and radiation therapy); the biomarker reduction split (above-median 13 of 13 at 100%, below-median 8 of 12 at 66.7%, total 21 of 25 at 84%); and the biomarker clearance split (above-median 6 of 13 at 46%, below-median 0 of 12, total 6 of 25 at 24%). The two biomarker splits are subgroup counts taken from Results text and are kept outside the sealed set as conservation checks of counts.

Sibling rule. Every categorical partition in Table 1 was run: sex, race, ECOG, diagnosis and stage. No sibling failed. The yes-only rows also reconcile with the cohort sizes.

Derived versus printed values. The percentages, counts and column totals of Table 1 are printed. The male counts per cohort (1, 1, 1, 2 and 5) are derived as cohort size minus female count. The male total of 10 is derived as 25 minus 15 and matches the printed text denominator 8/10. No value was read from a figure image.

Near-threshold rows. The largest absolute gap between an exact percentage and its printed value is 0.033 points, in a one-decimal row. The kernel flags a one-decimal row only above 0.1 point (twice the half-unit of 0.05), and an integer row only above 1.0 point. No sealed row sits at either level.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is whether each printed count, its printed denominator and its printed percentage agree after rounding. For the denominators in these tables (3 to 25), one unit change in a count moves the percentage by at least 4.0 points, the value at denominator 25. A single-count error would therefore produce a mismatch far above the 0.1-point flag level, and none appears in the sealed rows.

Rounding bounds. Each sealed percentage is compared with the interval of exact values that round to the printed figure. The exact value falls inside that interval in every sealed row. For example, 2 of 3 is 66.67 percent, printed as 66.7, and sits 0.03 points from the printed value. The bounds are computed from the printed counts and printed denominators, not asserted.

Sensitivity to the printed decimals. Rows printed with one decimal are flagged only when the derived and printed values differ by more than 0.1 point. Rows printed as whole numbers are flagged only above 1.0 point. Under these thresholds the sealed set has no flags.

Counterfactual for an unprinted denominator. Results gives 59 percent for patients with both CD4+ and CD8+ responses, but prints no denominator. Against 21 responders the nearest counts give 57.1 percent (12 of 21) and 61.9 percent (13 of 21). Against 25 patients they give 56.0 percent (14 of 25) and 60.0 percent (15 of 25). A value of 59 percent reproduces only for a denominator of 22 (13 of 22 gives 59.1) or 17 (10 of 17 gives 58.8). The printed text does not state which denominator applies, so no count is implied.

## Falsification Checks & Alternative Explanations

Benign alternatives tested on the sealed rows. First, a cohort denominator other than the printed cohort size, for example after excluding patients with missing ECOG status. No exclusion is printed, and each printed percentage reproduces only with the printed cohort size. Second, a missing-race explanation for the Not reported column. That category is printed, so the race partition is complete. Third, an independent printed male count. None is printed, so the male column is derived and labeled as such.

Discrepancies recorded for the reviewer and kept out of the sealed checks. Each lacks a printed denominator, a printed test statistic or a population statement that the kernel can recompute.

1. The 59 percent figure for CD4+ and CD8+ responses in the Immunogenicity paragraph has no printed denominator. The alternatives are given in the counterfactual section.
2. The biomarker-trajectory paragraph for Extended Data Fig. 2 gives 6 of 15 with transient response and 9 of 15 with ongoing response, which together describe 15 patients with reduction. It adds two patients with rise-then-reduction, for 17. The same section reports 21 patients with any decline. The paragraph does not state its population, and four responders are not accounted for within it.
3. The biomarker-assay denominators are 13 for ctDNA (12 of 13 at 92 percent) and 12 for CEA or CA19-9 (9 of 12 at 75 percent). The Results and Methods text states that a tumor-informed ctDNA assay followed 21 patients and a serum-based ctDNA assay followed four, which together would cover all 25. The rule that assigns each patient to one primary marker is not printed.
4. The survival P values are printed as P = 0.0167 for hazard ratio 0.14 (95% CI 0.03 to 0.63) and P = 0.076 for hazard ratio 0.22 (95% CI 0.038 to 1.27). Methods names the log-rank test. A normal approximation on the log scale from the printed intervals gives two-sided values of 0.0114 and 0.0908. The paper does not state how its intervals were computed, and no kernel check reproduces a log-rank P from a Cox interval.
5. Results prints the median overall survival and the median recurrence-free survival both as 16.33 months. The recurrence-free survival figure legend (Fig. 4c) describes the values as mean plus or minus standard deviation.
6. The Mann-Whitney P of 0.0014 for the biomarker split has no printed test statistic, so it cannot be recomputed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the internal arithmetic of the sealed Table 1 blocks and the printed median split. It does not cover medians, ranges, BMI, age or biomarker values, which require individual-level records that the paper does not provide. The Mann-Whitney and log-rank P values could not be recomputed. The Extended Data tables were not present as table rows in the JATS XML and were not checked. The supplementary files and the registry records were not used in any sealed check. The biomarker and immunogenicity percentages appear mostly in text and figures without printed denominators, so they were checked only where a count and denominator are both printed. This audit makes no statement about the trial's efficacy or safety conclusions. It tests printed arithmetic only, and the neutral description of each discrepancy above is limited to the printed values.
