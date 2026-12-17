# Audit Report: Cost Effectiveness of Screening Colonoscopy Depends on Adequate Bowel Preparation Rates - A Modeling Study.

- Work ID: `appl-pmc5147887`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0167452`
- PMCID: `PMC5147887`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5147887` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5147887&retmode=xml` (SHA-256: `e22dc546fbb433dde3ec8426996be4280a7caedc534f9e763b78d847881d5362`)

The target is a modeling study of CRC screening strategies for a cohort of 100,000 average-risk US adults aged 50 to 100. The compared strategies are FIT, sigmoidoscopy, stool DNA testing, colonoscopy at inadequate-preparation rates from 0% to 30%, and no screening. The model outputs are cost, effectiveness in QALYs, net monetary benefit (NMB) at a willingness to pay of $50,000 per QALY, and incremental cost-effectiveness ratios (ICERs). No patient-level data were used, and no supplement or model code was available to the audit. The source is the PMC JATS XML record listed above, which prints Table 1 (model inputs), Table 2 (CEA, NMB and ICER for the 25% base case), Table 3 (ICER by inadequate-preparation rate), and Table 4 (one-way sensitivity analysis).

Values in this report are labelled as printed (copied from the source XML), derived (recomputed by the audit code from printed values), or figure-read (none; no figure was digitised). The model itself was not re-run, so the audit tests only arithmetic relationships among printed outputs and between printed text and tables.

## Audited Claims & Verbatim Quotes

The audited claims are that the text's per-QALY comparisons and the colonoscopy cost agree with Table 2 and Table 3, and that the Table 2 NMB and ICER values follow from the printed cost and effect values. The text quote used for the first claim is "colonoscopy at 25% inadequate preparation rate cost $74,656 per QALY more compared to FIT". The Table 2 cell it matches is printed as "$74656.14". The second text quote is "stool DNA test cost $15,762 more per quality adjusted life year", matched to "$15762.24" in Table 2. The Discussion quote is "compared to $2430 in our model", matched to the Table 2 colonoscopy cost "$2429.81". The methods quote is "NMB was calculated by assuming a willingness to pay (WTP) of $50,000 per QALY gained."

## Deterministic Forensic Verification

Rows run and sealed: the audit recomputed five NMB cells, six ICER values, six Table 1 probability sets, and the cost and ICER cells of Tables 2 and 3. Four matched checks were sealed as substantive: chk-1 ($74,656 text vs 74,656.14 Table 2), chk-2 ($15,762 text vs 15,762.24 Table 2), chk-3 ($2,430 text vs 2,429.81 Table 2), and chk-4 (2,429.81 Table 2 vs 2,429.81 Table 3). Each matched pair was compared with a tolerance equal to half a unit in the last printed digit of each side, summed. All four pass.

NMB identity (derived, Effect times $50,000 minus Cost): the FIT, sigmoidoscopy, no-screening and colonoscopy-25% columns reproduce exactly to the cent. The stool DNA column gives $971,828.55 against the printed $971,246.00, a difference of $582.55. The rounding bound on this identity is about plus or minus $2.51, from the cost rounding of $0.005 and the QALY rounding of 0.00005 multiplied by $50,000. The stool DNA difference is far outside that bound. This single-cell discrepancy is contradicted by its own row and by the four matching columns, and it is recorded here and not counted.

ICER identity (derived from printed cost and effect differences): all six pairs reproduce the printed ICER to within $0.003. The printed-input rounding bounds are much wider than that agreement: for example, the FIT-to-colonoscopy ICER of 74,656.14 has an input-rounding range of about 74,006 to 75,318. The exact agreement therefore shows that the printed ICERs were computed from the same rounded cost and effect values, but it does not independently confirm them. These are consistency results and were not sealed.

Table 1 probability sets each sum to 1.00 at printed precision (derived): screening adherence (0.651, 0.277, 0.072), cancer diagnosis (0.40, 0.37, 0.23), normal-epithelium distributions for FIT and stool DNA and for the third pair (each 1.00), and bowel-prep poor and fair (0.29, 0.71). These were not sealed because the available kernel modes do not take proportions.

Table 4 containment: all twelve rows with both bounds printed bracket the base-case ICER of 74,656.14. The cancer-treatment cost row prints only a high value and cannot be bracketed. Containment is not substantive and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four sealed matched chains and the recorded single-cell discrepancy. Two alternative explanations would each account for the stool DNA NMB difference as a single-cell change. If the printed cost of $3,526.45 were correct and the NMB were wrong, the printed NMB would need to be $971,828.55. If the printed NMB were correct at $50,000 per QALY, the cost would have to be $4,109.00 (derived: 975,355.00 minus 971,246.00), which is $582.55 above the printed cost. Alternatively, holding cost fixed, the effect would have to be 19.4945 QALYs rather than 19.5071 (derived). The audit cannot tell which cell was changed, so no counterfactual value is asserted.

Threshold reading: Table 3 has no 13% row. Linear interpolation between the printed 10% ICER of $45,976.32 and the 15% ICER of $52,835.09 gives about $50,092 at 13% (derived). The abstract statement that the 13% level is the approximate break-even point is consistent with this, but the interpolated value sits $92 above the $50,000 threshold. This is recorded and not counted.

Table 3 shows a cost step from 20% to 25% of $188.78, against adjacent steps of $59.16 to $85.30 (derived). The step is recorded as observed and not counted; the audit cannot tell from the printed material whether it reflects the model structure.

## Falsification Checks & Alternative Explanations

The four sealed checks compare printed values across sections, so the main alternative is rounding. The text values are given to whole dollars, and the tolerance used for each match includes the text's rounding of half a dollar. Each text figure is within that tolerance (differences of $0.14, $0.24 and $0.19). A matched value of $74,656 could also be read as a rounding of $74,656.14 under any rounding convention, so the match does not depend on the convention chosen.

The stool DNA NMB discrepancy has benign alternatives: a transcription error in one printed cell, or a different effect value used when the NMB was calculated. Neither can be checked against source material here, and the audit does not decide between them. The single-cell rule was applied to keep this discrepancy out of the verdict.

The ICER agreement to the cent could be read as independent support for the printed ICERs. The rounding analysis above shows that it is not, because the same rounded inputs produce the agreement. The audit therefore does not treat the ICER identity as an independent confirmation.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and text in the JATS XML. The microsimulation was not re-run, no model code or supplement was available, and the model's internal transition and cost logic cannot be recomputed from the paper. The REPRODUCED_CLEAN verdict applies only to the four sealed matched checks, each of which compares printed values with one another. These are consistency checks and not recomputations of the model. The NMB stool DNA cell is recorded as a discrepancy and is not counted as a finding, under the single-cell rule for this review. Whether that cell should be treated as a finding under the uniform threshold in the repository rules is a decision for a reviewer. No figure was digitised and no figure-read values are used.
