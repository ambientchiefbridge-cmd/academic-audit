# Audit Report: Epitope-specific competitive ELISA predicts malaria transmission-blocking vaccine Pfs230D1 activity measured in standard membrane feeding assay.

- Work ID: `clin-pmc12892893`
- Track: `clinical-trials`
- DOI: `10.1172/jci.insight.198414`
- PMCID: `PMC12892893`
- Journal: JCI insight

## Target Work & Canonical Source Anchors

- `pmc_pmc12892893` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12892893&retmode=xml` (SHA-256: `dd1efe2a47e16394ae4085168c9cb7c8ce44e074d43a7ffb6d61aa315d0e9ac6`)
- `ctgov_nct02942277` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02942277` (SHA-256: `24385f7a5f38f94dc00332b24b7c142fc7a58a6841c4674354e48cd5bdbcc1e5`)

The paper describes an epitope-specific competitive ELISA (P230Compete) for the malaria transmission-blocking vaccine candidate Pfs230D1. It reports 171 serum samples from a phase I trial of Pfs230D1-EPA/AS01 in Malian adults, collected after dose 3 (94 samples) and dose 4 (77 samples), and tests how well the assay predicts transmission-reducing activity (TRA) of 80% or higher measured by the standard membrane feeding assay. The trial design is described in the Methods. The two tables are image-only in the cached JATS XML and were not retrieved, so their values are not part of this audit.

## Audited Claims & Verbatim Quotes

Methods, Pfs230D1 trial design: "adults aged 18-50 years, with exclusion criteria for pregnant or breastfeeding women, and 245 adults were randomized into 3 arms: full group ( n = 56), fractional group ( n = 61), and comparator arm ( n = 119)."

Results, P230Compete pilot study: "A total of 174 serum samples were assayed in SMFA during the trial ... Of these, 171 had sufficient volume for analysis by the P230Compete assay panel ... The total number of samples analyzed by the P230Compete assay panel included 94 samples after dose 3 and 77 samples after dose 4."

Abstract: "using 171 serum samples collected at 2 postvaccination time points ... (AUC of 0.81 for both assays after dose 3, and 0.80 and 0.76 after dose 4)."

Results, predictive performance: "EUF yielded an AUC of 0.81 after dose 3 and 0.81 after dose 4. IgG1F demonstrated an AUC of 0.81 after dose 3 and 0.80 after dose 4."

## Deterministic Forensic Verification

Rows run and sealed: two checks, both sealed as findings at tier 2. One is a denominator-conservation check on the trial arm sizes, which does not affect the headline (the enrollment sentence is not an input to the assay analyses, which use the 171 analysed sera). The other is a matched-claim check of the abstract's dose 4 AUC against the Results; its effect on the headline is recorded as unclear.

The Methods print three arm sizes, 56 (full group), 61 (fractional group) and 119 (comparator arm), and state that 245 adults were randomized into those three arms. The printed arm sizes sum to 236 (derived). The printed total is 245 (printed), a shortfall of 9 people (derived), or 3.7% of 245 (derived). The paper declares no missing, withdrawn or excluded randomized participants, so the declared count was entered as 0. The arms are stated to be the randomized population, so they were treated as a partition.

Passing and reconciling counts, recomputed by hand and not sealed (count-only sums are not substantive). The 171 analysed samples equal 94 plus 77 (printed, derived). The 174 SMFA samples equal 171 plus 3 missing (printed, derived). The 3 missing samples are assigned as the text describes: 2 participants without a dose 3 sample and 1 participant without a dose 3 sample. The IgG3F dataset of 93 equals 94 minus 1 unavailable sample (printed, derived). The baseline TRA strata sum to 94 (25 and 69) and 77 (23 and 54) (printed, derived).

Percentages printed with counts, recomputed by hand at the printed precision (none failed): 49 of 87 is 56.3%, printed 56%; 36 of 60 is 60.0%, printed 60%; 63 of 94 is 67.0%, printed 67%; 68 of 77 is 88.3%, printed 88%; 65 of 93 is 69.9%, printed 70%; 56 of 77 is 72.7%, printed 73%; 10 of 94 is 10.6%, printed 11%; 94 of 94 and 77 of 77 are 100%, printed 100%. These were recomputed, not sealed as checks. Seven of the percentages with counts were the rows run; none failed.

Mean and count values in the text were compared with each other. The 2 AUC values printed for dose 3 in the abstract (0.81 for both assays) agree with the Results (EUF 0.81; IgG1F 0.81). The dose 4 values do not agree (see below).

