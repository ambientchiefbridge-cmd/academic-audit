# Audit Report: Exposome-phenome associations atlas (clin-pmc13099396)

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

This audit examines "An atlas of exposome-phenome associations in health and disease risk" by Chirag J. Patel, John P. A. Ioannidis, and Arjun K. Manrai, published in Nature Medicine on 2026-03-18 (DOI 10.1038/s41591-026-04266-0, PMCID PMC13099396, ISSN 1078-8956; received 2025-06-02, accepted 2026-02-05). The primary source is PubMed Central JATS XML (`pmc_pmc13099396`, SHA-256 `fc5d278a8f4d0d3752e0ac209fee365e92e895b08c9600383fddfe70e626641c`, retrieved 2026-12-10T04:36:22Z), paired with OpenAlex JSON snapshots.

In the cross-audit graph (priority score 49.36), this work links via John P. A. Ioannidis (`same_author`) to previously audited works `nutr-pmc2707010` and `nutr-pmc2714672`, both of which carried confirmed contingency findings.

## Audited Claims & Verbatim Quotes

We audited four prose-reported count-to-percentage pairs across Results alongside bibliographic anchors:
- Sign switching (`/pmc-articleset/article/body/sec[2]/sec[6]/p[2]`): "Of the significant findings, 932 out of 5,194 (15% of total significant Bonferroni-identified pairs) exhibited a switch of coefficient sign between the univariate model (a model with no demographic or social factor adjustment) and the adjusted model."
- Atlas totals (`/pmc-articleset/article/body/sec[2]/sec[1]/p[3]`): "5,674 (5% of 123,774)" passed Bonferroni correction, and "15,386 (12%)" exceeded the 5% FDR threshold.
- Multi-wave replication (`/pmc-articleset/article/body/sec[2]/sec[2]/p[1]` and `p[2]`): "Of the 5,674 associations that were Bonferroni significant, the replication rate was 41% (n = 2,321)" and "the replication rate among 1,211 associations estimated in ten different cohort samples was 13% (n = 161/1,211)."

## Deterministic Forensic Verification

One quantitative proportion failed deterministic verification while five control checks reproduced cleanly:
- `c1_sign_switch_percentage_impossibility`: Exact division gives `932 / 5,194 = 17.9438%`, rounding to `18%`, not `15%`. The 2.94 percentage-point gap is nearly six times the integer-rounding bound (`0.5%`).
- `c2_bonferroni_rate_control`: Both `5,674 / 123,774 = 4.584%` (reported `5%`) and `15,386 / 123,774 = 12.431%` (reported `12%`) match standard rounding.
- `c3_bonferroni_replication_control` and `c4_ten_wave_replication_control`: `2,321 / 5,674 = 40.906%` (reported `41%`) and `161 / 1,211 = 13.295%` (reported `13%`) match standard rounding.
- `c5_ref1_citation_forensics` and `c6_ref2_citation_forensics`: Both citations matched OpenAlex metadata with title Jaccard 1.00, matching zero mismatches across all 38 screened DOI references.

## Counterfactual Mechanism & Sensitivity Analysis

Alternative denominators do not resolve the discrepancy. Even against all 5,674 Bonferroni-significant pairs from Section 2.1, `932 / 5,674 = 16.426%` rounds to `16%`, still 1.43 percentage points above `15%`. Obtaining `15%` (`14.5%` to `15.5%`) from 932 switches requires a denominator of 6,013 to 6,427, whereas 15% of 5,194 requires 754 to 805 switches (127 to 178 pairs below 932).

## Falsification Checks & Alternative Explanations

NHANES survey weights cannot explain the discrepancy: weights apply to individual participants inside each regression, whereas 932 and 5,194 are unweighted counts of exposure-phenotype model pairs. All other reported ratios (`867 / 108,388 = 0.80%`, `29 / 125 = 23.2%`, and the controls above) follow exact rounding, ruling out an alternate rounding rule. A stale percentage retained from an earlier pipeline count is a plausible editorial cause, but `932 / 5,194` and `15%` remain arithmetically incompatible.

## Limitations & Scope of Verdict

This confirmed finding is strictly arithmetic and limited to one misreported percentage in Section 2.6. It does not evaluate the underlying NHANES regression pipeline, whose R package and figshare summary tables were not re-executed here.

License and provenance: Audit report released under CC0-1.0, verification code under Apache-2.0, generated within antigravity-batch50.
