# Audit Report: Outdoor attractive targeted sugar bait Phase III trials for malaria control in Kenya, Mali, and Zambia

- Work ID: `clin-pmc13652216`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pgph.0006513`
- PMCID: `PMC13652216`
- Journal: PLOS Global Public Health (2026)

## Target Work & Canonical Source Anchors

The target is an individual participant data meta-analysis of three Phase III cluster-randomized trials of the Westham Sarabi v1.2 attractive targeted sugar bait (ATSB) in Kenya, Mali and Zambia. The canonical JATS full text is `pmc_pmc13652216` (SHA-256 `95178aab855f60c378280470dfea660eea21c773321ed2cd979ce05f97159d74`). ClinicalTrials.gov records cached for this audit are NCT04149119 (SHA-256 `59d578c943e7c175fc366fb57817e5b983bd957cb6e8b34bfcf52deb2d31e2bc`) and NCT05219565 (SHA-256 `3d617145ec18bad3ae5a94c2375456b612fba8c59897a21dfb1e677529ee5f0e`). The paper's text also names Zambia registration NCT 04800055, which was not among the cached registry sources and was not checked.

The paper's stated primary outcomes are clinical malaria incidence among children (primary epidemiological outcome) and parity of the dominant vector (primary entomological outcome). The trial arms are described in Table 1: 70 clusters in Kenya, 76 in Mali and 70 in Zambia, which sum to 216 clusters, matching the intention-to-treat cluster count printed in Table 2. The text reports 6981 person-years of follow-up for clinical incidence and 19443 Anopheles for parity; both totals are compared against the table cells below.

Figures were present in the source (2 figure entries and supplementary material), but no figure image was read for this audit. Every value in this report is either printed in the JATS tables or text, or derived from those printed values by the computation described in each section.

## Audited Claims & Verbatim Quotes

The audited claims are the ratio estimates with confidence intervals and p-values in Table 2 (individual participant data models, crude and adjusted, intention-to-treat and per-protocol) and Table 3 (dose-response models of clinical incidence on ATSB density). Quotes were extracted with the repository quote tool and are verbatim from the JATS source.

Table 2, adjusted and crude clinical incidence, ITT: "Clinical incidence (primary) ITT 216 0.97 (0.83-1.13) 0.663 213 0.97 (0.84-1.12) 0.702".

Table 2, adjusted parity, ITT: "Parity (primary) ITT 64 1.54 (0.91-2.60) 0.109 63 1.44 (0.83-2.48) 0.191".

Results text, coverage-adjusted cluster density: "IRR 0.93, 95% CI 0.88-1.00, p = 0.041".

Abstract, intact coverage-adjusted cluster density: "IRR 0.81, 95% CI 0.74-0.89, p < 0.001".

Results text, pooled estimates: the pooled IRR for clinical incidence is printed as 0.91 with a 95% CI of 0.82 to 1.02, and no p-value is printed for it. The pooled estimate was therefore not used as a ratio check.

Methods, model families: "Models used a Poisson structure for count outcomes (clinical incidence, vector abundance, landing rate), and a Binomial structure for binary outcomes (parity, sporozoite positivity)."

## Deterministic Forensic Verification

Precheck reported 5 tables, 2 figures, 2 NCT identifiers, one supplement and no retraction, expression of concern, or prior-scrutiny flag. Precheck did not flag any ratio or confidence-interval inconsistency.

Ratio screen. All 36 ratio rows in Tables 2 and 3 (24 in Table 2, 12 in Table 3) were screened locally. For each row the log-scale midpoint of the printed confidence interval was compared with the printed ratio, the z statistic and two-sided p were derived from the printed interval, and the p-value range was computed over the rounding box (each printed ratio and bound varied by plus or minus 0.005). Printed p-values fell inside the rounding-box range in 33 of the 34 rows that carry a numeric p; the exception is the crude per-protocol abundance row (discrepancy 3 below). The two rows that print p below 0.001 are consistent with the derived values and are not counted. Five rows were sealed as kernel checks: chk-1 (adjusted ITT clinical incidence), chk-2 (crude ITT clinical incidence), chk-3 (adjusted ITT parity), chk-4 (coverage-adjusted cluster density, all arms) and chk-5 (intact coverage-adjusted cluster density, all arms). The five sealed checks are the substantive checks for this paper; each uses a distinct printed statistic and its own confidence interval, and each has a width above 0.05 on the log scale.

Count reconciliation. The following count sums reconcile with printed counts and are listed for transparency. They are not counted as substantive checks because they carry no printed percentages. Trial clusters 70 + 76 + 70 = 216 matches the ITT cluster count in Table 2. Entomological surveillance clusters 16 + 28 + 20 = 64 match the parity cluster count in Table 2. Table 2 adjusted counts are 3 clusters below the ITT counts (216 to 213), consistent with the footnote on the three Zambian clusters without baseline incidence. The per-protocol counts are 15 clusters below ITT in both the crude and adjusted models (216 to 201; 213 to 198). The Kenya subgroup counts in the text (13 and 5 intervention and control clusters with An. funestus predominant; 22 and 30 with An. gambiae predominant) sum to 70, matching the 70 Kenyan clusters.

Discrepancies seen and not counted. These are listed under the rules for uncounted discrepancies and are not sealed as findings.

1. Person-years. The text states 6981 person-years of follow-up for clinical incidence. The Table 1 cell values for person-years are 1445.3, 3701.4 and 1835.8. Their derived sum is 6982.5, a difference of 1.5 from the printed total. Each site value is printed to one decimal place, so rounding of the three cells can account for at most 0.15. The text total contradicts the cells, and the difference is treated as a single-figure discrepancy that is not counted.
2. Mosquitoes dissected for parity. The Abstract states 19443 Anopheles for parity assessment. The Table 1 cell values for vectors dissected are 6457 (Kenya), 9845 (Mali) and 3131 (Zambia). Their derived sum is 19433, a difference of 10 from the printed total. Not counted, for the same reason as item 1.
3. Crude per-protocol abundance. The printed p of 0.441 for the crude per-protocol abundance row (ratio 0.80, CI 0.47 to 1.39) lies just outside the rounding-box range of 0.4007 to 0.4389. The exact derived p is 0.420. The miss is 0.002 and the printed p is not significant at 0.05 under either value, so it is not counted.
4. Repeated value tuples in Table 3. The local density row for the ATSB arm (6048 children, 106 clusters) and the all-arms local density row (12601 children, 213 clusters) both print a ratio of 0.99 with CI 0.97 to 1.01, with p-values of 0.536 and 0.407. The intact coverage-adjusted local density rows for the two populations both print 0.96 (0.93 to 1.00) with p 0.029. These value tuples repeat, but the child and cluster counts differ, so the whole rows are not duplicated and no cloned-row finding is made.
5. Children in Table 3. The Table 1 cohort counts sum to 13296 (2869, 5933 and 4494). Table 3 reports 13118 children for cluster-level density and 12601 for local density, and the caption does not state the reason for the difference. Not counted, because no missingness rule is printed.

Rows near a threshold. The following rows sit close to a decision threshold or to the null value and are listed for the reader. Table 3, coverage-adjusted cluster density (all arms), IRR 0.93 with CI 0.88 to 1.00 and p 0.041: the upper bound is 1.00, and the rounding box for p spans 0.0091 to 0.0572, so the printed decision at 0.05 cannot be fixed from the rounded inputs. Table 3, coverage-adjusted cluster density (ATSB arm), IRR 0.91 with CI 0.83 to 0.99 and p 0.025: the derived p is 0.036 and the rounding box spans 0.0179 to 0.0631. Table 3, intact coverage-adjusted local density (all arms and ATSB arm), IRR 0.96 with CI 0.93 to 1.00 and p 0.029: the derived p is 0.0275 and the rounding box spans 0.0037 to 0.0922. Table 3, coverage-adjusted local density (ATSB arm), IRR 1.00 with CI 0.97 to 1.02 and p 0.715: the ratio sits at the null value.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram summarizes the verification path: printed values are taken from the JATS tables and text, the ratio and rounding checks are computed deterministically, and the text-to-table count reconciliations are compared separately.

For the five sealed checks, the derived values were recomputed from the printed ratio and confidence interval only. For chk-1, the log-scale midpoint is 0.9699 and the derived p is 0.678, against a printed 0.702. For chk-2, the midpoint is 0.9685 and the derived p is 0.699, against a printed 0.663. For chk-3, the midpoint is 1.4347 and the derived p is 0.192, against a printed 0.191. For chk-4, the midpoint is 0.9381 and the derived p is 0.026, against a printed 0.041. For chk-5, the midpoint is 0.8115, the derived z is -4.475, and the printed bound below 0.001 is consistent with the derived value.

The differences between derived and printed p-values in chk-1, chk-2 and chk-4 are within the rounding boxes of the printed ratio and bounds, and the rounding-box test did not contradict any printed decision for the sealed rows. The paper's own sensitivity analyses (negative binomial models) are described in the text and were not recomputed. The paper's model-based standard errors are not printed, so the derived standard errors are a normal approximation from the printed interval and are not the authors' model variances. This approximation is the most likely reason the derived p-values differ from the printed ones, and it is stated here rather than treated as a finding.

The sensitivity of the mechanism conclusions to rounding was tested by the rounding box. Changing each printed ratio or bound by 0.005 moved the derived p-value across the 0.05 threshold for four rows only: the coverage-adjusted cluster rows (all arms and ATSB arm) and the intact coverage-adjusted local rows (all arms and ATSB arm). No other row changed decision under the rounding box.

## Falsification Checks & Alternative Explanations

The methods quote for the Poisson families, used for chk-1, chk-2, chk-4 and chk-5, and the Binomial family, used for chk-3, are the sentences shown in the Audited Claims section. Those families match the outcomes they were applied to, so the model-family assumption used in the derived check is the one the paper states.

The principal alternative explanation for the small differences between derived and printed p-values is the normal approximation described above. A second alternative is that the printed p-values come from the mixed-effects model with a country fixed effect and a cluster random effect described in the Methods, which the derived values here do not use. Neither alternative changes a printed decision, and neither was treated as a finding.

The trial-level and text-level count differences in the discrepancy list may reflect data cleaning or exclusions that the paper does not describe in the printed text. The paper does not state an exclusion for the person-year or mosquito totals, so the discrepancies stand as uncounted observations for the authors to clarify.

Subgroup analysis by primary vector in Kenya reports IRR 1.71 with CI 1.08 to 2.70 and p 0.021 for An. funestus predominant clusters. This subgroup estimate is post-hoc and was not included among the sealed checks. The cluster counts in that subgroup reconcile with the Kenyan total of 70, as stated above.

## Limitations & Scope of Verdict

The verdict covers five ratio checks sealed by the deterministic kernel and the local screen of 36 ratio rows. It does not assert that the trial results are correct or incorrect. It states that the printed ratios, confidence intervals and p-values are internally consistent within their rounding limits for the five sealed rows, and that the screened rows do not contradict one another under the rounding box.

The audit did not read figure images, so no value taken from a figure is used. The supplementary appendices (Table A and Table B in the S1 Appendix, and the coefficient of variation estimates) were not available in the cached source and were not checked. The Zambian registration NCT 04800055 was not fetched. The pooled random-effects estimates in the Results text carry no printed p-value and were not used as ratio checks.

The two text totals that differ from the table cells (6981 person-years and 19443 mosquitoes) are reported as uncounted discrepancies. They are not treated as findings because they are small, appear as single-figure disagreements between a text total and its cells, and the paper does not give a rule that would reconcile them. The verdict REPRODUCED_CLEAN is therefore limited to the five sealed checks, which meet the two-substantive-check minimum.
