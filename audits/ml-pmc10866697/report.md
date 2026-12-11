# Audit Report: Single-neuronal elements of speech production in humans.

- Work ID: `ml-pmc10866697`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-023-06982-w`
- PMCID: `PMC10866697`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc10866697` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10866697&retmode=xml` (SHA-256: `0c3d257c6ad7a5c32804a8cc53397ef2fdd83f5969e35d16edbfa7dab2e1ff9c`)

The target study records single-neuron activity from the language-dominant prefrontal cortex of participants undergoing intraoperative Neuropixels recording during deep brain stimulator implantation. The results text states that 272 putative neurons were recorded across five participants, and that the participants produced 4,263 words in total. This audit used only the JATS XML body text from the canonical source above. Supplementary files, source data, and the code repositories linked in the methods were not analysed.

## Audited Claims & Verbatim Quotes

The audit covered four printed inferential statistics and one printed word-count summary. Each is quoted from the cached JATS XML through the verified quote tool.

- Word length by sex: "three-way analysis of variance, F (1,4257) = 1.78, P = 0.18"
- Word length by diagnosis: "underlying diagnosis (essential tremor versus Parkinson’s disease; F (1,4257) = 0.45, P = 0.50)"
- Interword intervals, ON score: "F (1,3291) = 14.9, P = 1.1 × 10 -4 for ON score"
- Prefrontal depth, chi-square for places and manners: "one-sided χ 2 test (2) = 0.7 and 5.2, P > 0.05, for places and manners of articulation, respectively"
- Words per participant: "the participants produced 4,263 words for an average of 852.6 ± 273.5 (s.d.) words per participant (range 406-1,252 words)"

## Deterministic Forensic Verification

Five checks were run and each reproduced its printed value. Four are `nhst` checks and one is a `sprite_milp` bounded-distribution check.

Printed values are the statistics, degrees of freedom, p-values and the participant count quoted above. Derived values are the recomputed tail probabilities, the rounding bounds on each statistic, the mean of 4,263 words over five participants (852.6, which equals the printed mean), and the feasibility result. No value in this audit was read off a figure image.

The chi-square check recomputes p = 0.0743 from chi-square(2) = 5.2, which satisfies the printed "P > 0.05". Rounding the printed statistic to plus or minus 0.05 gives p between 0.0724 and 0.0762, so the inequality holds across the whole interval.

The sex F-test recomputes p = 0.1822 from F(1, 4257) = 1.78. Across the rounding interval for the statistic, p lies between 0.1816 and 0.1828, which rounds to the printed 0.18. The diagnosis F-test recomputes p = 0.5024 from F(1, 4257) = 0.45. Across its rounding interval, p lies between 0.5000 and 0.5048, which rounds to the printed 0.50.

The ON-score F-test recomputes p = 1.155 × 10^-4 from F(1, 3291) = 14.9. Across the rounding interval of the statistic, p lies between 1.125 × 10^-4 and 1.186 × 10^-4. The printed 1.1 × 10^-4 is consistent with the lower part of that interval.

The word-count check tests whether any integer distribution on the range 406 to 1,252 with five observations can produce a mean of 852.6 and a sample standard deviation of 273.5. The certificate was CONTINUOUS_BOUNDS_SATISFIED_WIDE_GRID, and the maximum attainable standard deviation under those bounds is 472.19, so the printed value is feasible. This check tests feasibility only and does not establish that the printed values were the actual data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for the four p-value checks. No counterfactual value was needed, because each printed statistic reproduced within its printed rounding. The sensitivity of each recomputed p-value to the rounding of its statistic is given in the verification section above.

One discrepancy was observed but not counted. The caption of the figure reporting depth distributions gives p = 3.0 × 10^-11 for the manners chi-square. The text gives chi-square(4) = 52.2 for the same comparison. Recomputing from 52.2 gives p = 1.25 × 10^-10, with a rounding interval of 1.22 × 10^-10 to 1.28 × 10^-10. The printed caption value is therefore about four times smaller than the value that the printed statistic gives. The decision reported in the text (P < 0.01) holds under either value. The verification tool compares p-values with an absolute tolerance, so a difference of this size at a magnitude near 10^-10 is not flagged, and the check was not included in the verdict.

## Falsification Checks & Alternative Explanations

Each check was given a methods or results quote that names its test. A reproduced p-value is consistent with the printed statistic and degrees of freedom, but it does not test the model that produced the statistic. The text does not state whether the F-tests use Type I, II or III sums of squares. The degrees of freedom match a residual df of 4,257 for a total of 4,263 words, which is consistent with a model of six parameters, but the parameter count was not stated and was not assumed.

The chi-square tests are described as one-sided. A chi-square statistic is conventionally upper-tailed, so the recomputation used the upper tail only. No two-sided alternative was computed.

The word-count check was run with the sample standard deviation convention. The population convention was not run, so the result under that convention is not reported.

The sex and diagnosis tests use the same degrees of freedom, which is what a single model would produce. Alternative explanations such as separate models for each factor would give different denominators, and the text does not say which was used. The verdict therefore covers the printed numbers only.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five verified checks: four nhst recomputations and one bounded-distribution feasibility check. It means that the printed statistics, degrees of freedom and p-values are internally consistent and that the participant word-count summary is feasible. It does not assess whether the neuronal decoding, GLM classifications, or spatial and syllable analyses were performed correctly. Those analyses depend on raw spike data, Kilosort output, and the code in the linked repositories, none of which was analysed here.

The one caption p-value discrepancy described above was not counted. The verdict does not depend on it, but it is reported so that readers can check the figure legend against the text. The word-count check is a feasibility test with wide bounds and cannot detect small errors in the printed mean or standard deviation.

No figure image was read, no supplementary file was used, and no counterfactual summary value was computed beyond the rounding bounds listed above.
