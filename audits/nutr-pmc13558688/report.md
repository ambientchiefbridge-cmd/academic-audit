# Audit Report: Preterm birth and birth weight extremes are associated with periodontal disease and tooth loss in the ARIC study.

- Work ID: `nutr-pmc13558688`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-026-56710-3`
- PMCID: `PMC13558688`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of 6,152 Atherosclerosis Risk in Communities (ARIC) Visit 4 participants, relating self-reported preterm birth and birth-weight categories to periodontal profile class (PD, tooth loss) through logistic models with four adjustment sets. The canonical source is the PMC JATS full text (PMC13558688), whose SHA-256 digest is listed in the header of this bundle. No trial registration number is printed. The full text carries three tables: Table 1 (baseline characteristics by periodontal status, group sizes printed in the column headers), Table 2 (birth-weight odds ratios, 20 rows), and Table 3 (preterm-birth odds ratios, 10 rows). The precheck reported two figures; neither figure was read for values. The Results text gives the group proportions 28.1, 47.7 and 24.2 percent, which match the printed group sizes 1,731, 2,933 and 1,488 out of 6,152 when recomputed.

## Audited Claims & Verbatim Quotes

The Methods state that "A total of 6152 participants were included in the final analysis" after excluding 211 participants for missing key covariates and 46 participants from minority groups with insufficient representation. The Table 1 footnote states "Values are presented as mean ± SD or n (%)." and the Methods state "Descriptive statistics were computed for all variables." The Methods also state that odds ratios and 95% confidence intervals were calculated for each outcome separately, which is the basis for the log-scale interval checks below. The Results describe the smoking distribution as higher among participants with periodontal disease or tooth loss, which the smoking-status block was checked against.

Every quoted anchor was extracted with `desk.py quote`. Anchored numbers are the printed counts, ratios and interval bounds that appear inside each verbatim quote.

## Deterministic Forensic Verification

Rows run: 38. Rows sealed: 38. The rows are: eight Table 1 count blocks, and 30 odds-ratio rows (20 in Table 2, 10 in Table 3). The Table 1 blocks are race/center (5 rows), BMI category (3), birth-weight category (3), prematurity (2), parity among females (3), postmenopausal status among females (7), current HRT among females (4), and smoking status (3). Seven blocks passed the count-sum reconciliation with all printed percentages reproduced. The smoking-status block did not.

The smoking-status block is the finding, provisional. The printed counts are: Current 742 (total), 114 (healthy), 350 (PD), 278 (tooth loss); Former 2,669, 700, 1,299, 670; Never 2,733, 814, 1,651, 950. The Current and Former rows sum exactly across the three groups (114 + 350 + 278 = 742; 700 + 1,299 + 670 = 2,669). The Never row does not: 814 + 1,651 + 950 = 3,415, which is 682 more than its printed total of 2,733. The PD column sums to 3,300 against a printed PD group size of 2,933 (367 more), and the tooth-loss column sums to 1,898 against a printed group size of 1,488 (410 more). Counts in a mutually exclusive categorical variable cannot exceed the group they describe, so these excesses are arithmetic impossibilities in the printed table. The kernel verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY.

The printed percentages in these columns agree with the printed group sizes rather than with the column sums. For example, 350 of 2,929 is 11.9496 percent, inside the rounding interval for the printed 11.95, and 1,651 of 2,931 is 56.3287 percent, inside the interval for the printed 56.33. The implied denominators within each column differ by cell: the PD column implies 2,929 for the Former row and 2,931 for the Never row, and the tooth-loss column implies 1,485 and 1,487. A single column denominator cannot reproduce both cells, which is a further internal inconsistency, not counted separately.

The seven clean blocks each reproduce their counts, row totals, column totals and printed percentages. Female-only blocks (parity, postmenopausal status, HRT) have no printed group size, so their denominators are the column sums of the printed counts. The check therefore confirms internal consistency of those blocks only.

The 30 odds-ratio rows each pass the log-scale midpoint and CI/p-decision check. Rows whose printed p differs from the Wald p implied by the printed interval by more than 0.005 are listed under discrepancies, not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A single-cell correction does not reconcile the block. Reducing the Never row total discrepancy of 682 by changing one cell gives these column sums: changing the Never healthy cell to 132 gives a healthy column of 946 against 1,731 printed; changing the Never PD cell to 969 gives a PD column of 2,618 against 2,933; changing the Never tooth-loss cell to 268 gives a tooth-loss column of 1,216 against 1,488. No single-cell change reconciles the row total and all three column totals. Two-cell or multi-cell changes are not tested here, because the paper does not state which values were intended.

Missing data can explain shortfalls in a column but not excesses. The healthy column is 103 short (1,628 counted against 1,731 printed), and its printed percentages imply a denominator of 1,730, which leaves 102 participants unaccounted for in that column. That shortfall is not counted. The excesses in the PD and tooth-loss columns and the Never row cannot be produced by any exclusion of participants.

## Falsification Checks & Alternative Explanations

Alternative 1: the group sizes are wrong, and the counts are right. This is unlikely. The printed group sizes 1,731, 2,933 and 1,488 reproduce the Results percentages 28.1, 47.7 and 24.2 when divided into 6,152, and they reconcile the other seven Table 1 blocks, which use the printed total and group sizes as denominators.

Alternative 2: the categories overlap, so a participant can be counted in more than one smoking category. The Current, Former and Never totals sum to 6,144, close to 6,152, which supports a mutually exclusive partition at the total level. The paper does not state the coding rule for smoking status, so exclusivity is an inference from this total.

Alternative 3: the columns are mislabelled. The Current and Former rows reconcile exactly across the three groups, which indicates the column order is correct for those rows.

Alternative 4: the Never row comes from a different visit or sample. The Methods state that Visit 4 covariates were used except where noted, and no exception is noted for smoking. No alternative source is identified in the cached text.

Discrepancies seen but not counted as findings:

1. Undisclosed missing counts in other Table 1 blocks. Education sums to 6,145 (healthy 1,728, PD 2,929, tooth loss 1,488), and income sums to 5,956 (healthy 1,676, PD 2,837, tooth loss 1,443). The percentages reproduce only with the non-missing denominators, and no footnote discloses the missing counts. The Methods describe excluding participants with missing key covariates, which implies complete covariate data in the analytic sample. Table 2 model Ns fall from 4,664 to 4,386 in Model 2, which the adjustment set can explain. These are not counted.
2. Text versus Table 3 for preterm birth and PD. The Results give P = 0.02 to 0.04 for all adjusted models, while Table 3 prints P = .03, .04, .05 and .04. Model 3 (printed P = .05, interval 1.01 to 2.25) implies a Wald p of 0.044, which is near the significance threshold stated in the Methods (P < 0.05). The decision for that row is borderline and is not counted.
3. Printed p differs from the Wald p implied by the printed interval for several rows. The largest is Table 2, unadjusted LBW vs PD (printed .10, implied .122). Others: unadjusted HBW vs PD (.48 vs .498), Model 1 HBW vs PD (.89 vs .882), Model 2 HBW vs PD (.60 vs .614), Model 3 HBW vs PD (.43 vs .420), Model 4 HBW vs PD (.45 vs .461), Model 2 LBW vs tooth loss (.25 vs .241), Table 3 Model 2 vs PD (.04 vs .035), and Table 3 unadjusted vs tooth loss (.35 vs .339). None changes its significance decision.
4. The Results text gives P = 0.01 for LBW and PD in the adjusted models, while Table 2 prints P < .01.
5. Within-column denominator differences in the smoking block, described above.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It rests on one arithmetic impossibility in one block of the printed table, verified by the contingency kernel and by the printed group sizes. It does not establish how the discrepancy arose, and the paper contains no erratum in the cached sources. The Methods do not state the coding rule for smoking status, so the exclusivity of the three categories is inferred from the totals. The Figures and the supplementary material were not used for values. The regression results were checked only for consistency between printed odds ratios, intervals and p values; no model was refit, because the underlying data are not available. The clean results cover internal arithmetic of the printed tables and do not assess confounding, selection, or the validity of the self-reported birth data.
