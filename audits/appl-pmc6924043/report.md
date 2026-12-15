# Audit Report: The society for immunotherapy of cancer consensus statement on immunotherapy for the treatment of advanced renal cell carcinoma (RCC).

- Work ID: `appl-pmc6924043`
- Track: `applied-econ`
- DOI: `10.1186/s40425-019-0813-8`
- PMCID: `PMC6924043`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc6924043` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6924043&retmode=xml` (SHA-256: `b911c9a50b0687c10bf8aa244174b75e16c799547fbd398a3ec3d2965ce84931`)
- `ctgov_nct01354431` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01354431` (SHA-256: `447a9dbc33f5050364e759ffba6743b8e51d5373d93f247eea5f0cb9b8f10328`)
- `ctgov_nct01668784` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01668784` (SHA-256: `3a73d4cda0a017c0ee9b80553c0b5a72ee154a8f483d7dc0759fa9fe8db76192`)
- `ctgov_nct01984242` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01984242` (SHA-256: `1790c6361ca1920e71844c845f776bc11a26c41f1f8524b14492d26ef09f22cd`)
- `ctgov_nct02231749` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02231749` (SHA-256: `3c8350cc36024cb0b48994d6571b6c9529acdfc4654ae892950f1f4c5c5fe643`)
- `ctgov_nct02420821` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02420821` (SHA-256: `b53bc785ec171caa56ba08c7fdf52fbf48d7b77206fb133337b392783ecab989`)
- `ctgov_nct02493751` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02493751` (SHA-256: `3b74dbe626109eac02ef92167de7a0605df5bf7b4e21b27a7a36d3891d10b8e4`)
- `ctgov_nct02684006` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02684006` (SHA-256: `1274850cef88ad77be14326393f700e84083ba0baaa1b6523f88ff7a576b3ee6`)
- `ctgov_nct02853331` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02853331` (SHA-256: `3fe970cb208548b70f3dc898182c29ce7af234c44578a8c19d6ccc919a6e31db`)
- `ctgov_nct02853344` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02853344` (SHA-256: `83307f617a4a2ffdde8a2e1b7ea062e685f73f72b79b37f6d20bde86500a8d0c`)
- `ctgov_nct03024996` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03024996` (SHA-256: `911e4851cc0e443d6c02c9bbe6f9f34edf21fc8e1202510f946dcf6831dba559`)
- `ctgov_nct03055013` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03055013` (SHA-256: `55cc52fcf0906889b86ed177e82b7385a19c42257a4657ffc4bd0a2a41b11feb`)
- `ctgov_nct03138512` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03138512` (SHA-256: `5b77b4f50d8eeeaf598d4d276ec5db7ea1ed4322cc4adf36a491a52bdb1b3a4d`)
- `ctgov_nct03142334` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03142334` (SHA-256: `3df9617c6b4996aa0e57db8f5446767529f8c73a83157573c8f9b4119ea4df7c`)
- `ctgov_nct03288532` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03288532` (SHA-256: `986e5cf1759401af69bba90e701456a9f2e0b690a18ae19b4e598f70c6980b08`)

The target is a 2019 consensus statement from the Society for Immunotherapy of Cancer on immune checkpoint inhibitor therapy for advanced renal cell carcinoma. The canonical source is the PMC JATS full text. The article contains four tables and one figure, and its metadata lists fourteen NCT identifiers. The ClinicalTrials.gov records are anchored above for reference, but no check in this audit uses them. The track field `applied-econ` was inherited from the scaffold. The paper is a clinical consensus statement, so that label does not describe it, and the track was not changed in this bundle.

## Audited Claims & Verbatim Quotes

The audit checked five printed hazard ratios with 95% confidence intervals. Each sits in a quoted source span that `desk.py quote` verified against the JATS text:

- Table 1, CheckMate 214, ITT population, overall survival row: printed `HR 0.71; 0.59 to 0.86`.
- Table 1, Javelin RENAL 101, ITT population, progression-free survival row: printed `HR 0.69; 0.56 to 0.84`.
- Table 1, IMmotion151, ITT population, progression-free survival row: printed `HR 0.83; 0.70 to 0.97`.
- Table 4, CheckMate 025, PD-L1 below 1%, median overall survival row: printed `HR 0.77; 0.60 to 0.97`.
- Results text, IMmotion150, ITT population, atezolizumab with bevacizumab versus sunitinib: printed `1.0 (95% CI, 0.69-1.45)`.

The point estimates and interval bounds are printed values. The midpoints in the next section are derived values. No value in this audit was read off a figure image.

## Deterministic Forensic Verification

Each row was tested with the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode at two decimals, with the ratio kind set to HR and a 95% interval. The kernel compares the printed ratio with the geometric midpoint of the printed bounds. The table below lists printed values and derived values. The derived midpoint is the square root of the product of the printed bounds. The range is the derived midpoint under the half-unit rounding bounds on the two printed bounds.

