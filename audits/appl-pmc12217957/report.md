# Audit Report: Park use patterns and park satisfaction before and after citywide park renovations in low-income New York City neighborhoods.

- Work ID: `appl-pmc12217957`
- Track: `applied-econ`
- DOI: `10.1038/s41598-025-07264-3`
- PMCID: `PMC12217957`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc12217957` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12217957&retmode=xml` (SHA-256: `2a2e2e96928ab7dc8cce24540940204bff969a529911d0d175ffd45ef3ae65d0`)

The target study is a quasi-experimental difference-in-differences evaluation of the Community Parks Initiative in New York City. Repeated cross-sectional surveys were taken near 31 intervention parks and 21 control parks. The printed respondent counts are 545 intervention and 345 control before renovation, and 201 intervention and 129 control after. The printed totals of 890 pre-renovation and 330 post-renovation respondents are consistent with these group counts (545 + 345 = 890; 201 + 129 = 330), and the printed 746 intervention and 474 control respondents sum to 1,220 residents. The printed average respondents per park site, 17.1 before and 6.3 after, equal 890 / 52 and 330 / 52 rounded, which is a derived confirmation of the printed values.

The publication timeline in the article front matter is: received 2025-03-17, accepted 2025-06-13, published 2025-07-02. A Crossref record lists a correction (DOI 10.1038/s41598-026-37364-7). The correction notice was not retrieved, so its content is outside this audit. The source snapshot is the cached JATS XML; the tables were parsed from the XML element tree, not from flattened text.

## Audited Claims & Verbatim Quotes

The abstract states that the adjusted difference-in-differences for weekday minutes at the park is 30.0 minutes with a 95% interval of 10.3 to 49.7. Table 2 prints the same row as "30.0 (10.3, 49.7) 0.006", where 0.006 is the printed Benjamini-Hochberg-corrected p-value. The article states that "P-values for DID estimators were corrected using the Benjamini-Hochberg (BH) procedure to control for the false discovery rate", which fixes the correction method but not the family of tests.

The results section reports the overall park quality satisfaction difference as "covariate-adjusted DID = 38.4% (95% CI 25.2, 51.6); BH-corrected p < 0.001", which matches the Table 4 row "38.4 (25.2, 51.6) < 0.001". The Table 1 footnote states "Pearson's Chi-squared test; Welch Two Sample t-test", and the Methods state "Chi-squared tests and t-tests screened for potential differences between the pre- and post-renovation survey samples."

## Deterministic Forensic Verification

Six checks reproduced under the bundle's kernel, with the outputs listed in `proof.json`:

1. Pooled pre-renovation age (Table 1): intervention 38 (SD 13, n = 545) and control 38 (SD 11, n = 345) pool to mean 38.0 and SD 12.26 (n = 890). The printed overall value is 38 (12). Both values agree within the printed rounding.
2. Pooled post-renovation age (Table 1): intervention 41 (SD 12, n = 201) and control 42 (SD 14, n = 129) pool to mean 41.39 and SD 12.81 (n = 330). The printed overall value is 41 (13). Both agree within rounding.
3. Pre-renovation sex comparison (Table 1): the counts 428 and 114 (intervention) and 287 and 58 (control) give an uncorrected Pearson chi-squared p of 0.1211. The printed value is 0.120. The difference of 0.001 is inside the kernel's 0.002 tolerance. The printed percentages 79% (428 of 542 non-missing) and 83% (287 of 345) also reproduce.
4. Pre-renovation public housing comparison (Table 1): counts 299 and 243 (intervention) and 148 and 197 (control) give an uncorrected chi-squared p of 0.0004, consistent with the printed p < 0.001.
5. Adjusted weekday DID (Table 2): the point estimate 30.0 lies inside the printed 95% interval 10.3 to 49.7.
6. Adjusted overall park quality DID (Table 4): the point estimate 38.4 lies inside the printed interval 25.2 to 51.6.

Two further recomputations were run without being counted as checks. First, each unadjusted DID in Tables 2 and 4 equals the difference of the two printed within-group changes, within rounding. For weekday minutes, 18.1 minus (-12.8) is 30.9, and the rounding bounds from the printed changes are 30.8 to 31.0. Second, the printed Benjamini-Hochberg p-values in Table 2 were compared with raw p-values derived from the printed intervals by a normal approximation. Those derived raw p-values are 0.0028 for weekday minutes, 0.0234 for total minutes, 0.0465 for percent visiting monthly, 0.0366 and 0.0387 for the two 30-minute measures, 0.1086 for weekend minutes, and 0.2474 for days visited. Applying the BH step-up to these seven values gives 0.0199 for weekday minutes, and 0.0651 for each of four other rows. The printed values are 0.006, 0.040, 0.057, 0.051, and 0.051 respectively. Under the seven-estimator family, these printed values cannot be reproduced. The printed values for days visited (0.240) and weekend minutes (0.119) are not conclusively distinguishable from the derived values given interval rounding.

