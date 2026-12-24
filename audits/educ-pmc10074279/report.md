# Audit Report: Analysis of Inclusivity of Published Science Communication Curricula for Scientists and STEM Students

- Work ID: `educ-pmc10074279`
- Track: `education-policy`
- DOI: `10.1187/cbe.22-03-0040`
- PMCID: `PMC10074279`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The audited article is a literature analysis. It searched published science communication trainings for STEM undergraduates, graduate students and scientists, and coded each training as following a deficit, dialogue or inclusive model. It also coded whether the training reported no evaluation, an internal evaluation or an external evaluation. The article reports n = 81 trainings and three printed group sizes: 33 undergraduate, 34 graduate and 14 scientist trainings.

The canonical source is the JATS XML retrieved from the NCBI E-utilities endpoint for PMC10074279. Its SHA-256 digest is recorded in `source_snapshot.json` (`db31be6ac66bc8deccd62fdd4ddfae85571be78ca4f9d800af0ae386ddd28265`). The precheck found three codebook tables, one figure, one handling editor, one supplement reference, no registered trial numbers and no linked code repositories. The article has no regression models, and its statistics are two chi-square tests and a set of percentages with counts.

## Audited Claims & Verbatim Quotes

I audited the following printed statements. Each is reproduced here only as its statistic. The verbatim source windows are stored in each check's `source_locator` field in `proof.json`, extracted with `desk.py quote`.

1. Inclusive-model share by student group: chi-square (1, N = 81) = 7.0962, p = 0.028779.
2. Evaluation level by model: chi-square (2, N = 81) = 4.9917, p = 0.288151.
3. Group sizes: 33 undergraduate, 34 graduate and 14 scientist trainings, summing to 81.
4. Overall shares: 40.7% deficit (33 of 81), 39.5% dialogue (32 of 81), 19.8% inclusive (16 of 81), and evaluation shares of 24.7% (20), 48.1% (39) and 27.2% (22), each of 81.

All of these values are printed. The derived quantities below are computed by me.

## Deterministic Forensic Verification

I ran three kernel checks and sealed all three. Two are `nhst` chi-square checks, which recompute the upper-tail probability from the printed statistic and printed degrees of freedom, and both fail. The third is a `claim_consistency` flow check that sums the three printed group sizes against the printed total; it passes. The named-list count described below was derived from the text and is recorded but not sealed, because the kernel needs each count to be a printed token and the printed 29 does not appear in the text.

Check chk-1 (chi-square 7.0962). With the printed df of 1, the recomputed p is 0.007725, which does not match the printed 0.028779. With df 2, the recomputed p is 0.028779, an exact match. A 3 by 2 table of inclusive versus non-inclusive trainings by group reproduces the printed statistic exactly at df 2. Its counts are 3 of 33 undergraduate, 7 of 34 graduate and 6 of 14 scientist trainings. The undergraduate count of 3 is the only integer that gives 9 percent of 33 (3/33 = 9.09 percent), and 6 of 14 is the only integer that gives 42.9 percent. The graduate count of 7 is derived from the printed inclusive total of 16 minus 3 and 6. The uncorrected statistic from that table is 7.0962 with p = 0.028779. A 2 by 2 comparison of undergraduates against all others gives chi-square 3.9938 (p = 0.0457) uncorrected and 2.9394 (p = 0.0864) with Yates correction, and neither reproduces the printed statistic. The printed p matches a three-group test, and the printed df of 1 does not. The decision at the 0.05 level is unchanged under df 1 or df 2. Because the paper prints df explicitly, the df-2 rerun does not clear the check.

Check chk-2 (chi-square 4.9917). With the printed df of 2, the recomputed p is 0.082426. The printed p of 0.288151 matches df 4 (recomputed 0.288150), which is the df of a 3 by 3 table of model by evaluation level. Rounding of the printed statistic to four decimals moves the recomputed p by about 5 by 10 to the minus 6, so the df-4 match is within rounding. The model-by-evaluation counts are not printed in the text, so the table layout cannot be checked directly. The decision at 0.05 is unchanged, since p is above 0.05 under either df.