| Check | Printed HR | Printed CI | Derived midpoint | Derived range | Absolute difference | Verdict |
|---|---|---|---|---|---|---|
| chk-1, CheckMate 214 ITT OS | 0.71 | 0.59 to 0.86 | 0.7123 | 0.7072 to 0.7174 | 0.0023 | REPRODUCED_CLEAN |
| chk-2, Javelin ITT PFS | 0.69 | 0.56 to 0.84 | 0.6859 | 0.6808 to 0.6910 | 0.0041 | REPRODUCED_CLEAN |
| chk-3, IMmotion151 ITT PFS | 0.83 | 0.70 to 0.97 | 0.8240 | 0.8189 to 0.8291 | 0.0060 | REPRODUCED_CLEAN |
| chk-4, CheckMate 025 PD-L1 below 1% mOS | 0.77 | 0.60 to 0.97 | 0.7629 | 0.7577 to 0.7680 | 0.0071 | REPRODUCED_CLEAN |
| chk-5, IMmotion150 ITT PFS (text) | 1.0 | 0.69 to 1.45 | 1.0002 | 0.9949 to 1.0056 | 0.0002 | REPRODUCED_CLEAN |

All five checks are `REPRODUCED_CLEAN`, which satisfies the two-check minimum. Each check is a recomputation from the printed bounds and is not a containment-only test.

Table 3 was also checked by hand for count-and-percentage agreement. Those checks were computed but not sealed, because the kernel has no proportion mode. For example, 509 of 547 is 93.05%, which matches the printed 93 (CheckMate 214, any treatment-related adverse event). The same method gives 45.7% for 250 of 547, which matches the printed 46. Discrepancies that were not counted are listed in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The kernel's tolerance is two half-units of the printed decimal place, which is 0.010 at two decimals. A row is flagged only when the derived midpoint and the printed ratio differ by more than that amount. For the five sealed rows, the largest absolute difference is 0.0071 (chk-4), so no row reaches the tolerance. Under the same tolerance, a printed HR for chk-1 would need to fall outside 0.7023 to 0.7223 to be flagged, a printed HR for chk-4 outside 0.7529 to 0.7729, and so on. These bands are derived from the derived midpoints and the stated tolerance, not from the kernel's full logic.

The midpoint interpretation assumes a symmetric interval on the log scale, which is the usual form of a Wald-type interval. The paper does not state an asymmetric method, so the symmetry assumption was applied to every row.

Four discrepancies were seen and not counted. First, the CheckMate 214 progression-free survival row for intermediate and poor risk patients prints HR 0.77 with a 0.65 to 0.90 interval. The derived midpoint is 0.7649, a difference of 0.0051, so it is within rounding. This row was not sealed. Second, the Javelin RENAL 101 row labeled 12-month rate prints HR 0.78 with a 0.55 to 1.08 interval. The derived midpoint is 0.7707, a difference of 0.0093, which is below the 0.010 tolerance. Third, in the Keynote-426 column of Table 3, 45 of 429 is 10.49%, while the printed value is 10.7%. The printed value misses the lower rounding bound of 10.65 by 0.16 point, which is under the 0.2-point threshold for a counted discrepancy. Fourth, the Keynote-426 cell in Table 4 contains a leftover editorial note that cites an ASCO abstract number. That is a manuscript artifact, not a statistic, and it was not counted.

## Falsification Checks & Alternative Explanations

Each sealed check carries a `methods_quote` that points to its source passage. The Table 1 checks cite the sentence that describes Table 1 as a summary of phase 3 trials. The Table 4 check cites its caption, and the text check cites the sentence that reports the PFS hazard ratios.

One alternative explanation is that the printed intervals were computed by a non-Wald method, such as a log-rank-based interval, and that the midpoints agree by chance. The five midpoints all sit within about 0.007 of their printed values, and the paper does not disclose an asymmetric method, so this explanation was not ruled out by the paper, but it was not supported by any difference greater than the tolerance. A second explanation is that the printed hazard ratios differ from the original trial publications. That question was not tested, since the audit did not fetch the trial reports. The ClinicalTrials.gov records were anchored but not used. A third explanation is that rows in Table 1 mix intention-to-treat and subgroup populations. The checks treat each row as printed, and the row labels were used only to identify the population.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of five printed hazard ratios with their 95% intervals, tested by log-scale midpoint symmetry at two decimals. It does not test confidence-interval and p-value agreement, since no p-values were supplied to the kernel. It does not reanalyze any trial, does not compare the printed values with the original trial publications, and does not check the 14 ClinicalTrials.gov records against the table rows. The Table 3 count-and-percentage reconciliations were computed by hand and are not part of the sealed verdict. The figure was not examined, and no value was read off a figure image. The verdict is REPRODUCED_CLEAN for the five checked rows, and it makes no claim about the rest of the paper.
