# Audit Report: Zegocractin for acute pancreatitis with systemic inflammatory response syndrome: a randomized, controlled, dose-ranging, phase 2b trial.

- Work ID: `clin-pmc13043320`
- Track: `clinical-trials`
- DOI: `10.1016/j.eclinm.2026.103757`
- PMCID: `PMC13043320`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13043320` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13043320&retmode=xml` (SHA-256: `3627541805e1acca0dd719981a183ee31a74066268d4ca5c8ad9b9b87340d216`)
- `ctgov_nct04681066` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04681066` (SHA-256: `c73ffe16009dd29ca9c47174a41a6f5d4cef131c17d31c4bc1b7826ac410947d`)
- `ctgov_nct03684278` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03684278` (SHA-256: `535d11407503f80be54a2c1b569b4b3ebfd9bb332562d61c66df9d3f60a8e2b1`)

The target is a phase 2b, multinational, double-blind, placebo-controlled trial of zegocractin in acute pancreatitis with systemic inflammatory response syndrome, with four randomised arms (placebo and low, medium and high doses). The primary endpoint is median time to tolerating solid food. The source text and the trial's safety tables were checked against each other. The registry records were cached and compared where the paper gives a registry-matched value.

## Audited Claims & Verbatim Quotes

![Mechanism of the discrepancies](diagrams/mechanism.svg)

Three printed items are sealed as discrepancies and one is listed unsealed. Each check quotes its source locator verbatim from the JATS full text.

1. High-dose early stop for adverse events (Results): "2 (3.7%) of 53 patients in the low, medium, and high dose zegocractin groups, respectively." The printed percentage is 3.7 with a stated group size of 53.
2. Unsealed: high-dose physician-discharge discontinuation (Results): "4 (7.4%) patients in the low, medium, high dose zegocractin groups, respectively." No denominator is printed in that sentence.
3. Medium-dose early stop for adverse events, Results against Table 3: the Results give "1 (1.8%) of 56" for the medium dose, while Table 3 prints "2 (3.6)" for the 1.0 mg group.
4. Medium-dose aetiology rows in Table 1: the five rows under the 1.0 mg column heading N = 56 sum to 55.

Table 3 carries the footnote "Data compiled from the modified intention-to-treat (mITT) population," and the high-dose mITT group is N = 53 in its header. The abstract states that 53, 53, 56 and 54 patients were assigned to placebo, low, medium and high dose, a total of 216. The mITT headers print 53, 52, 56 and 53, so the randomised high-dose count is 54 and the mITT count is 53.

## Deterministic Forensic Verification

The contingency check recomputes the printed percentage from the stated count and denominator. Item 1 returns percentage_mismatch: 2/53 = 3.774 (derived), which rounds to 3.8. Item 2 is not sealed: 4/53 = 7.547 (derived) rounds to 7.5, but 4/54 = 7.407 (derived) rounds to the printed 7.4, and the sentence prints no denominator. Item 3 is a matched-claim comparison: 1.8 against 3.6 percentage points, with a tolerance of 0.1 from one-decimal printing (derived). Item 4 is a flow comparison: the five aetiology rows sum to 55 against a stated 56 (derived).

The kernel verdicts are CONTINGENCY_MARGIN_IMPOSSIBILITY for item 1 and CLAIM_CONSISTENCY_MISMATCH for items 3 and 4. These three are sealed as FINDING_CONFIRMED discrepancies with a tier 2 table-arithmetic severity and no headline impact. Reconstructed counts from the other printed rows of Table 1 and Table 3 reproduce their percentages at the printed denominators (derived by hand, not sealed).

## Counterfactual Mechanism & Sensitivity Analysis

For items 1 and 2, the printed percentages are reproduced exactly by the randomised high-dose count of 54: 2/54 = 3.704 and 4/54 = 7.407 (derived). The exact values for the mITT denominator of 53 lie outside the rounding intervals of the printed figures. The paper's own sentence "high dose (N = 54)" is therefore the likely source of the percentages, while the stated population is the mITT of 53. This is a denominator inconsistency, and it does not alter the direction of the high-dose comparison.

For item 3, both 1/56 (1.786, rounds to 1.8) and 2/56 (3.571, rounds to 3.6) reproduce their printed values at N = 56 (derived). The gap is therefore in the count itself, one patient against two. The separate adverse-event paragraph gives "2 patients in each zegocractin group", which agrees with Table 3.

For item 4, the percentages in the 1.0 mg column reproduce at N = 56 (25/56 = 44.6 and so on, derived). At N = 55, 25/55 = 45.5 (derived), which does not match. The five printed percentages sum to 98.1 (derived), whereas the placebo column sums to 100.0 with rows totalling 53 (derived). The missing patient is therefore in no printed row.

## Falsification Checks & Alternative Explanations

For the two percentages, the footnote "Data compiled from the modified intention-to-treat (mITT) population" was checked, and the randomised count of 54 was tested as an alternative denominator. Only that alternative reproduces the printed percentages. It does not clear item 1, whose sentence prints "of 53", but it leaves item 2 undetermined. For item 3, the denominator cannot explain the gap, since both candidate counts round to the printed values. A time-window difference is not stated in either source, so it was not tested. For item 4, the paper does not state that the categories are mutually exclusive, but a patient with two aetiologies would raise the sum rather than lower it, so overlap cannot explain a shortfall. The block already prints an "Unknown" row (10), and the same five rows sum to the header N in the other three groups (53, 52 and 53, derived). The table has no footnote that explains an unlisted patient.

The registry record NCT04681066 shows an actual enrollment of 216, matching the paper, and its registered primary and secondary outcomes match the paper. No registry discrepancy was sealed. Historical registry versions were not retrieved.

## Limitations & Scope of Verdict

The verdict covers the three sealed discrepancies and the checks listed in the examination inventory. The primary-endpoint gMCP-Mod p-values were not reproduced, because the contrast weights and model inputs are not printed. The stratified win ratio (1553/920 = 1.69, derived, against a printed 1.64) and the Cochran-Mantel-Haenszel percentage differences in Table 2 could not be recomputed without the strata, so they are not sealed. The sign of the necrotising pancreatitis percentage difference at 2.0 mg (printed "8.0") is ambiguous against its interval midpoint (-8.0, derived), and it was left unsealed. The organ-failure rows use N = 53 although footnote e describes a subset, a definitional question that was not resolved.

Supplementary Table S2 and the appendix were not retrieved. The abstract medians, subgroup sizes, secondary-outcome counts and win ratio were compared by reading and agree with Table 2 and the Results. These limits mean the verdict does not cover the efficacy estimates, and it does not rule out further discrepancies in unsealed material.