Abstract AUC after dose 4 (sealed as a finding). The abstract names EUF and IgG1F and prints "0.80 and 0.76 after dose 4". The Results print EUF 0.81 and IgG1F 0.80 after dose 4, and state that "EUF and IgG1F reported AUC 0.80 or higher after doses 3 and 4". The abstract does not say which value belongs to which assay, but the result does not depend on that: 0.76 is 0.04 below the IgG1F value and 0.05 below the EUF value, against a tolerance of 0.01. The sealed check compares the lower value in each passage (0.76 and 0.80), which is also the pairing given by the order in which the assays are named.

Not testable from the printed text. The AUC, AIC, F1, sensitivity and specificity values in Table 2 and Figure 3 are not printed in the text and were not recomputed, because Table 2 is image-only in the cached XML. The Youden-cutoff sensitivity and specificity values depend on the TRA class counts, which are not printed. The percentage comparisons of C1q-positive and C1q-negative samples (97% vs 66% after dose 3; 90% vs 59% after dose 4) need the group denominators, which are not printed in the text. The sex percentages (70% and 71%) have no printed denominator in the text. The Spearman correlations, P values for AUC differences, and the sample comparison of 0.81 and 0.76 cannot be recomputed without the underlying data, which were not retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

The first sealed finding is an arithmetic gap in the trial description. With the printed arm sizes (56, 61 and 119) held fixed, the sentence would reproduce only at a total of 236. With the printed total (245) held fixed, the arm sizes would need to sum to 245, for example a comparator arm of 128 in place of 119 (derived). The paper does not state which value is correct.

The second sealed finding is the abstract's dose 4 AUC. The abstract would reproduce from the Results if it printed 0.81 and 0.80. The paper defines excellent prediction as an AUC of 0.80 or higher with an F1 score of 0.70 or higher, so an AUC of 0.76 would fall below that cutoff. The printed text does not show which passage is right, which is why the headline effect is recorded as unclear.

![Mechanism diagram](diagrams/mechanism.svg)

The registry record cited by the paper (NCT02942277), as cached, prints started counts of 56, 61 and 119 for the arms that correspond to the full dose, the fractional dose and the comparator, which match the paper's arm sizes and sum to 236 (printed, derived). The same record prints an enrollment of 301 across eleven arms, including pilot arms that the paper does not describe. The record does not print 245 or 236. Neither source explains the 9-person difference between 236 and 245. The rounding of the printed counts (whole people) carries no tolerance, so the gap cannot be read as rounding.

## Falsification Checks & Alternative Explanations

Alternative denominator. The three arms are stated to be the randomized population. If some randomized people were not assigned to any arm, the paper would need to say so; it does not. The registry lists the same arm sizes as started counts, so the 9 people are not in those arms.

Withdrawals and exclusions. No withdrawal, exclusion or unassigned count is printed in the text or the Methods. The partition setting was therefore kept at true. Setting it to false would remove the check, but the paper states the arms as the whole randomized population.

Other arms. The paper names three arms. The registry lists eleven arms with a total enrollment of 301, including pilot arms with 5 to 10 started participants each. Those arms are not described in the paper, so they cannot account for the 9 people in the paper's sentence without the paper saying so.

Abstract AUC assignment and scale. Swapping the two abstract values does not remove the mismatch, as shown above. The paper also fitted models on percentage-scaled results (Supplemental Table 3), which were not read; the abstract does not say that its values come from those models.

Rounding. The arm sizes and total are whole-person counts, so no rounding tolerance applies.

Averaging and percentages. The sealed checks do not use averages, so no averaging scheme changes the result. The dose 3 and dose 4 percentages with counts reproduce at the printed precision and do not bear on the sealed findings.

## Limitations & Scope of Verdict

This verdict covers the Methods sentence on trial arm sizes and the printed counts and percentages in the text and abstract. Tables 1 and 2 are image-only in the cached XML and were not retrieved, so the AUC, AIC, F1, sensitivity, specificity and summary-statistics values in those tables were not checked. The supplementary files were not downloaded, so the supplemental figures and tables (including Supplemental Table 1 and the C1q stratum figure) were not checked. The assay-prediction results were not recomputed because the held-out predictions are not printed. The arm-size finding concerns a trial-description count and does not change any assay result in the paper. The AUC finding is a disagreement between the abstract and the Results; Table 2 could settle which value is right, but it is an image and was not read. Whether 245 or 236 is the correct randomized total cannot be determined from the printed material. The verdict is limited to the checks listed in proof.json.
