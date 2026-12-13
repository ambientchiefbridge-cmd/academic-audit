# Audit Report: Gender differences in developmental dyscalculia depend on diagnostic criteria

- Work ID: `educ-pmc4461157`
- Track: `education-policy`
- DOI: `10.1016/j.learninstruc.2013.02.004`
- PMCID: `PMC4461157`
- Journal: Learning and Instruction (2013)

## Target Work & Canonical Source Anchors

- `pmc_pmc4461157` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4461157&retmode=xml` (SHA-256: `dd7ccc4fb8d4a2fd9ef6c17a88afa4bad046d743f80aba78e2b26fe200c5823a`)

Devine, Soltesz, Nobes, Goswami, and Szucs (2013) investigated developmental dyscalculia (DD) prevalence and gender ratios in a UK cross-sectional sample of 1,004 primary school children (526 boys and 478 girls, aged 7 years 4 months to 10 years 1 month; Year 3 `N = 806`, Year 4 `N = 198`) tested on standardized mathematics (MaLT) and reading (HGRT-II) assessments. The manuscript was received 2012-07-31, accepted 2013-02-27 (211-day turnaround), and published in October 2013. All statistical checks in this audit anchor directly to the canonical PMC Open Access JATS XML (`PMC4461157`) and the embedded Figure 2 and Figure 5 image records from the same canonical archive.

## Audited Claims & Verbatim Quotes

We audited 14 statistical claims spanning Section 2 (Method), Section 3 (Results), and Figure 2. Representative Gate-A-verified quotes from the canonical XML include:

> "2.1 Sample We tested 1004 children (526 boys and 478 girls) ages 7 years 4 months-10 years 1 month attending Year 3 ( N = 806 mean age = 8:1) and Year" (`.//sec[@id='sec2.1']`)

> "scores along the distributions were sorted into seven bins, and bin counts were compared by two-sample chi-square tests. The tests were adjusted for unequal sample sizes between boys and girls. The two-dimensional (mathematics × reading) distribution of scores" (`.//sec[@id='sec2']`)

> "end and more girls than boys at the upper end of the reading scores distribution, χ 2 (1, N = 83) = 5.6, p = 0.036 and χ 2 (1, N = 64) = 5, p = 0.051." (`.//sec[@id='sec3']`)

> "with average mathematics (90-100, 100-110) and with high reading scores (130-140), χ 2 (1, N = 8) = 4.7, p = 0.06, χ 2 (1, N = 23) = 7.6, p = 0.002, and there was a trend for more boys with slightly higher than average (110-120) reading and high mathematics scores (130-140), χ 2 (1, N = 5) = 4.5, p = 0.068." (`.//sec[@id='sec3']`)

> "than mathematics scores while more boys had higher mathematics than reading scores, χ 2 (1, N = 533) = 6.81 and χ 2 (1, N = 442) = 6.82, p = 0.018 for both." (`.//sec[@id='sec3']`)

> "reading discrepancy scores differed between girls and boys (girls: -4.98(0.7), boys: 0.29(0.7); F (1,998) = 25.2, p < 0.001; see Fig. 3 A)." (`.//sec[@id='sec3']`)

> "cutoff combinations of the discrepancy scores, χ 2 (1, N = 76) = 11.7, p = 0.0012, χ 2 (1, N = 173) = 4.8, p = 0.046, χ 2 (1, N = 82) = 24.6, p < 0.001, except for a discrepancy of maths-reading of 1.5 SD which approached significance, χ 2 (1, N = 28) = 4.2, p = 0.081." (`.//sec[@id='sec3']`)

In addition, Section 4.1 states that "significantly more girls than boys could be defined as having DD using a discrepancy threshold of 1 SD (55 girls vs. 24 boys) or 1.5 SD (110 girls vs. 78 boys)", which transposes the 1 SD (`N = 173`) and 1.5 SD (`N = 76`) thresholds from Section 3.2.2 and reports totals (`79` and `188`) that differ from the counts in Section 3.2.2 (`76` and `173`).

## Deterministic Forensic Verification

Running the deterministic `nhst` and `contingency` verifiers across the 14 audited tests yields 10 confirmed discrepancies and 4 clean baseline reproductions:

1. **Five decision-flipping p-value mismatches (`DECISION_P_MISMATCH`)**:
   - Reading upper bin (130-140, `N = 64`): `chi2(1) = 5.0` gives exact `p = 0.02535` (`< 0.05`), whereas the text reports `p = 0.051` (`> 0.05`). Notably, Figure 2B marks this bin with a significance asterisk, consistent with `p = 0.02535` rather than `0.051`.
   - 2D bin (90-100 maths, 130-140 reading, `N = 8`): `chi2(1) = 4.7` gives exact `p = 0.03016` (`< 0.05`), whereas the text reports `p = 0.06` ("a trend").
   - 2D bin (130-140 maths, 110-120 reading, `N = 5`): `chi2(1) = 4.5` gives exact `p = 0.03389` (`< 0.05`), whereas the text reports `p = 0.068` ("a trend").
   - Discrepancy `M - R > 22` (1.5 SD, `N = 28`): `chi2(1) = 4.2` gives exact `p = 0.04042` (`< 0.05`), whereas the text reports `p = 0.081` ("approached significance").
   - 2D bin (100-110 maths, 130-140 reading, `N = 23`): Figure 2C and 2D report within-gender percentages of `1.7%` for boys (`9 / 526 = 1.711%`) and `2.9%` for girls (`14 / 478 = 2.929%`), which sum to `9 + 14 = 23`. Evaluating the resulting `2 x 2` table `[[9, 517], [14, 464]]` yields uncorrected Pearson `chi2(1) = 1.6593` (`p = 0.19769`), Yates `p = 0.28150`, Fisher exact `p = 0.21200`, and unequal-`N` proportion `chi2(1) = 1.6213` (`p = 0.20291`). None of these tests approach significance, contradicting the reported `chi2(1, N = 23) = 7.6, p = 0.002`.

