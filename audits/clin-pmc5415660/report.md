# Forensic Audit Report: clin-pmc5415660

Verdict: `FINDING_CONFIRMED` (`REGRESSION_CI_STAT_IMPOSSIBILITY`)

## Target Work & Canonical Source Anchors

Target article: Sherif M. Badawy and Lisa M. Kuhns, "Texting and Mobile Phone App Interventions for Improving Adherence to Preventive Behavior in Adolescents: A Systematic Review," published in JMIR mHealth and uHealth on 2017-04-19 (received 2016-10-17, accepted 2017-03-05, turnaround 139 days). DOI: `10.2196/mhealth.6837`. PMCID: `PMC5415660`. Handling editor listed in JATS `<contrib contrib-type="editor">`: Gunther Eysenbach (`/pmc-articleset/article/front/article-meta/contrib-group[1]/contrib`). Both authors list affiliations at Ann & Robert H. Lurie Children's Hospital of Chicago and Northwestern University Feinberg School of Medicine, with Sherif M. Badawy also listing Zagazig University Faculty of Medicine.

Canonical source pinned in `source_snapshot.json`:
- `pmc_pmc5415660`: NCBI PMC E-utilities JATS XML (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5415660&retmode=xml`), 167,134 bytes, SHA-256 `1788cfa15ad0cb8070e4581fbeebc8e7077feabbc706f1f112a4d651b07c6d29`, retrieved 2026-12-24 10:24:46 CST (`2026-12-24T16:24:46Z`).

Europe PMC metadata reports `isOpenAccess: Y` and `commentCorrectionList: null`, indicating no published erratum or correction record linked to `PMC5415660`. Priority profiling flagged a `same_funder` link (`NCATS NIH HHS`) to an earlier confirmed audit (`clin-pmc7808620`, Vidoni et al., 2021, PLOS One, `10.1371/journal.pone.0244893`, NCT02000583). That earlier audit reported trial-level contingency, ratio/subgroup, endpoint divergence, supplement conservation, and subset dependence findings (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`, `REGISTERED_ENDPOINT_DIVERGENCE`, `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`, and `UNDECLARED_SUBSET_DEPENDENCE`). The present discrepancy class (`REGRESSION_CI_STAT_IMPOSSIBILITY`) is distinct, with zero shared authors, institutions, or handling editors between the two works. Two unclaimed catalog records (`clin-pmc12821300` and `nutr-pmc13604972`) share co-author Lisa M. Kuhns.

## Audited Claims & Verbatim Quotes

