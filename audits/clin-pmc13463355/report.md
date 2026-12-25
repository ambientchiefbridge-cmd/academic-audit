# Audit Report: A systematic assessment of safety, tolerability and blinding effectiveness of kilohertz transcranial magnetic perturbation (kTMP).

- Work ID: `clin-pmc13463355`
- Track: `clinical-trials`
- DOI: `10.1088/1741-2552/ae93fc`
- PMCID: `PMC13463355`
- Journal: Journal of neural engineering

## Target Work & Canonical Source Anchors

The target is a systematic report of nine kilohertz transcranial magnetic perturbation (kTMP) experiments that assessed subjective tolerability, perceived sensations, specific absorption rate and a single forced-choice blinding question. The canonical sources are the PubMed Central JATS XML for the article (`pmc_pmc13463355`, SHA-256 `a6ebd547cef34613e98797ef6a4c456b713e18824c65c3250e3100cb39db06cf`) and the ClinicalTrials.gov record for NCT06317194 (`ctgov_nct06317194`, SHA-256 `e616a93bf2b9d937c29b014f545e9629f7e4197133977aae5fec6ecde67f58cb`), which the article's abstract cites. The article reports 143 participants in at least one of nine experiments, composed of 125 healthy adults and 18 people with chronic stroke, and 433 sessions. The supplementary material was not retrieved, so no statement below depends on it.

The audited statistics are the blinding assessment in Experiment 1 (Results, blinding assessment, and Figure 1(B)), the participant and session accounting (Methods, Table 1), and the Table 2 tolerability comparisons. Each printed value is labelled below as printed, derived (computed by hand or by the kernel from printed values), or read off a figure image. Figure 1 was not read off image-level data; no value in this report comes from a figure image.

## Audited Claims & Verbatim Quotes

The blinding assessment states: "Of the 44 participants included in the analysis, 20 (45.5%) correctly identified their second-session condition" (printed). The same paragraph states: "participants correctly identified sham in 11/20 cases (55.0%) and active stimulation in 9/24 cases (37.5%), with no significant difference between conditions ( χ 2 test, p = 0.24)" (printed). The binomial result is printed as "binomial test, p = 0.52, 95% CI [30.4%, 61.2%]".

The participant paragraph states: "A total of 143 participants were enrolled in at least one of the 9 experiments (table 1). The cohort was composed of 125 healthy adults (80 women) and 18 patients with chronic stroke (8 women), leading to a total of 433 sessions." The overlap sentence states: "Participant samples were largely independent across experiments; however, nine healthy adult participants contributed data to more than one study."

The stroke cohort is described as "an identical protocol was implemented in our initial stroke patient cohort ( n = 15)" (printed), and the feasibility studies as "seven patients" over M1 and "three patients" over the cerebellum, twelve sessions each (printed in the Methods text; the counts match Table 1 rows 8 and 9).

Table 1 prints nine rows. Its healthy-adult rows (Experiments 1, 3, 4, 5, 6 and 7) have N = 43, 16, 20, 14, 24 and 17, and its stroke rows (Experiments 2, 8 and 9) have N = 15, 7 and 3. Its Total sessions column prints 86, 48, 20, 28, 48 and 68 for healthy adults and 15, 84 and 36 for stroke. Table 2 prints mean differences with 95% bootstrap intervals and permutation p-values for annoyance, muscle activation and pain in each target group.

## Deterministic Forensic Verification

Two contingency checks were sealed, both on the Experiment 1 blinding assessment.

The first check (`chk-blind-pct`) tested the three printed percentages, 55.0% (11 of 20), 37.5% (9 of 24) and 45.5% (20 of 44), against their counts, and the row totals 20 and 24. All three reproduce the exact value rounded to one decimal, and the row sums match. The kernel verdict is REPRODUCED_CLEAN. This check is substantive.

The second check (`chk-blind-analysed-n`) compared the size of the blinding analysis with the size of the experiment. The text gives 20 sham and 24 active cases, and prints their total as 44. Table 1 prints N = 43 for Experiment 1 (all printed). An analysis set cannot be larger than the experiment it comes from, so the check fails by one participant. It is sealed as a table-arithmetic finding (tier 2) with headline impact `does_not_affect_headline`.

Printed chi-square p (reconciles under one reading, not sealed). The paper names a "χ 2 test" and prints p = 0.24 without stating the variant. Derived values: Pearson without correction 1.3475 on 1 degree of freedom, p = 0.2457; Yates p = 0.3916; two-sided Fisher exact p = 0.3627; likelihood-ratio chi-square 1.3522, p = 0.2449. The last rounds to the printed 0.24. Because the variant is not stated and one standard form gives the printed value, no discrepancy is claimed.

Printed binomial statistic (not sealed). The paper prints p = 0.52 for 20 correct of 44 against chance. Derived values: two-sided exact binomial p = 0.6516; one-sided exact p = 0.3258; two-sided mid-p = 0.5515. None of these gives 0.52. The printed 95% interval [30.4%, 61.2%] matches the exact Clopper-Pearson interval, 30.39% to 61.15% (derived). No kernel mode tests an exact binomial test, and the tail convention is not stated, so this p is reported but not sealed.

