# Audit Report: Challenges facing interdisciplinary researchers: Findings from a professional development workshop.

- Work ID: `psyc-pmc9017902`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0267234`
- PMCID: `PMC9017902`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9017902` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9017902&retmode=xml` (SHA-256: `1c48ec131bf55c51503417c5f916b48b56b37b82d244ef5c4027ff2021f59009`)

The paper reports a two-day virtual workshop for discipline-based education researchers and learning scientists, and a follow-up survey on their sense of belonging and morale in two settings: their professional community and their home department. The workshop had 33 participants: 28 from the USA, 2 from Canada, 1 from India and 2 from the UK, with 18 trainees, 6 mid-career faculty and 9 early-career researchers. Twenty-four of the 33 completed the perceived-cohesion items. The source contains no table elements. Results appear in text and in two figures (Figure 1, means; Figure 2, social networks). The figure images were not read for values. The one linked supplementary file was not retrieved.

## Audited Claims & Verbatim Quotes

Two paired comparisons on the 24 completers carry printed t statistics with degrees of freedom. Each quotation below was taken from the cached JATS text.

1. Results, perceived cohesion: "their professional community (M = 4.7, SD = 1.1) but not their department (M = 3.3, SD = .87, t(24) = 5.5, p < .001, d = 1.4, Fig 1 )." This is `chk-1`.
2. Results, perceived cohesion: "is much higher than that for the professional community (M = 3.4, SD = .81, t(24) = 3.0, p < 0.01, d = 0.8, Fig 1 )." This is `chk-2`.
3. Methods: "We used paired t-tests to compare morale and feelings of belonging to determine significance." The methods name the test, so the paired t test is the test counted.
4. Results: "Twenty-four out of thirty-three participants complete the survey questions on perceived cohesion." This fixes the sample for both comparisons.

## Deterministic Forensic Verification

Two t-tests (`chk-1` and `chk-2`) were run with the kernel's t-distribution test. Each was run with the printed t statistic, the printed degrees of freedom (24), the printed p value, and a stated sample of 24 with one parameter (the mean difference), which gives an expected df of 23 for a paired test.

- `chk-1`: t = 5.5 with printed df 24. The kernel verdict is DF_SAMPLE_SIZE_MISMATCH, because the stated sample implies df 23. The p-value is not the cause: the two-tailed p at df 24 is 0.0000118, and at df 23 it is 0.0000136. Both are below the printed .001.
- `chk-2`: t = 3.0 with printed df 24. The kernel verdict is DF_SAMPLE_SIZE_MISMATCH for the same reason. The two-tailed p is 0.00621 at df 24 and 0.00639 at df 23. Both are below the printed 0.01.

Row count: 2 printed t tests were run, and 2 were sealed. Both fail on the degrees-of-freedom field and pass on the p value, so each is sealed as a finding with headline impact `does_not_affect_headline` and severity tier 2 (table arithmetic). The overall verdict is FINDING_CONFIRMED.

Checked by hand and not sealed:

- Cohen's d. The printed d = 1.4 reproduces as (4.7 - 3.3) divided by the pooled standard deviation sqrt((1.1^2 + 0.87^2) / 2) = 1.41. The printed d = 0.8 reproduces as (4.2 - 3.4) divided by sqrt((1.2^2 + 0.81^2) / 2) = 0.78. The paper does not state the d formula, so no kernel check applies.
- Participant breakdowns: 28 + 2 + 1 + 2 = 33 by country; 18 + 6 + 9 = 33 by career stage; 15 + 18 = 33 by discipline. These are count-only sums and reconcile.
- Network counts (72 connections after, 58 before) and average clustering (0.26 to 0.21). No test, interval or denominator is printed for these values, so they are untested.

Verdict: FINDING_CONFIRMED. The printed degrees of freedom (24) do not match the stated paired design with 24 completers (23). No printed decision changes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The table gives the recomputed p values under the printed df (24) and under the df implied by the stated sample (23). The paper does not state whether its tests are one- or two-tailed, so both are shown. All values are derived from the printed t statistics and degrees of freedom.

| Test | df | Two-tailed p | One-tailed p | Printed decision |
| --- | --- | --- | --- | --- |
| t = 5.5, belonging comparison | 24 (printed) | 0.0000118 | 0.0000059 | p < .001 |
| t = 5.5 | 23 (implied by 24 pairs) | 0.0000136 | 0.0000068 | p < .001 |
| t = 3.0, morale comparison | 24 (printed) | 0.00621 | 0.00310 | p < 0.01 |
| t = 3.0 | 23 (implied by 24 pairs) | 0.00639 | 0.00320 | p < 0.01 |

At df 23, both printed significance decisions hold under either tailing. The t statistics are printed to one decimal, so each lies within 0.05 of the stated value: 5.45 to 5.55 and 2.95 to 3.05. Across that range the p values stay below the printed thresholds at df 23: two-tailed p runs from 0.0000120 to 0.0000154 for t = 5.45 to 5.55 (printed p < .001), and from 0.00568 to 0.00718 for t = 2.95 to 3.05 (printed p < 0.01). The printed df of 24 is the df for 25 pairs. The counterfactual that reproduces the printed df is therefore a sample of 25 pairs, not the 24 the text states.

## Falsification Checks & Alternative Explanations

- Sample of 25 pairs. Rerunning the kernel with a stated sample of 25 (df 24) reproduces both printed t tests. The text states 24 completers, so this reading is not supported by the paper. It would need a 25th participant in the paired analysis that the text does not describe.
- Excluded participants. The text already reduces the 33 participants to 24 completers. Excluding any of the 24 lowers the number of pairs and therefore the df, so no further exclusion can produce df 24.
- One-tailed versus two-tailed tests. The printed df mismatch remains under a one-tailed test, and the decisions hold under both.
- Independent-samples test. The text describes the same participants rating both targets, and the methods state paired t tests. An independent-samples test would not give df = n - 1, so it is not a benign alternative here.
- Averaging. The methods state that a separate average score was calculated for each participant and each target. Averaging does not change the number of pairs, so it does not change the df.

The finding is a mismatch between the printed df and the printed sample and design. It does not establish which of the two numbers is wrong, and it does not change any printed significance decision.

## Limitations & Scope of Verdict

The verdict covers the two paired t tests and the arithmetic reconciliations listed above. The per-participant data were not retrieved, so the number of pairs in each comparison cannot be confirmed from the data. The figure images were not read for values. The supplementary file was not retrieved. The network results (58 and 72 connections, clustering 0.26 and 0.21) have no printed test, so they were not checked for significance. A reference screen for retracted citations returned HTTP 429 (too many requests) and was not completed, so 0 references were checked. The Crossref update check for the DOI returned no retraction, correction or expression of concern.