Check chk-3 (printed group sizes). The printed group sizes are 33, 34 and 14, which sum to 81, so the flow check passes.

Named-list count (recorded, not sealed). The named entries in the Results paragraph are 33 undergraduate, 29 graduate and 14 scientist entries, which sum to 76. Kuehne et al. (2014) appears in both the graduate and scientist lists, so the named entries contain 75 distinct trainings. The named entries total 76, or 75 distinct, against the printed 81. The graduate list is five entries short of the printed 34, and the duplicate accounts for the remaining difference. I did not seal this as a kernel result because the kernel cannot bind a count of named references to a printed token, and this is a count I derived by reading the lists.

The printed percentages reproduce from the printed counts over 81: 33/81 is 40.7 percent, 32/81 is 39.5 percent, 16/81 is 19.8 percent, 20/81 is 24.7 percent, 39/81 is 48.1 percent and 22/81 is 27.2 percent. These are arithmetic consistency results, not kernel checks, and they are recorded as explained in the inventory.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram in this bundle is a schematic of the audit logic: the printed group sizes feed a contingency test and a total check, and the two outcomes are the df mismatches and the list mismatch. It is not a reproduction of the article's Figure 1.

For chk-1 the counterfactual is the degrees of freedom. A df of 2 reproduces the printed statistic and p exactly, while df 1 yields p = 0.007725. For chk-2 the counterfactual is the table size: df 4 reproduces the printed p within rounding, while df 2 yields p = 0.082426. In both cases the significant or non-significant outcome at 0.05 is the same under either df.

For the named-list count the counterfactual is the denominator. If the true number of distinct trainings were 76, the printed-form shares would be 43.4 percent deficit (33/76), 42.1 percent dialogue (32/76), 21.1 percent inclusive (16/76) and 26.3 percent none (20/76). At 75 they would be 44.0, 42.7, 21.3 and 26.7 percent. These values are derived by me. Whether the denominator is 81, 76 or 75 cannot be determined from the paper as printed, because the supplement that lists the included papers was not in the cached package. The headline shares are therefore an open question that the sealed checks do not address.

## Falsification Checks & Alternative Explanations

For chk-1 and chk-2, the alternative explanations considered were a different test (Yates correction, a 2 by 2 comparison), a different df, and a different sample. The 2 by 2 alternatives do not reproduce the printed statistic. The df-2 rerun for chk-1 and the df-4 rerun for chk-2 do reproduce the printed p, but the paper prints the df explicitly, so the rerun does not clear either check. Both are sealed as findings with the impact stated below.

For the named-list count, the alternatives considered were that the text list is incomplete, that the printed 34 is a typographical error, and that the lists follow a counting unit different from the printed n. The paper does not state that the list is complete, and the supplement that would show the full list was not available. The duplicate entry (Kuehne et al., 2014) is in the text as printed.

The inter-coder agreement figures could not be recomputed from the printed counts. The 70 percent figure corresponds to 7 of 10 papers, which is consistent with the text. No retraction, expression of concern or PubPeer notice was recorded for the target DOI in the precheck. The precheck citation lookup returned HTTP 429, so the 58 extracted reference DOIs were not checked, and the reference-level question remains open.

## Limitations & Scope of Verdict

The verdict covers the two printed chi-square statistics, the printed group sizes and the named training lists, and the percentages derived from the printed counts. It does not cover Figure 1, which was not read from its image; the supplement, which was not in the cached package; or the coding reliability statistics, which cannot be recomputed from the printed text. The named-list count is recorded in the inventory and this report, not sealed. The overall verdict is FINDING_CONFIRMED.

The headline impact is recorded as does_not_affect_headline, because the two sealed findings change no significance decision at the 0.05 level. The unsealed named-list count bears on the 81 denominator that all overall percentages use, and I could not determine from the paper alone whether the printed total, the printed group sizes or the named lists are correct. The verdict makes no statement about the quality, intent or conclusions of the coding; it is limited to whether the printed statistics and counts are internally consistent.
