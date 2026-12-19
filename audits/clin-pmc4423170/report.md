# Audit Report: Association between biomarkers of endothelial injury and hypocoagulability in patients with severe sepsis: a prospective study.

- Work ID: `clin-pmc4423170`
- Track: `clinical-trials`
- DOI: `10.1186/s13054-015-0918-5`
- PMCID: `PMC4423170`
- Journal: Critical care (London, England)

## Target Work & Canonical Source Anchors

The target is a 2015 prospective sub-study published in Critical Care (DOI 10.1186/s13054-015-0918-5, PMCID PMC4423170). It examines 184 adults with severe sepsis who were enrolled from March 2010 to November 2011 in two Danish intensive care units, as a protocol amendment to the 6S fluid trial registered as NCT00962156. The analysis is cross-sectional at baseline: single pre-intervention endothelial biomarkers were regressed on thrombelastography (TEG) and functional fibrinogen (FF) variables. The paper reports a median age of 67 years, 55% male sex, and a median SOFA score of 8.

The canonical anchors are the PMC JATS XML and the ClinicalTrials.gov record listed above. All verification in this bundle reads the JATS XML. The registry JSON was cached during precheck, but no registry_diff check was sealed, so no registration comparison is claimed here. The precheck found two tables, one figure, one NCT identifier, and no retraction or prior-scrutiny flags.

## Audited Claims & Verbatim Quotes

The central claim is that single time-point markers of endothelial damage, and to a lesser degree activation, are independently associated with whole-blood hypocoagulability on TEG. The sealed checks do not test that causal or independence claim. They test whether the printed counts, percentages, coefficients, standard errors, and t values reproduce arithmetically.

The following short verbatim fragments were extracted with the quote tool and anchor the sealed checks. The trial-site split reads "n = 140 (76%) at Rigshospitalet, n = 44 (24%)". The fluid split reads "89 (48%) were allocated". The TEG MA categories read "23 (13%), 90 (49%) and 71 (39%)". The FF MA categories read "35 (19%), 94 (51%) and 55 (30%)". The coefficient table caption reads "Regression coefficients (β) with standard errors (SE), t and P values".

Three further fragments were quoted for discrepancies recorded below. The septic-shock count reads "had septic shock (n = 156 (86%))". The Table 1 lysis row reads "65 (36%)".

## Deterministic Forensic Verification

Thirteen checks were sealed, all with the verdict REPRODUCED_CLEAN, which requires at least two substantive checks; the bundle has thirteen. Four are count-sum reconciliations in the text: the trial-site split, the fluid-group split, the TEG MA categories, and the FF MA categories. Each sums to the 184 analysed patients with zero declared exclusions, using the supplement_conservation denominator mode. The recomputed shares are 76.09% and 23.91% for the site split, 48.37% and 51.63% for the fluid split, 12.50%, 48.91% and 38.59% for the TEG MA categories, and 19.02%, 51.09% and 29.89% for the FF MA categories. Every printed percentage reproduces under rounding, with the TEG MA value of 12.50% sitting exactly on the half-unit boundary. Because the four splits are sibling variables of the same analysed cohort, the same conservation check was run on each, and none failed.

Nine rows of the coefficient table (Table 2) were sealed as regression_consistency checks, using the printed beta, SE, and t. The kernel was run on all 53 printed coefficient rows across the univariate block and the three backwards multivariate models. Forty-eight rows were feasible under the kernel's rounding tolerance and five were not. The sealed checks use only the printed beta, SE, and t, because the residual degrees of freedom are not printed and a P-value comparison would need an assumed df. As a sensitivity observation outside the sealed set, the printed P values of the nine sealed rows were compared with the implied t at the assumed df (182 for the univariate block and 180 for the multivariate block) and at df 170; the comparison passes within rounding at both values for every row. For example, the univariate syndecan-1 TEG R-time row gives an implied t of 3.417 and a two-sided P of 0.00078, against the printed 0.001. The remaining 39 feasible rows were left unsealed so that each sealed check tests a distinct statistic.

Table 1 percentages on the n (%) rows were also recomputed from the stated denominator of 184: 101 (54.9%), 39 (21.2%), 72 (39.1%), 98 (53.3%), 113 (61.4%), 119 (64.7%), 64 (34.8%), and 52 (28.3%) reproduce to the printed whole numbers. These single-proportion rows were not sealed because they do not form a count-sum reconciliation. The Table 1 medians and IQRs cannot be recomputed from the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarises the mechanism the paper proposes and the statistics the sealed checks touch. Endothelial markers enter the regression as predictors, and the TEG and FF variables are the outcomes. The sealed checks verify the arithmetic linking each printed coefficient, its SE, and its t value, not the biological pathway.