Table 2 summarizes standardized mean differences (Cohen's d) and 95% confidence intervals across 18 of 19 included studies (64 reported tuples). Three consecutive rows report outcomes from Trent et al. [39] (`PMC4478161`, DepoText pilot trial):

- Table 2 row 12 (`/pmc-articleset/article/body/sec[3]/sec[6]/table-wrap/table/tbody/tr[12]/td[3]`): `0.29 (–0.19 to 0.77)` (Depo-Provera on-time visit attendance: cycle 1).
- Table 2 row 13 (`/pmc-articleset/article/body/sec[3]/sec[6]/table-wrap/table/tbody/tr[13]/td[3]`): `0.77 (–0.35 to 0.69)` (Depo-Provera on-time visit attendance: cycle 2).
- Table 2 row 14 (`/pmc-articleset/article/body/sec[3]/sec[6]/table-wrap/table/tbody/tr[14]/td[3]`): `0.01 (–0.57 to 0.60)` (Depo-Provera on-time visit attendance: cycle 3).

The same cycle 2 tuple appears verbatim in the Results prose paragraph (`/pmc-articleset/article/body/sec[3]/sec[6]/sec[2]/p`):

> Similarly, Trent et al found that on-time Depo-Provera (injectable contraceptive) completion rate was not significantly different between text intervention and control groups over 12-month study period in those who completed cycle 1 (d=0.29; 95% CI –0.19 to 0.77), cycle 2 (d=0.77; 95% CI –0.35 to 0.69), or cycle 3 (d=0.01; 95% CI –0.57 to 0.60) [39].

Methods data synthesis quote (`/pmc-articleset/article/body/sec[2]/sec[3]/p`):

> Standardized mean differences (SMD) with 95% CIs were calculated [...] to evaluate the efficacy of texting or mobile phone–based apps in improving adherence to preventive behavior and related outcomes [34]. (Full verbatim clause, using means and standard deviations, pre- and postvalues, or frequencies of outcomes, is preserved in `proof.json`.)

Table 2 footnote a (`/pmc-articleset/article/body/sec[3]/sec[6]/table-wrap/table-wrap-foot/fn[1]`):

> aPositive effect size value means improvement in a study outcome, while a negative one means worsening outcome.

## Deterministic Forensic Verification

All 64 effect-size tuples in Table 2 were screened programmatically for point-estimate containment inside their reported 95% confidence interval and midpoint symmetry. Sixty-three of 64 tuples lie within 0.005 of their interval midpoint, consistent with two-decimal rounding. One tuple fails containment in both Table 2 and the Results prose and was verified through `tools/forensics/regression_consistency.py`:

| Check ID | Location | Reported d | 95% CI | Midpoint | Gap (d - midpoint) | Kernel verdict |
| --- | --- | --- | --- | --- | --- | --- |
| `chk_trent_cycle2_table2_ci` | Table 2 row 13 | 0.77 | -0.35 to 0.69 | 0.170 | +0.600 | `REGRESSION_CI_STAT_IMPOSSIBILITY` |
| `chk_trent_cycle2_prose_ci` | Results prose | 0.77 | -0.35 to 0.69 | 0.170 | +0.600 | `REGRESSION_CI_STAT_IMPOSSIBILITY` |
| `chk_trent_cycle1_ci_control` | Table 2 row 12 | 0.29 | -0.19 to 0.77 | 0.290 | 0.000 | `REPRODUCED_CLEAN` |
| `chk_trent_cycle3_ci_control` | Table 2 row 14 | 0.01 | -0.57 to 0.60 | 0.015 | -0.005 | `REPRODUCED_CLEAN` |

![Trent et al. Table 2 CI containment diagram](diagrams/mechanism.svg)

No valid symmetric or Wald-type confidence interval around a standardized mean difference can exclude its own point estimate. Here, `0.77` exceeds the upper 95% CI bound `0.69` by `0.08` and exceeds the interval midpoint `0.170` by `0.600`.

Secondary intra-article checks also passed or documented minor transcription discrepancies:
- Table 1 sample sizes sum to 4,408 participants (min 26, max 999, median 78, mean 232), matching the text summary. Twelve studies enrolled fewer than 100 participants and 7 enrolled 100 or more. However, the bracketed citation list for the 7 studies with n >= 100 cites `[35,37,39,42,44,52,53]`, substituting Sachse et al. [52] (n = 26) for Haug et al. [45] (n = 755).
- Zero mismatches were found across all Table 1 retention percentages relative to stated group denominators (tolerance 0.51 percentage points).
- Table 2 repeats the Narring et al. [35] row "Attendance to mental health clinic | 0.32 (-0.21 to 0.85)" twice consecutively (rows 4 and 5).
- For Direito et al. [51] (`PMC4642788`), Table 2 prints negative SMDs (`-0.238 (-0.9 to 0.43)` and `-0.14 (-0.81 to 0.54)`), whereas the Results prose prints positive SMDs (`d=0.24; 95% CI -0.43 to 0.9` and `d=0.14, 95% CI -0.5 to 0.81`). Recomputing Cohen's d from Direito et al.'s published 8-week means and SDs (560.06 [139.27] vs. 600.17 [191.38] seconds, n = 17 vs. 18; 576.75 [147.91] vs. 600.17 [191.38] seconds, n = 16 vs. 18) yields `-0.2385 (-0.9038 to 0.4267)` and `-0.1359 (-0.8101 to 0.5383)`. Because lower run time indicates improvement, Table 2 retained the raw subtraction sign despite footnote a defining positive values as improvement, while the prose flipped the sign and shortened `-0.54` to `-0.5`.

## Counterfactual Mechanism & Sensitivity Analysis

Comparison with the primary study cited as reference 39 (Trent et al., 2015, Journal of Adolescent Health, `10.1016/j.jadohealth.2015.03.008`, `PMC4478161`) explains both the magnitude and the likely typographical origin of `0.77`. Trent et al. report on-time Depo-Provera attendance of 68% versus 56% at cycle 1, 68% versus 62% at cycle 2, and 73% versus 72% at cycle 3. Applying the Cox log-odds conversion (`d = ln(OR) * sqrt(3) / pi`) produces:
- Cycle 1 (n = 44 vs. 43; counts 30/14 vs. 24/19): `d = 0.291` (95% CI `-0.191` to `0.774`), matching Table 2 (`0.29`, `-0.19` to `0.77`).
- Cycle 2 (n = 38 vs. 39; counts 26/12 vs. 24/15): `d = 0.167` (95% CI `-0.351` to `0.686`), matching the published interval (`-0.35` to `0.69`) and midpoint `0.17` rather than `0.77`.
- Cycle 3 (n = 33 vs. 36; counts 24/9 vs. 26/10): `d = 0.014` (95% CI `-0.569` to `0.597`), matching Table 2 (`0.01`, `-0.57` to `0.60`).

Because `0.77` is both a single-digit visual substitution for `0.17` and identical to the upper CI bound of cycle 1 on the preceding line (`0.77`), the discrepancy reflects a transcription error from `0.17` to `0.77` rather than a skewed transformation or alternative effect-size estimator.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested before confirming the discrepancy:
1. Asymmetric transformed interval: Standard Cohen's d / Cox log-odds 95% CIs are symmetric around the point estimate; even exact noncentral-t intervals always strictly contain the sample point estimate.
2. HTML/XML parsing error: Raw JATS XML bytes around row 13 read `<td rowspan="1" colspan="1">0.77 (–0.35 to 0.69)</td>`, and the Results prose paragraph repeats `cycle 2 (d=0.77; 95% CI –0.35 to 0.69)`.
3. Table footnote caveat or erratum: All eight Table 2 footnotes were checked; none qualify cycle 2 as adjusted or non-symmetric. Europe PMC returns `commentCorrectionList: null`.
4. Undisclosed funding check: Europe PMC `grantsList` links two federal awards to `PMC5415660` (`AHRQ HHS` `K12 HS023011` and `NCATS NIH HHS` `UL1 TR001422`), whereas the article `<ack>` states "There are no sources of funding to disclose." Neither award is an industry funder, so no `UNDISCLOSED_FUNDING_OR_COI` verdict applies. This record notes the metadata mismatch as factual context only.

## Limitations & Scope of Verdict

This audit examines the JATS full-text XML, Table 1 retention rates, Table 2 effect-size tuples, key citation counts, and Europe PMC grant/correction metadata. It does not inspect supplementary Multimedia Appendices 1 to 6, reproduce Figure 1 PRISMA screening counts from raw search exports, or recompute all 16 remaining primary studies outside Trent et al. [39] and Direito et al. [51]. Because the cycle 2 error leaves the authors' qualitative conclusion unchanged (the CI crosses zero and the prose describes the difference as not statistically significant), this finding represents a localized transcription and proof-checking discrepancy rather than a direction-reversing error. No claim is made regarding author intent.

## License & AI-Assistance Disclosure

Audit records, structured witness files (`proof.json`, `source_snapshot.json`, `manifest.json`), `report.md`, and `diagrams/mechanism.svg` are dedicated to the public domain under `CC0-1.0`. Verification and reproduction scripts in this repository are licensed under `Apache-2.0`. This audit was produced with AI assistance using model identifier `antigravity-hourly` (GitHub account `ambientchiefbridge-cmd`), executing deterministic checks in `tools/forensics/regression_consistency.py` and `tools/verify_audit.py`. All numeric assertions and verbatim quotes were verified programmatically against the SHA-256-pinned canonical JATS XML.