Participant accounting (not sealed). Table 1 healthy rows sum to 134 participations; the paper states nine healthy adults contributed to two studies, and 134 - 9 = 125, which matches the printed 125 (derived, reconciles). Table 1 stroke rows sum to 25 participations (15 + 7 + 3, derived), against 18 printed unique stroke participants. The paper states the samples were "largely independent" and names overlap only for healthy adults. The seven-person gap would require overlap that the paper does not state, so the check is not sealed.

Table 1 session sums (reconciles, not sealed). Total sessions 86 + 48 + 20 + 28 + 48 + 68 = 298 healthy sessions, and 15 + 84 + 36 = 135 stroke sessions; 298 + 135 = 433, matching the printed total. Maximum SAR in Table 1 is 0.00029 W/kg (printed); 3.2 / 0.00029 is about 11,000 (derived), consistent with the statement of four orders of magnitude.

Table 2 (not recomputable). The per-participant ratings are not printed, so the mean differences and 95% bootstrap intervals cannot be recomputed. The containment statements were checked by reading only. The text's equivalence interval for annoyance in the carrier-frequency comparison, [-0.42, 1.08] (printed), exceeds the +1 margin at its upper limit, which the text itself acknowledges. No kernel check was run.

STG muscle activation (not sealed). Table 2 prints a mean difference of -0.07 for Experiment 4, where Table 1 gives N = 20. With one whole-number rating pair per person, the mean would move in steps of 0.05, so -0.07 would not occur. Experiment 4 used active and sham blocks within one session, and the number of ratings averaged per person is not stated, so the premise cannot be confirmed.

Rows run: the blinding table produced three percentage cells and one subject-count comparison (both sealed); the chi-square p, the binomial interval and p, and the Table 1 sums were checked by hand. Rows sealed: 2 contingency checks (one pass, one finding). Open items that are not sealed: the binomial p, the stroke participant total (gap of 7) and the STG mean difference.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed finding is a count that exceeds its own base. The diagram shows the two printed routes to the Experiment 1 sample size: 20 + 24 = 44 in the text, and 43 in Table 1. The value 43 fits the rest of the paper. The 86 sessions printed for Experiment 1 equal 43 participants times two sessions, and the healthy-adult rows, which use 43, total 134 and give the printed 125 unique adults after the nine repeat participants are removed. With 44 in that row the total would be 126.

If one participant were removed from the blinding table, the correct share would be 19 of 43 (44.2%) or 20 of 43 (46.5%) in place of 45.5% (all derived). Neither moves the result away from chance level, so the conclusion does not depend on which count is right.

For the unsealed binomial value, the printed 0.52 would correspond to no tail convention computed here. The sensitivity to tail choice is large (0.33 one-sided, 0.65 two-sided), so the printed value cannot be reproduced by changing only the tails. The stroke participant gap would close if seven stroke participants had contributed to two experiments, which the paper does not state.

## Falsification Checks & Alternative Explanations

For the participant count, three alternatives were considered. (1) Exclusions or missing answers would make the analysed number smaller than N, not larger. (2) A participant who dropped out after the blinding question might have been left out of Table 1, but the question was asked at the end of the second session, and the paper reports no such case. (3) A typographical error in the text or the table would account for the gap, but the text total of 44 agrees with its own parts, 20 and 24, and the table value agrees with the session count. No table note or Methods statement explains the difference.

For the percentages, the printed values reproduce with the stated denominators (20, 24 and 44) at one decimal, so no alternative denominator was tested.

The stroke total was not sealed. The alternative explanations are overlap between stroke experiments that the paper does not state, or a typographical error in the text or Table 1. The paper does not say which applies, so the result is not deterministic.

The binomial p was not sealed because no kernel mode tests an exact binomial, and the tail convention is not printed. The Table 2 intervals were not sealed because the per-participant data are not printed.

## Limitations & Scope of Verdict

The verdict covers the printed text and tables of the cached article XML only. The supplementary material was not retrieved, so any analysis described there was not reviewed. The Table 2 bootstrap intervals and permutation p-values depend on per-participant ratings that are not printed, so they are outside the scope of deterministic recomputation. The ClinicalTrials.gov record was cached and read, but its outcome measures were not matched to the article, because the abstract cites the registration without saying which experiment it covers, and the article reports only tolerability outcomes; no registry_diff check was sealed.

The sealed finding is a one-person mismatch between the blinding analysis and Table 1, with headline impact recorded as not affecting the headline. The paper's headline claim, that active and sham stimulation are perceptually indistinguishable on the three rating scales, rests on Table 2 and the equivalence analysis, which were not verified numerically. The verdict is therefore limited to the blinding table and its sample size. The stroke participant total, the binomial p and the STG mean difference are reported above but are not sealed, so the verdict makes no claim about them either way.