For the rows the kernel flagged, the counterfactual values below were computed from the printed coefficient and SE. In the syndecan-1 model, the Owren type PT cell for FF MA (beta 0.86, SE 0.23) gives an implied t of 3.739, with a rounding range of 3.638 to 3.844. The printed t of 3 would need the SE to be at least 0.246 for the implied t to fall at or below 3.5. In the protein C model's Owren TEG R-time cell (beta -0.26, SE 0.19), the implied t is -1.368, with a range of -1.432 to -1.308, while the printed t is -2. A printed t of -2 would require an SE between 0.104 and 0.173, and the thrombomodulin model's same cell gives SE 0.12, which lies inside that range.

For the printed FF cells for the thrombomodulin and protein C models (beta 3.35, SE 0.21), the implied t is 15.952 with a range of 15.558 to 16.366, against a printed t of 17. A printed t of 17 would need an SE at or below 0.203. For the thrombomodulin model's SOFA R-time cell (beta 0.28, SE 0.08), the implied t is 3.500, against a printed t of 2. No rounding of beta and SE brings the implied t below 3.235.

The sensitivity analysis therefore shows that the sealed rows are robust to the df assumption, and that the flagged cells differ from their printed values by amounts that rounding of beta and SE cannot absorb.

## Falsification Checks & Alternative Explanations

The falsification fields required for REPRODUCED_CLEAN were completed for all thirteen checks by quoting the methods and table footnote. Several alternative explanations were considered for the flagged cells. A residual-df assumption cannot account for the integer-t misses, because the comparison between beta over SE and the printed t does not depend on df. A different denominator explains the septic-shock mismatch described below, but that explanation relies on an exclusion the paper does not state, so the discrepancy is recorded and not sealed.

The following discrepancies were observed and are recorded here, outside the sealed check set:

1. Table 1, Ly30 > 0%: the printed 65 (36%) corresponds to 65 of 184, which is 35.33%. The printed value misses the rounding bound [35.5, 36.5) by 0.17 point, which is under the 0.2-point threshold. The count 65 of 183 (35.52%) would reproduce, but the paper does not state a different denominator for this row.
2. Text, septic shock: 156 (86%) gives 84.78% of 184, against a rounding bound of [85.5, 86.5), a miss of 0.72 point. The printed percentage implies a count of 158 (85.87%) or 159 (86.41%). The count 156 of 181 (86.19%) reproduces, but only under an unstated exclusion of three patients. This mismatch disappears under an undisclosed denominator, so it is not a sealed finding.
3. Table 2, univariate syndecan-1 TEG angle: the SE is printed as "(091)" and the t is printed unsigned as 3 while beta is -3.06. Reading the SE as 0.91 gives beta over SE of -3.363, consistent with a t of -3.
4. Table 2, thrombomodulin model, SOFA TEG R-time: beta 0.28 with SE 0.08 implies t 3.500, but the printed t is 2 with P below 0.001. The same variable's cells in the other two models are 3 and 4, so the printed 2 contradicts both the row and its siblings.
5. Table 2, protein C model, Owren TEG R-time: SE 0.19 implies t -1.368, against printed t -2 and P 0.031. The thrombomodulin model's identical cell has SE 0.12, which reproduces the printed t.
6. Table 2, syndecan-1 model, Owren FF MA: beta 0.86 with SE 0.23 implies t 3.739, against printed 3, a miss of 0.14 units. The printed P of 0.001 is also higher than the roughly 0.0002 implied by t 3.74. The significance decision is unchanged.
7. Table 2, thrombomodulin and protein C models, P-fibrinogen FF MA: beta 3.35 with SE 0.21 implies t 15.952, against printed 17, a miss of 0.13 units.
8. The P-fibrinogen TEG angle cell, 1.26 (0.44) with P 0.004, is identical across all three multivariate models. This is one repeated cell, not a duplicated row, and is recorded for the reader.

The text's correlation coefficients and their r-squared values were spot-checked by hand for thirteen pairs. Each pair is arithmetically compatible under rounding, including the narrow windows for the lactate and platelet pairs. The correlation checks were not sealed as nhst checks. The text's PAI-1 confidence intervals give implied t values of -2.8 for TEG MA and -5.167 for FF MA, consistent with the printed P values of 0.006 and below 0.001.

## Limitations & Scope of Verdict

The verdict covers arithmetic reproduction of the printed counts and regression statistics only. It makes no claim about causality, confounding, the validity of the biomarker assays, or the appropriateness of the chosen regression models. The paper is observational and cross-sectional at baseline, and the authors state that causality cannot be established.

Three limits constrain the sealed set. The residual degrees of freedom are not printed, so the regression checks rest on stated df assumptions and the sensitivity range reported above. The regression t values are printed as integers, which makes each row's test coarse, so each sealed check is substantive only in the narrow sense that its SE and t are printed. The precheck found no supplementary files, and no figure values were read off images. Figure 1 was not used in any sealed check.

No registry_diff or nhst check was sealed. The verdict therefore does not address the registered endpoints or the timing of registration. The Table 1 medians and IQRs, the Table 2 multivariate model selection procedure, and the Figure 1 quartile summaries remain outside the verified scope.
