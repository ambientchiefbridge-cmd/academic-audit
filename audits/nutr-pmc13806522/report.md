# Audit Report: Impact of Macronutrient Composition on Adiposity, Inflammation, and Cardiovascular Outcomes in Adult Female BPH/5 Mice.

- Work ID: `nutr-pmc13806522`
- Track: `nutrition-epi`
- DOI: `10.3390/nu18223799`
- PMCID: `PMC13806522`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc13806522` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13806522&retmode=xml` (SHA-256: `519fceed4ce326d52c21516c10e0f408463bd7f617d45cd01062e723d05aa83b`)

The target work compares two rodent diets, an omnivorous control diet (LD) and a soy-based diet (TK), in female mice of two strains, BPH/5 and C57BL/6. It reports body weight, cumulative food intake, fat depot weights, adipose gene expression, energy expenditure and cardiovascular measures. Results are given in running text as a pair of least squares means, a mean difference, a 95% confidence interval and a p-value. The article was received on 8 October 2026, accepted on 12 November 2026 and published on 15 November 2026. This audit is anchored to the open-access JATS XML in PubMed Central.

## Audited Claims & Verbatim Quotes

The audit examined the comparisons that the Results section reports in the form described above. Forty such comparisons were extracted from the text. The one that this audit reports as a finding concerns cumulative food intake on the soy-based diet: "whereas no significant differences were observed on the TK (225.0 ± 6.97 vs. 215.0 ± 6.97 g; mean difference 9.91 g; 95% CI 4.30 to 24.11 g; p = 0.17)". The three other food intake comparisons in the same paragraph are quoted in `proof.json` and serve as the reference for how the intervals were constructed.

## Deterministic Forensic Verification

The printed interval of 4.30 to 24.11 lies entirely above zero. A 95% interval that excludes zero corresponds to p below 0.05, yet the same sentence prints p = 0.17 and states that there was no significant difference. The interval's midpoint is 14.21, not the stated difference of 9.91.

The neighbouring comparisons show how the intervals were built. In each, the value after the plus-minus sign behaves as the standard error of the difference. The article does not print residual degrees of freedom, so the sealed checks use a normal reference with a tolerance of 0.6 g, which is wide enough to cover a small-sample t interval. Under that rule 39.12 with 6.97, 29.48 with 6.04 and 19.54 with 6.04 all fall within tolerance of their printed bounds. A t reference with 32 degrees of freedom (critical value 2.037) reproduces all three printed intervals to two decimals: 24.92 to 53.32, 17.18 to 41.78 and 7.24 to 31.84. Applying the same rules to 9.91 with 6.97 gives -3.75 to 23.57 under the normal reference and -4.29 to 24.11 with p = 0.16 under the t reference. The printed upper bound and p-value agree with the t result; the printed lower bound is more than 8 g away from either.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the lower bound is read as -4.30 in place of 4.30, the midpoint becomes 9.905, the interval includes zero, and every number in the sentence is mutually consistent. The simplest reading is therefore that a minus sign is missing from the lower bound. The result does not depend on the choice of 32 degrees of freedom: with 30 or 34 the recomputed lower bound is -4.32 or -4.25. The article's verbal conclusion for this comparison, that intake did not differ between strains on the soy-based diet, agrees with the recomputed interval and is not affected.

## Falsification Checks & Alternative Explanations

The quoted passage was compared with the publisher's HTML at mdpi.com, which prints the same bounds, so the value was not introduced during conversion to PubMed Central XML. The interval is in running text and has no table footnote that could redefine it. A one-sided or asymmetric interval would not explain the pattern, because the other intervals in the paragraph are symmetric two-sided intervals and this one becomes symmetric once the sign is restored. The 40 extracted comparisons were also screened for agreement between the stated difference and the interval midpoint, and this was the only one where they disagreed.

## Limitations & Scope of Verdict

The finding is a single printed value in one sentence and is most consistent with a typographical omission. It says nothing about the underlying data, which were not available to this audit, and nothing about intent. The screening of the other comparisons was limited to arithmetic agreement among printed numbers. One further difference is recorded in the examination inventory as inconclusive: for periovarian fat, the printed means of 104.0 and 58.07 mg differ by 45.93, while the stated mean difference is 45.52, which matches its interval midpoint. The printed numbers alone cannot show which value is misprinted or whether raw and model-based means are mixed. Figures, supplementary tables, the microbiome analysis and the primer sequences were not examined.
