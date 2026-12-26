# Audit Report: Group integrated exercise versus recovery class for veterans with posttraumatic stress disorder: a randomized clinical trial.

- Work ID: `psyc-pmc11871828`
- Track: `psychiatry`
- DOI: `10.1186/s12888-025-06638-1`
- PMCID: `PMC11871828`
- Journal: BMC psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc11871828` (`jats_xml`): cached PMC full text (JATS XML), SHA-256 recorded in `source_snapshot.json`.

The target is a randomized clinical trial in veterans with PTSD. Of 84 randomized participants, 41 were assigned to integrative exercise (IE) and 43 to recovery class (REC). The printed completion counts are 30 IE and 34 REC completers. The trial is registered as NCT02856412. A cached ClinicalTrials.gov record exists in the local source cache, but its registered outcomes were not compared with the paper in this bundle, so no registry result is reported. The supplementary tables and figures (Supplemental Table 1S, Supplemental Figures 1S to 4S) are not downloaded and are not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the printed between-group statistics in Table 3 (25 t-and-p pairs), the F-tests in the Results text (two), the chi-square statistics in Table 2 and the Results text (completion and dropout sex), the Table 2 feasibility t-test, the Table 2 and Table 4 counts with their printed percentages, and the percentages stated in the Results text (20 of 41 IE and 15 of 43 REC completing in person; 95% and 61% male dropouts and completers).

Each claim is linked to a verbatim quote from the cached source. The Table 2 Fisher exact p (.69) is not sealed because the kernel does not compute Fisher tests on 2 by 3 tables; an exact computation outside the kernel gives 0.687. Quotes include the Table 2 treatment-location rows, the Table 4 response, loss-of-diagnosis and remission rows with the header giving n = 29 (IE) and n = 34 (REC), and the Results sentence that states the 20 of 41 and 15 of 43 in-person counts.

## Deterministic Forensic Verification

Rows run: 45. Sealed: 45 checks. Reproduced: 38. Discrepancies: 7.

Passing checks: 24 of 25 Table 3 between-group t-and-p pairs, the Table 2 and Results chi-square tests (completion 0.40, p = .53; dropout sex 8.27, p = 0.004), the feasibility t(58) = 0.76 (p = .45), the two Results F-tests (F(1, 50) = 4.62, p = 0.036; F(1, 47) = 6.46, p = 0.014), the Table 2 completer rows (34 of 43, 79%; 30 of 41, 73%), the Results dropout percentages (19 of 20, 95%; 39 of 64, 61%), the Table 2 hybrid row (1 of 43 and 1 of 41, each 2%) the Table 4 IE response row (12 of 29 = 41.4%), and the three REC rows of Table 4 (15 of 34 = 44.1%; 10 of 34 = 29.4%; 5 of 34 = 14.7%).

Discrepancies (all sealed as discrepancy checks):

1. MAIA – Not Worrying, Table 3: t(53) = 0.26 is printed with p = .055. The two-sided p for t = 0.26 with 53 df is 0.796 (0.797 at 30 df, 0.796 at 80 df). A p of .055 requires t = 1.962. The one-sided p for t = 0.26 is 0.398. Two digits differ between 0.26 and 1.96, so this is not a one-digit change.
2. Table 2 treatment location (in-person row): REC 15 of N = 43 is 34.9% (printed 37%); IE 20 of N = 41 is 48.8% (printed 47%).
3. Table 2 treatment location (remote row): REC 25 of 43 is 58.1% (printed 61%); IE 22 of 41 is 53.7% (printed 51%).
4. Results text: "Twenty of the 41 IE participants (47%)" computes to 48.8%.
5. Results text: "15 of the 43 REC participants (37%)" computes to 34.9%.
6. Table 4, IE loss of diagnosis: 10 of n = 29 is 34.5% (printed 32%).
7. Table 4, IE remission: 4 of n = 29 is 13.8% (printed 13%).

Counts that reproduce: the Table 1 categorical percentages reproduce on their own block denominators (race blocks sum to 43 REC and 41 IE; education blocks sum to 43 and 39; service connection to 43 and 40; smoking to 42 and 39). The four precheck count leads on Table 1 (Black 12 (29%), White 18 (44%), Some College 12 (31%), Masters 12 (31%)) are explained by these block denominators: 12 of 41 is 29.3% and 18 of 41 is 43.9%; 12 of 39 is 30.8% for both education rows.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Alternative denominators were rerun for each discrepancy. None of these reruns is a listed non-finding (rounding, a footnote-explained denominator, or unstated df), so each discrepancy remains sealed.

Table 2 treatment location: if the arm totals are swapped (REC 41, IE 43), all four printed location percentages reproduce (15 of 41 = 36.6%; 25 of 41 = 61.0%; 20 of 43 = 46.5%; 22 of 43 = 51.2%). The swap is the only single change found that reproduces them. Table 1, the completion row (34 of 43 and 30 of 41) and the Results text (41 IE, 43 REC) all use the unswapped totals. The printed location counts themselves also sum to 41 for REC (15 + 25 + 1) and 43 for IE (20 + 22 + 1), while the paper randomized 43 to REC and 41 to IE. The IE location counts therefore exceed the IE arm by two people, which missing data cannot explain. The paper does not say whether the counts or the column labels are transposed.

Table 4 IE column: no single denominator reproduces all three printed rows. Response (12 of 29 = 41.4%) requires n = 29. Loss of diagnosis (10, printed 32%) requires n = 31, since 10 of 31 is 32.3%. Remission (4, printed 13%) is consistent with n = 30, 31 or 32. The Methods give an obtained sample of 30 for IE, which reproduces remission but not response (12 of 30 = 40.0%) or loss (10 of 30 = 33.3%). The REC rows reproduce on n = 34 in all three cases.

MAIA – Not Worrying: no df in the range tested changes the conclusion. The two-sided p stays between 0.796 and 0.797 for df from 30 to 80, and the one-sided p is 0.398.

Text percentages: 20 of 43 = 46.5% and 15 of 41 = 36.6% reproduce only with the swapped arm totals, the same pattern as the Table 2 location row.

## Falsification Checks & Alternative Explanations

The methods statement used as the methods quote for every check is the intent-to-treat analysis sentence, which states that all randomized participants were analysed. Tailedness for the Table 3 pairs was checked on the 24 passing rows, all of which reproduce as two-sided tests. The MAIA – Not Worrying row is the only one that does not reproduce under two-sided testing, and its one-sided value also fails.

Unsealed items and reasons:

- Table 3 pre-post change values do not equal the difference of the printed baseline and post-treatment means for four rows: REC FFMQ-Describing (printed +0.8; means give +1.8), REC and IE PSQI (printed +0.4; means give -0.4 and -0.5) and IE SCL-90 (printed -0.16; means give -0.13). The Methods state that mixed models use all available time-point data, and no n per time point is printed. Differences of means can differ from the printed change when the analysed sample differs by time point, so these rows are inconclusive and are not sealed.
- Table 3 between-group t values are baseline-adjusted (footnote a). The adjusted estimate depends on the covariance, which is not printed, so only the printed t against df and p was tested.
- Table 1 continuous-variable p values: the test is not named. From the printed means, SDs and group sizes, a pooled Student t gives p = 0.463 for age (printed 0.47), and Welch gives the same value to three decimals. The other continuous rows were not tested because no named test is printed.
- The ERQ reappraisal row (t(52) = .070, p = .947) could not be bound to its quote, so it is not sealed. Recomputed outside the bundle, the result depends on how the printed precision is read. If .070 is a two-decimal value like the other Table 3 statistics, p lies between .941 and .948 and the row reproduces. If it is exact to three decimals, p is .944 to .945 and the printed .947 does not reproduce.
- The REC CAPS-5 change SD (2.0) cannot be tested without its n.
- The power figure (0.64) depends on inputs that are not printed. It is untested.
- Table 4 header states IE n = 29, while the Methods give an obtained sample of 30 for IE and Table 2 prints 30 IE completers. The discrepancy is reported in the Table 4 checks above and not sealed separately.
- The precheck NHST flag on F(1, 47) = 6.46, p = 0.014 was a precision setting: with p_decimals set to the printed three decimals, the value (computed 0.0144) reproduces.

## Limitations & Scope of Verdict

The verdict covers internal arithmetic consistency of the printed tables and text: counts, percentages, t and F statistics, chi-square and Fisher p values. It does not cover the trial design, the ANCOVA estimates, the mixed-model estimates, or the registry record. Supplementary tables and figures are not downloaded, and statements resting on them are not audited. The paper states that the datasets are available on reasonable request. No individual data were available to the audit.

The overall verdict is FINDING_CONFIRMED, with headline impact recorded as does_not_affect_headline and severity tier 2 (table arithmetic). The primary WHOQOL-Psychological contrast (t(55) = 0.01, p = .989) and the CAPS-5 contrast reproduce as printed. The discrepancies concern percentages in Tables 2 and 4 and the Results text, and one secondary p value. The response-rate and remission conclusions in the text (response below 50%, remission 13 to 15%) are unchanged under the alternative denominators tested above.
