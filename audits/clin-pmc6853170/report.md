# Audit Report: Effects of tranexamic acid on death, disability, vascular occlusive events and other morbidities in patients with acute traumatic brain injury (CRASH-3): a randomised, placebo-controlled trial

- Work ID: `clin-pmc6853170`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)32233-0`
- PMCID: `PMC6853170`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the CRASH-3 international multicentre, randomised, placebo-controlled trial evaluating intravenous tranexamic acid in acute traumatic brain injury, published in The Lancet in 2019 (DOI 10.1016/s0140-6736(19)32233-0). Canonical anchors are the NCBI PMC JATS XML full text (`pmc_pmc6853170`) and the ClinicalTrials.gov registry record NCT01402882 (`ctgov_nct01402882`), both hashed in `source_snapshot.json`. Note that a second NCT identifier cached by precheck (NCT01990768) refers to an external prehospital trial discussed in Figure 5, not CRASH-3 itself.

All figures cited below are printed values unless labelled as derived. The JATS XML contains three tables (Tables 1 to 3) and five figure entries. No figure images were read for numeric extraction.

## Audited Claims & Verbatim Quotes

We audited Table 2 primary and prespecified sensitivity outcomes for participants treated within 3 h of injury, their corresponding risk ratios and 95% confidence intervals, and alignment with NCT01402882. In Table 2, the overall comparison reads "All 855/4613 (18·5%) 892/4514 (19·8%) 0·94 (0·86–1·02)", and the prespecified sensitivity row reads "Excluding patients with GCS score of 3 or bilateral unreactive pupils * 485/3880 (12·5%) 525/3757 (14·0%) 0·89 (0·80–1·00)". In the Abstract, registration is anchored as "ClinicalTrials.gov ( NCT01402882 )", alongside ISRCTN15088122, EudraCT 2011-003669-14, and PACTR20121000441277.

## Deterministic Forensic Verification

Five deterministic checks were run with the forensic kernel:

1. `chk-t2-primary-within-3h` (`contingency`): Counts `[855, 3758]` (tranexamic acid, n=4613) and `[892, 3622]` (placebo, n=4514) sum to `9127` participants with outcome data out of `9202` randomized within 3 h (`75` missing outcome data, disclosed as `0.8%`). Computed percentages (`18.535%` and `19.761%`) reproduce the printed `18.5%` and `19.8%` at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-sensitivity-gcs` (`contingency`): Sensitivity counts `[485, 3395]` (n=3880) and `[525, 3232]` (n=3757) yield exact percentages `12.500%` and `13.974%`, matching printed `12.5%` and `14.0%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-primary-within-3h` (`table_ratio_and_subgroup`): For RR `0.94 (0.86–1.02)`, the derived geometric midpoint is `0.9366` (rounds to `0.94`), consistent with the raw risk ratio `0.9380`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-sensitivity-gcs` (`table_ratio_and_subgroup`): For RR `0.89 (0.80–1.00)`, the derived geometric midpoint is `0.8944` (rounds to `0.89`), matching the raw risk ratio `0.8945`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct01402882` (`registry_diff`): NCT01402882 was first submitted on 2011-07-25, 342 days (derived) before the 2012-07 start date. Actual registry enrollment (`12 737`) matches total randomized participants (`6406 + 6331 = 12 737`). The 2016 protocol amendment narrowing the primary endpoint window from 8 h to 3 h (made blind to trial data) is explicitly disclosed in both the Abstract and Methods. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the five formal checks above, we checked all remaining percentages and `<3 h` plus `>=3 h` row sums across Table 3 (`disability, vascular occlusive events, and other complications`) and all Table 1 baseline counts (`n=4649` and `n=4553`). Every row sum across time strata (`<3 h + >=3 h = All`) and every Table 3 percentage and risk ratio midpoint reproduces within rounding bounds. Table 1 Sex counts (`3742 + 906 + 1 unknown = 4649`; `3660 + 893 = 4553`) also reconcile completely.

## Falsification Checks & Alternative Explanations

We tested whether the 2016 protocol amendment (changing eligibility and primary endpoint from 8 h to 3 h) was undisclosed or post-hoc relative to registry records. Both NCT01402882 and the Methods section record the 3 h primary outcome ("death in hospital in patients recruited within 3 hours" within 28 days), and the Methods explain the external-evidence basis and blinded timing of the September 6, 2016 amendment. In Table 1, only two continuous variables (`Age` and `Time since injury`) report mean and SD, below the four-variable minimum required for Carlisle baseline testing.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five checked Table 2 and registry items, supported by exhaustive automated checks of Table 1 and Table 3 counts, percentages, and risk ratios. It does not re-analyze individual participant data or verify figures (Figures 1 to 5) or online appendices (`appendix 8`). Crossref metadata records a subsequent Lancet erratum (`10.1016/s0140-6736(19)32641-8`); the cached PMC JATS XML exhibits zero arithmetic discrepancies in Tables 1 to 3.