2. **Four non-flipping chi-square p-value drifts (`MINOR_NHST_DRIFT`)**:
   - Reading lower bin (`N = 83`, `chi2 = 5.6`): exact `p = 0.01796` vs. reported `p = 0.036`.
   - Negative discrepancy shift (`N = 533`, `chi2 = 6.81`): exact `p = 0.00906` vs. reported `p = 0.018`.
   - Positive discrepancy shift (`N = 442`, `chi2 = 6.82`): exact `p = 0.00901` vs. reported `p = 0.018`.
   - Discrepancy `M - R < -15` (`N = 173`, `chi2 = 4.8`): exact `p = 0.02846` vs. reported `p = 0.046`.

3. **One ANOVA degrees-of-freedom mismatch (`DF_SAMPLE_SIZE_MISMATCH`)**:
   - Both the `2 x 2` mixed ANOVA (`domain x gender` interaction) and the 2-group between-subjects ANOVA on discrepancy scores (`N = 1,004`, `526` boys and `478` girls) have expected error degrees of freedom `df2 = N - 2 = 1,002`. The reported `F(1, 998) = 25.2` implies `N = 1,000`, leaving 4 observations unaccounted for.

4. **Four clean baseline checks (`REPRODUCED_CLEAN`)**:
   - Mann-Whitney `Z = 1.95` (`p = 0.05118` vs. reported `p = 0.051`), Mann-Whitney `Z = -3.31` (`p = 0.00093` vs. `p < 0.001`), Pearson `r = 0.626` (`df = 1,002`, `p < 0.001`), and discrepancy `M - R > 15` (`chi2 = 24.6`, `p = 7.06e-7` vs. `p < 0.001`) reproduce cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across eight distinct 1-df chi-square tests (`stat = 4.2, 4.5, 4.7, 5.0, 5.6, 6.81, 6.82, 11.7`), the reported p-values (`0.081, 0.068, 0.06, 0.051, 0.036, 0.018, 0.018, 0.0012`) match `2 * (1 - chi2.cdf(stat, 1))` (`0.08085, 0.06779, 0.06033, 0.05069, 0.03592, 0.01813, 0.01803, 0.00125`) to every reported decimal place. Because a 1-df chi-square statistic (`chi2 = Z^2`) already pools both tails of the underlying normal deviate, multiplying its upper-tail probability by 2 double-counts the tails and inflates every p-value by a factor of 2. Removing this factor flips four conclusions from non-significant (`p = 0.051` to `0.081`) to statistically significant (`p = 0.0253` to `0.0404`).

For the 2D `100-110` maths by `130-140` reading cell (`N = 23`), reproducing `chi2 = 7.6` would require an extreme split such as `5` boys (`0.95%`) vs. `18` girls (`3.77%`, `chi2 = 8.66`), which contradicts the `1.7%` (`9` boys) and `2.9%` (`14` girls) cell labels in Figure 2C and 2D. For the ANOVA, `df2 = 998` requires `N = 1,000`, whereas the stated sample requires `df2 = 1,002`.

## Falsification Checks & Alternative Explanations

We tested benign explanations before classifying any discrepancy:

1. **Multiplicity correction (Bonferroni/Holm)**: Could the `2x` multiplier reflect a 2-test Bonferroni adjustment? No multiplicity correction is mentioned anywhere in Section 2.4. Moreover, the `2x` factor appears uniformly across 7-bin reading tests (Bonferroni factor would be `7`, giving `p = 0.177` for `chi2 = 5.0`), `7 x 7 = 49`-cell 2D bin tests (Bonferroni factor `49`), 2-bin discrepancy shift tests, and 4-cutoff discrepancy tests (`4`, giving `p = 0.162` for `chi2 = 4.2`). In addition, Figure 2B retains an asterisk on the `130-140` reading bin, confirming the un-doubled `p = 0.0253 < 0.05` was treated as significant when plotting.
2. **Yates's correction or Fisher's exact test**: For `N = 64` (`chi2 = 5.0`, e.g., `25` boys vs. `39` girls), both Yates (`p = 0.0378`) and Fisher exact (`p = 0.0284`) remain `< 0.05` and do not produce `0.051`. For `N = 5` (`5` boys vs. `0` girls), Fisher exact gives `p = 0.0631` and Yates `p = 0.0914` (with Yates `chi2 = 2.85`, not `4.5`), whereas `2 * (1 - chi2.cdf(4.5, 1)) = 0.06779` equals the reported `0.068`. For `N = 23` (`9` vs. `14`), Pearson, Yates, Fisher exact, and unequal-`N` proportion tests all yield `p >= 0.1977`.
3. **Disclosed exclusions or missingness**: A full-text search of `PMC4461157_fullText.xml` for `missing`, `absent`, `exclud`, `drop`, `attrit`, `remove`, and `1000` returned zero matches, and the Abstract states that all 1,004 children completed both assessments.

## Limitations & Scope of Verdict

This audit relies exclusively on the canonical PMC JATS XML and its linked Figure 2 and Figure 5 images; individual-level raw test scores were not deposited alongside the article. Consequently, the audit verifies internal arithmetic, contingency counts reconstructed from Figure 2C and 2D percentages, and analytical p-value and degrees-of-freedom consistency, but cannot directly re-compute the Mann-Whitney `U`, Pearson `r`, or `F = 25.2` statistics from participant-level records. All verdicts describe observable numerical discrepancies under standard analytical definitions and do not speak to intent or study design beyond the audited statistical outputs.
