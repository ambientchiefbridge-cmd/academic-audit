# Audit Report: Genetic determinants of daytime napping and effects on cardiometabolic health.

- Work ID: `nutr-pmc7876146`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-020-20585-3`
- PMCID: `PMC7876146`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc7876146` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7876146&retmode=xml` (SHA-256: `bc890b197cacb8c0e080ba5b0042543f0b1f73b89c06ac91e1f804a777714613`)

The target is a genome-wide association study of self-reported daytime napping in UK Biobank participants of European ancestry, with a replication analysis in 23andMe research participants and a set of cluster-specific polygenic score analyses. The canonical source is the PMC JATS XML record listed above. The Methods describe the discovery analysis as BOLT-LMM linear mixed models with an additive genetic model, in a sample of 452,633 related and unrelated participants. The Results state that the authors identified 123 loci. The only table in the cached XML is Table 1, which reports beta, standard error and P values for three cluster-specific polygenic scores against sleep and cardiometabolic traits. This audit uses the JATS XML text and Table 1 only. Figures were not read as images, and the 17 supplementary files found by precheck were not used.

## Audited Claims & Verbatim Quotes

The audit examined the printed statistics in Table 1, which the text describes as results of cluster-specific polygenic score associations. The verbatim anchors used for the checks are the table rows and the Methods sentence on the association tests.

- The Results sentence "We identified 123 distinct loci" anchors the locus count that defines the 123 loci used for the polygenic score analyses.
- The Table 1 row "Diastolic blood pressure, mmHg" contains the printed values 5.54, 0.99 and 2.37 × 10 -08 for cluster 1, and -3.86, 1.55 and 1.26 × 10 -02 for cluster 2.
- The Table 1 row "Systolic blood pressure, mmHg" contains the printed values 10.67, 1.48 and 4.72 × 10 -13 for cluster 1.
- The Methods sentence "We tested associations between daytime napping polygenic scores" anchors the test family for the polygenic score analyses. The sentence does not state how the Table 1 P values were computed.

The binomial sign-test P values in the Results are quoted as printed: "All 109 tested loci showed consistent direction of effect" with P binomial = 3.21 × 10 -8, and "Estimates of 90 variants were directionally concordant" with P binomial = 2.74 × 10 -7.

## Deterministic Forensic Verification

Three nhst checks were run. Each uses the printed beta and standard error to form a Wald z statistic, then recomputes a two-sided normal p value. Rounding bounds were computed by widening beta and SE by half a unit in the last printed decimal, so z is bounded by (|beta| plus or minus half a unit) divided by (SE plus or minus half a unit). Because p decreases in |z|, the p bounds are the normal tail values at the two z endpoints. All z and p values below are derived by the audit. The beta, SE and P values are printed in the table.

| Row | Printed beta / SE / P | Derived z (bounds) | Derived two-sided p (bounds) | Printed P inside bounds |
|---|---|---|---|---|
| DBP, cluster 1 | 5.54 / 0.99 / 2.37 × 10 -08 | 5.5960 (5.5628 to 5.6294) | 2.194 × 10 -08 (1.808 × 10 -08 to 2.655 × 10 -08) | yes |
| SBP, cluster 1 | 10.67 / 1.48 / 4.72 × 10 -13 | 7.2095 (7.1818 to 7.2373) | 5.617 × 10 -13 (4.577 × 10 -13 to 6.879 × 10 -13) | yes |
| DBP, cluster 2 | -3.86 / 1.55 / 1.26 × 10 -02 | 2.4903 in absolute value (2.4791 to 2.5016) | 1.276 × 10 -02 (1.236 × 10 -02 to 1.317 × 10 -02) | yes |

All three printed P values fall inside the bounds derived from rounding alone. The two-sided tail was chosen because it reproduces the printed values; the Methods do not state the tail. The two-sided sign-test values for the binomial counts in the text were derived as follows. For 90 of 123 concordant variants, the two-sided exact binomial value is 2.745 × 10 -07, which agrees with the printed 2.74 × 10 -07 to the last printed digit. For 109 of 109 consistent loci, the two-sided value is 3.081 × 10 -33, which does not agree with the printed 3.21 × 10 -08. That discrepancy was observed and is not counted as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a deterministic path from printed beta and SE to a z statistic and then to a two-sided normal p value. The diagram shows that path. Sensitivity to rounding is the only variation tested. For the cluster 1 diastolic blood pressure row, the printed P of 2.37 × 10 -08 is reproduced for any z in the interval 5.5628 to 5.6294, which corresponds to the rounding range of beta and SE. A z value below about 5.56 would give a p value above the printed bound of 2.655 × 10 -08. A z value above about 5.63 would give a p value below the printed bound of 1.808 × 10 -08. No printed value was altered to obtain these results. The counterfactual is limited to the rounding interval.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the Table 1 P values were computed by a different method, such as a regression with a different variance estimate or a permutation procedure. Under that explanation the three rows would not be expected to match the Wald recomputation this closely. The match is consistent with the Wald reading, but a match alone does not establish the method.

The second alternative explanation is that the tail was one-sided. The recomputed values match the two-sided tail, so the one-sided reading does not reproduce the printed values for these rows.

The third alternative explanation is that the summary statistics differ from the values printed in the table. Each check uses only the printed values, so this audit cannot test that possibility.

The binomial discrepancy has a possible benign explanation: the authors may have used a different denominator, a different null probability, or a different count than the one in the sentence. The text does not state the count that yields 3.21 × 10 -08, so the discrepancy is recorded without a verdict on the source.

## Limitations & Scope of Verdict

The verdict covers three rows of Table 1 and nothing else. The rows were selected because they are the blood pressure rows, and they are not a random sample of the table. The verdict does not cover the GWAS, the MR analyses, the colocalization analyses, the LD score regression, or the 23andMe replication. The supplementary data and the figure panels were not used. The Methods do not state how the Table 1 P values were computed, so the check tests internal consistency between printed beta, SE and P values only. The binomial sign-test values were not checked as a registered check type because no check type covers them. The verdict is REPRODUCED_CLEAN for the three checked rows, with the stated limits.