Table 1 also contains a post-renovation sex comparison with a printed p of 0.400. The printed counts 159 and 35 (intervention) and 108 and 18 (control) give uncorrected chi-squared p 0.3773, Yates-corrected p 0.4660, and Fisher exact p 0.4425. None of the three matches the printed value within tolerance, so this item was not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the path from printed table cells to the recomputed quantities. The difference-in-differences estimator is the change in the intervention group minus the change in the control group. Its unadjusted value is fully determined by printed inputs, so a rounding sensitivity analysis is possible. Each printed change carries a rounding half-width of 0.05, so the weekday unadjusted DID of 30.9 is bounded between 30.8 and 31.0 from printed values, and the printed value is inside that bound. For the adjusted estimates, the covariate-adjusted models were not reproduced, so the adjusted estimates are used only as printed values.

The counterfactual question for the BH mismatch is what family size or p-value input would reproduce the printed 0.006 for weekday minutes. Under the BH step-up, the smallest adjusted value is min over j of (m / j) times the j-th smallest raw p-value. With the derived raw p of 0.0028, a family of seven gives 0.0199. A printed value of 0.006 would require a family of about two tests, which is incompatible with the other printed values in Table 2. The derived raw p-value has a rounding range of about 0.0027 to 0.0030 given the printed interval endpoints, so this conclusion does not depend on the rounding of the interval.

For the sex comparison in Table 1, the counterfactual test is whether a different chi-squared variant reproduces the printed post-renovation p of 0.400. Under the three variants, the values are 0.377, 0.466, and 0.443, and the printed value lies between them without matching any. The printed values in Table 1 are described by the footnote as Pearson chi-squared tests, so the mismatch is not explained by the choice of variant alone.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the BH mismatch is that the family of tests used for correction differs from the seven Table 2 estimators, for example if correction was applied within outcome domains or across a different set of models. Within the family sizes examined, a smaller family makes the BH adjustment smaller, but a family of two or three does not fit the printed values for all rows at once, so no single family definition was found that reproduces every printed p-value. A second alternative is that the p-values were computed from a different variance estimator than the printed intervals, for example a robust versus a model-based variance. The article does not state which variance enters the reported intervals, so this possibility cannot be ruled out from the text.

For the Table 1 p-values, the principal alternative explanation is that the tests were run on the multiply imputed data, not on the printed counts. The Methods describe imputation of missing outcomes and sociodemographic variables, and the printed counts exclude missing values. If the p-values came from imputed datasets, the printed counts would not reproduce them exactly. This explains the post-renovation sex discrepancy but does not confirm it. The pre-renovation sex and public housing p-values are consistent with the printed counts, which is consistent with, but does not establish, the non-imputed explanation.

The rounding explanation was tested for each printed mean and change in Tables 2 and 4, and no row falls outside its rounding bounds. The adjusted estimates cannot be reproduced without the covariate-adjusted model and the pooled imputations, so no check of the adjusted DID point estimates beyond interval containment was run. The regression consistency checks on the adjusted intervals verify only that the point estimate lies inside the interval; they do not verify interval width, which would require a standard error the article does not print.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on six checks, four of which test table arithmetic (age pooling in two periods and the two chi-squared p-values) and two of which test interval containment only. The verdict does not assert that the paper's causal conclusions are correct, and it does not test the GEE models, the multiple imputation, or the covariate adjustment.

The Benjamini-Hochberg p-values in Table 2 were not reproduced from the printed intervals under any single family definition checked here, and the post-renovation sex p-value in Table 1 was not reproduced. These are reported as discrepancies and were not counted as findings. The reviewer should treat them as unresolved. The kernel has no check type for the Benjamini-Hochberg procedure, so this discrepancy has no deterministic verdict code.

The two published figures (Figure 1 and Figure 2) were not read, and no value was taken from a figure image. The supplementary material (one file listed in the cache) was not retrieved. The Crossref correction (DOI 10.1038/s41598-026-37364-7) was not read, so any change it makes to the tables is outside this audit. Values in this report are labeled as printed (copied from the article tables), derived (computed here from printed values), or read from a figure image (none).
