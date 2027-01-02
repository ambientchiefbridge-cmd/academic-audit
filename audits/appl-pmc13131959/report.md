# Audit Report: Heterogeneous effects of nursing staff wages on turnover: evidence from U.S. nursing homes using an instrumental variable approach.

- Work ID: `appl-pmc13131959`
- Track: `applied-econ`
- DOI: `10.1093/geront/gnag030`
- PMCID: `PMC13131959`
- Journal: The Gerontologist

## Target Work & Canonical Source Anchors

- `pmc_pmc13131959` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13131959&retmode=xml` (SHA-256: see `source_snapshot.json`)

The article estimates how facility-level hourly wages for registered nurses (RN), licensed practical nurses (LPN) and certified nursing assistants (CNA) relate to annual staff turnover in U.S. nursing homes. The analytic file has 37,254 facility-year observations from 12,874 facilities for 2021 to 2023. The model is a fractional logit estimated by two-stage residual inclusion, with county-level average wages (excluding the index facility) as the instrument. The canonical source is the PMC JATS XML above. Its tables are Table 1 (descriptive statistics and facility ownership counts), Table 2 (second-stage average marginal effects) and Table 3 (ordinary least squares robustness estimates). The supplementary files were not retrieved. Figures were not present in the source, so no value in this report was read from an image.

## Audited Claims & Verbatim Quotes

Table 1 Panel B reports four ownership categories with counts and percentages, against a total of N = 37,254. The Results text gives the average marginal effects of wages on turnover: for RNs, "RN wages were not associated with RN turnover, AME = +0.013 percentage-point per $1 (95% CI −0.145 to +0.171, p = .873)"; for LPNs, "LPN wages were also not associated with LPN turnover, AME = −0.113 percentage-point per $1 (95% CI −0.347 to +0.122, p = .346)"; and for CNAs, AME = −0.350 (95% CI −0.592 to −0.107, p = .005). Table 2 prints the wage row as "Nursing staff wages per hour ($/hour) 0.010 (.904) −0.119 (.320) −0.350 (.005)".

The instrument diagnostics give first-stage coefficients with standard errors and absolute t statistics: "RN: −0.617 (SE 0.020), | t | = 30.10 ( F ≈ 906); LPN: −0.568 (SE 0.017), | t | = .77 ( F ≈ 1,140); CNA: −0.467 (SE 0.018), | t | = 26.38 ( F ≈ 696)". The residual exogeneity tests give χ2(1) = 0.71 with p = .401 (RN), 0.78 with p = .379 (LPN) and 2.87 with p = .090 (CNA). The Methods state that "we computed cluster-robust standard errors at the facility level for both the first-stage wage equations and the second-stage fractional-logit models."

## Deterministic Forensic Verification

The audit ran 9 sealed checks: 4 contingency checks (covering 4 printed percentages from the Table 1 ownership counts), 4 matched-value checks comparing the text with Table 2, and 1 regression-consistency check on the LPN first-stage statistic. Of these, 8 are recorded as mismatches and 1 reproduces.

Ownership percentages were recomputed as count divided by N = 37,254. Not-for-profit independent: 5,843 / 37,254 = 15.68%, printed 15.70%. Not-for-profit chain: 4,730 / 37,254 = 12.70%, printed 12.70%, reproduced. For-profit independent: 11,572 / 37,254 = 31.06%, printed 31.10%. For-profit chain: 15,109 / 37,254 = 40.56%, printed 40.50%. The four counts sum exactly to 37,254, so the categories form a complete partition. The three failing rows are sealed as separate checks, as each row is a separate printed value. The gaps are 0.02, 0.04 and 0.06 percentage points, each larger than the half-unit tolerance at two decimals (0.005). They are sealed at the lowest severity tier. All four printed percentages end in 0, which would fit values rounded to one decimal and shown with two. Under that reading the two independent rows would agree (15.7 and 31.1), but for-profit chain would still fail, because 40.56 rounds to 40.6.

The RN and LPN effects in the Results text differ from Table 2. For RNs the text gives +0.013 and Table 2 gives 0.010; the gap of 0.003 exceeds the combined half-unit tolerance of 0.001 at three decimals. For LPNs the text gives −0.113 and Table 2 gives −0.119, a gap of 0.006. Both mismatches are sealed. The p values beside them also differ and are sealed as two further checks: .873 in the text and .904 in Table 2 for RNs, and .346 and .320 for LPNs. The CNA effect matches in both places (−0.350), and its printed interval is internally consistent: the midpoint of −0.592 and −0.107 is −0.3495, and the interval implies z = 2.83 and two-sided p = .0047, which rounds to the printed .005.

The LPN first-stage |t| is printed as .77. The printed coefficient and standard error give −0.568 / 0.017 = 33.4, and the printed F of about 1,140 implies |t| of about 33.8 (√1140 = 33.76). The kernel reports a coefficient-standard-error-statistic mismatch. This check is sealed as a regression-consistency finding.

The RN and CNA first-stage |t| values were recomputed by hand: 0.617 / 0.020 gives 30.85 at the printed values and 30.1 to 31.7 across the rounding ranges, which contains 30.10. For CNAs, 0.467 / 0.018 gives 25.9, with rounding ranges of about 25.2 to 26.7, which contains 26.38. These two checks are not sealed. The kernel compares the statistic with sign, and the paper prints absolute values beside negative coefficients, so the kernel cannot test them as written. The printed F values equal the squared |t| values (30.10² ≈ 906 and 26.38² ≈ 696). The three residual χ2 p-values are consistent with their printed statistics at rounding: 0.71 gives p between 0.398 and 0.401, 0.78 gives p between 0.376 and 0.379, and 2.87 gives p between 0.090 and 0.091.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the RN effect, the two statements agree only if the printed values differ by at most 0.001 at three decimals. Equivalently, the text value of +0.013 would agree with a Table 2 value of 0.012 to 0.014, and the Table 2 value of 0.010 would agree with a text value of 0.009 to 0.011. The p-values move in the same direction: the text p of .873 and the Table 2 p of .904 correspond to different estimates, so the two values cannot both describe the same coefficient at the same standard error.

For the LPN effect, the gap is 0.006, so the two values agree only if one of them were printed as −0.112 to −0.114 (the text) or −0.118 to −0.120 (the table) instead. No printed statistic indicates which value the paper intends.

For the LPN first-stage statistic, a printed |t| of about 33 would reconcile with the coefficient, the standard error and the F value. The printed .77 would need a standard error of about 0.74 to be consistent with the coefficient, which the printed F value does not support. The counterfactual value is therefore a |t| of about 33.4 to 33.8, which matches both the coefficient-standard-error ratio and the F value. A value of 33.77 with its first two digits dropped would read .77, and 33.77 squared is about 1,140, the printed F. The paper does not confirm this.

The effect of each mismatch on the paper's conclusions is limited. The RN and LPN effects are not statistically significant in either place, and the CNA effect is the same in both places. The three ownership percentage differences do not affect any regression result.

## Falsification Checks & Alternative Explanations

For each sealed mismatch, the matched-context and alternative-explanation fields were completed. For the RN and LPN effects, the Results text says the AMEs come from the two-stage residual inclusion models and cites Table 2 for the full estimates. The robustness paragraph reports the RN value as "2SRI (0.010; p = .904)" and the LPN value as "2SRI −0.119; p = .320", which agree with Table 2 and not with the Results text. The alternative that the text reports a different specification is not supported by any printed statement.

For the ownership rows, the Table 1 Panel B note gives abbreviations only and no alternative denominator. The Methods state that descriptive statistics use frequencies and percentages for categorical variables, and the paper does not say that any ownership value is missing. The counts sum exactly to N, so a different denominator would have to be a subset that is not described. No single alternative denominator reproduces all three failing percentages at two decimals: the not-for-profit independent row needs about 37,205 to 37,228 and the for-profit chain row about 37,302 to 37,311, and these ranges do not overlap.

For the LPN first-stage statistic, the table footnotes and the Methods do not give a different definition of the statistic, and no alternative t value is printed. The Results text describes the statistic as |t|, and the F value is consistent with the larger figure.

Items observed and not sealed, with reasons:

- Table 1 Panel A payer-mix means (Medicare 13.55, Medicaid 55.01, private 31.57) sum to 100.13. Per-facility shares that sum to 100 would give means summing to 100, so the gap needs missing values on at least one payer variable. The paper does not report those counts, so the result is inconclusive.
- The RN and CNA first-stage |t| values were recomputed by hand and are consistent, but the kernel cannot take the printed absolute t beside a negative coefficient. Not sealed.
- The average marginal effects for most other Table 2 rows have no printed standard errors, so their p-values cannot be recomputed. Not sealed.
- The residual exogeneity tests are described in the text as Wald tests. Each printed p-value is consistent with its χ2 statistic at rounding, as set out above. Not sealed as a mismatch.
- The Discussion says for-profit chain facilities have the highest turnover rates. In Table 2 the adjusted effects are larger for for-profit independent facilities (2.473, 1.959 and 1.957, against 1.751, 0.986 and 0.735 for chains). The sentence does not say whether it means adjusted effects or raw rates, and raw rates by ownership are not printed, so this is inconclusive.
- The mean VIF of 1.71 (range 1.06 to 3.45) is not printed per variable, so it cannot be recomputed. Not sealed.
- The abstract describes the CNA coefficient as β, while the Results describe it as an average marginal effect in percentage points. The printed values are the same and the units are stated in the Results. No mismatch.

## Limitations & Scope of Verdict

This audit covers the printed text, Tables 1 to 3, and the Methods and Discussion statements in the canonical JATS XML. It does not cover the supplementary tables, which were not retrieved, or the underlying facility-level data, which the paper describes as publicly available from several federal sources but which were not downloaded. Average marginal effects and their p-values depend on model choices that are not printed, so the checks here test only internal consistency at printed precision. No result in this report depends on a figure image. The 8 sealed mismatches are recorded as FINDING_CONFIRMED, the three ownership percentages at tier 3 and the other five at tier 2, and are described as numeric disagreements in the printed values. None changes the reported direction of any effect or the significance status of the CNA result. This verdict applies only to the printed values recomputed above.
