# Audit Report: Comparative efficacy and safety of antidiabetic drug regimens added to metformin monotherapy in patients with type 2 diabetes: a network meta-analysis.

- Work ID: `clin-pmc4412636`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0125879`
- PMCID: `PMC4412636`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4412636` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4412636&retmode=xml` (SHA-256: `4f28ff9138d2681787d5bcea2992ce283bc4198480360c722401e9bdf9049c9d`)

The article is a network meta-analysis of 62 randomized trials (n = 32,185 participants) comparing 25 antidiabetic agents, combinations and placebo as add-on therapy to metformin, published in 2015. The audited material is the JATS full text in the cached PMC record. Supplementary tables S1 to S14 and supplementary figures S1 to S14 were not retrieved, so the per-trial appendix data and the pairwise tables in those files are outside this audit. Only the printed Tables 1, 2 and 3 and the Results text were checked.

## Audited Claims & Verbatim Quotes

The audit covers three groups of printed numbers.

1. Relative risks with 95% confidence intervals in Table 3 (confirmed hypoglycemia, urinary tract infection and genital tract infection; direct and NMA columns). The table prints 73 ratio cells.
2. Weighted mean differences with 95% confidence intervals in Table 2 (HbA1c, body weight and systolic blood pressure; direct and NMA columns). The table prints 109 interval cells.
3. The weight-gain sentence in the Results: "The SUs, TZDs, insulin glargine and repaglinide were associated with significant increases in BW when compared with placebo in the NMA (range: 1.19–2.44 kg)". The Table 2 network estimate for repaglinide is 3.27 (1.73, 4.81).
4. The lower limits given in the clinical-superiority paragraph of the HbA1c results: "lower limit of 95%CI = -0.14, -0.28 and -0.16, respectively" for colesevelam, nateglinide and miglitol.

## Deterministic Forensic Verification

Nine table ratio checks (mode log_ratio_ci_midpoint) were sealed, all REPRODUCED_CLEAN. Each row takes the geometric midpoint of the printed 95% interval and compares it with the printed relative risk, with half a unit of the printed decimals as tolerance on each limit. The nine rows sealed are Table 3 cells for canagliflozin genital tract infection (NMA), empagliflozin genital tract infection (direct), glipizide hypoglycemia (NMA), glimepiride hypoglycemia (NMA), repaglinide hypoglycemia (direct), vildagliptin urinary tract infection (direct), linagliptin genital tract infection (NMA), lixisenatide hypoglycemia (direct) and insulin glargine hypoglycemia (NMA).

The other 64 ratio cells in Table 3 were recomputed by hand with the same rounding bounds. All 73 pass. Under the audit's passing-row limit, only nine were sealed. Every Table 2 weighted mean difference (109 interval cells) was also checked by hand against the arithmetic midpoint of its printed interval within half a unit of the printed decimals. All 109 pass. No kernel mode tests symmetric weighted-mean intervals, so these 109 checks are recorded as hand checks in the inventory and do not count toward the verdict.

One claim_consistency check (mode matched) was sealed as CLAIM_CONSISTENCY_MISMATCH. The text gives 2.44 kg as the largest network increase in body weight among the SUs, TZDs, insulin glargine and repaglinide. Table 2 prints 3.27 kg for repaglinide in the network column. The gap of 0.83 exceeds the sum of the two half-units (0.005 + 0.005 = 0.01). The other printed network values in the named group are 2.2 (glibenclamide), 1.19 (gliclazide), 2.19 (glimepiride), 2.44 (glipizide), 2.06 (pioglitazone), 2.15 (rosiglitazone) and 1.73 (insulin glargine), all inside the stated range.

The bundle therefore holds ten checks: one mismatch and nine recomputations that reproduce. The overall verdict is FINDING_CONFIRMED.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the network weight estimates of the named group on one scale with the range stated in the text. Seven of the eight estimates fall inside 1.19 to 2.44 kg, and repaglinide falls outside it.

If repaglinide is removed from the sentence, the range 1.19 to 2.44 is exact, with gliclazide at the lower end and glipizide at the upper end. If repaglinide stays, the range that matches Table 2 is 1.19 to 3.27 kg. The Abstract gives the same 1.19 to 2.44 kg range for SUs, thiazolidinediones, glargine and alogliptin/pioglitazone (2.39 kg), without repaglinide, and that statement agrees with Table 2.

Sensitivity of the conclusion. The repaglinide interval (1.73, 4.81) excludes zero, so the statement that these agents are associated with significant weight gain holds under either range. Only the stated size of the largest effect changes.

## Falsification Checks & Alternative Explanations

- Column choice for repaglinide. The direct and network estimates are both 3.27 kg, so using the other column does not explain the text range.
- Lower limits for HbA1c. The values -0.28 for nateglinide and -0.16 for miglitol are the printed bounds of the direct estimates (-0.60, -0.28) and (-0.70, -0.16). Colesevelam has no direct estimate, and -0.14 is its network bound (-0.85, -0.14). The network bounds for the other two are -0.29 and -0.10. The sentence does not name its column, and all three values match a printed bound, so this is not a finding.
- Genital tract infection range in the Abstract. The Abstract gives an increased-risk range of 2.16 to 8.03 for SGLT2 inhibitors. The lower value is the dapagliflozin estimate (RR 2.16, 95% CI 0.97 to 4.82), whose interval includes 1, and the Results describe that estimate as trending toward risk. The printed numbers match Table 3, so no kernel check applies; the wording of the Abstract range is noted here for the reader.
- Forty percent of agents for insulin glargine. The Results say glargine was clinically superior to 40% of the other antidiabetic medications analysed and then name eleven agents (five DPP-4 inhibitors and six others). The paper's other two percentages of this kind, 52% (13 named agents) and 24% (6 named agents), reproduce with 25 as the denominator, where eleven would be 44%. With 24 it would be 45.8%. Neither the count of eleven nor the denominator is printed, so no kernel input can be bound and the claim is unsealed.
- Agents without urinary tract infection data. The Results say 13 (52%) of the agents had no data. Table 3 has empty cells for 12 of the 25 agents and a network estimate for the other 13. The count of empty cells is not a printed number that a kernel input can be bound to, so this is unsealed.
- Hypoglycemia ranges. The Results give a lowest ratio of 4.14 for glargine, nateglinide and SUs against SGLT2 inhibitors, and 4.32 for glargine and SUs against SGLT2 or DPP-4 inhibitors. The pairwise estimates are in S6 Fig, which was not retrieved, so the pair behind each value could not be identified.
- Participant total. The 62 trial N values in Table 1 add to 35,901, and the text gives 32,185 participants. The paper does not say whether the table N includes arms that were not eligible, so the two are not shown to be the same quantity.
- Arm denominators in Table 1. For several trials the hypoglycemia denominators summed to a value below the printed trial N (for example Bolli 2014, N = 484, arm denominators 161, 161 and 160). The table does not state the analysed population for each endpoint, so the shortfall is recorded as inconclusive.

## Limitations & Scope of Verdict

The verdict covers only what is printed in the cached full text and the three tables. The supplementary appendices (per-trial data, pairwise forest plots and the sensitivity analyses in S9 to S14) were not retrieved, so the sensitivity counts in the Results (91 of 124, 24 of 219 and so on) were not recomputed. The finding is a single text-to-table mismatch in one sentence of the body-weight results. No trial-level data were checked against the original publications, and no registry comparison was run.
