# Audit Report: Disparities in use modalities among adults who currently use cannabis, 2022-2023.

- Work ID: `nutr-pmc12082860`
- Track: `nutrition-epi`
- DOI: `10.1186/s42238-025-00283-x`
- PMCID: `PMC12082860`
- Journal: Journal of Cannabis Research (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc12082860` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12082860&retmode=xml` (SHA-256: `023f78e124d2231a6b7e0b6bd63f17e40dd8379d83eb15df4091cda3bd8e0298`)

The article analyses 16,999 adults who reported past-30-day cannabis use in the 2022 and 2023 National Survey on Drug Use and Health. Table 1 describes the sample, Table 2 gives the modality breakdown by sociodemographic group with chi-square markers, Table 3 gives adjusted odds ratios for seven use modalities, and Table 4 gives a blunt-use subanalysis on 12,355 respondents. The source audited is the JATS full text. The supplementary files were not retrieved, so no statement in them was checked.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the adjusted odds ratios and 95% confidence intervals printed in Table 3 and Table 4, together with the subset of those values quoted in the abstract and Results text. Eighteen cells were checked. Among them are the abstract's female odds ratios for smoking (0.65, 95% CI 0.57 to 0.75) and for applying topicals (2.92, 95% CI 2.23 to 3.83), the non-Hispanic Black odds ratios for smoking (2.03, 95% CI 1.51 to 2.74) and for blunt use (5.31, 95% CI 4.23 to 6.65), and the age 50 and over odds ratio for absorbing sublingually or orally (2.45, 95% CI 1.59 to 3.76). The Methods state the significance threshold, quoted as: "We set the statistical significance level at 0.00625 based on the Bonferroni correction for multiple comparisons, given that we ran eight models for the main analysis". Each cell's printed text was located with the source locator tool and the verbatim quote is stored in the proof file.

## Deterministic Forensic Verification

Every audited cell was run through the log-scale interval kernel, which tests three things: whether the printed point estimate lies inside its printed interval at the printed precision, whether the interval is symmetric on the log scale within rounding, and whether a printed p value agrees with the interval. No p values are printed in Tables 3 and 4, so only the first two tests applied. All eighteen cells returned REPRODUCED_CLEAN. The geometric midpoint of each printed interval agrees with its printed odds ratio at two decimals, and no point estimate falls outside its bounds.

The Table 1 and Table 2 counts were also summed. Each variable's counts in Table 1 total 16,999, and each modality column in Table 2 totals the printed n (for example, 13,320 for smoking and 6,667 for vaping). The Table 4 blunt counts total 4,944 among 12,355 respondents, which matches the 16,999 minus 4,644 missing cases stated in the Methods. These sums reproduce exactly, but the weighted percentages depend on the survey design, so they could not be recomputed and are recorded as consistent rather than sealed.

## Counterfactual Mechanism & Sensitivity Analysis

The main interpretive risk in this article is the significance markers rather than the arithmetic. The table notes say that bolded odds ratios are significant at p below 0.00625. For the age 26 to 34 applying-topicals cell (AOR 1.44, 95% CI 1.10 to 1.89), the printed interval implies a Wald p value between about 0.007 and 0.010 once the rounding of both bounds is allowed for. That value is above the stated threshold, so the bold marking is not consistent with the printed interval. The cell itself is internally consistent, and the Results text does not describe it as significant, so the effect on the article's conclusions is limited. This item is reported here and not sealed, because the kernel has no check for significance markers and the discrepancy depends on a rounding-based inference rather than a printed statistic.

The reverse case is the Table 4 Hispanic blunt-use cell (AOR 1.41, 95% CI 1.10 to 1.80), printed without bold. Its implied p value lies between about 0.005 and 0.008, so it straddles the threshold and cannot be classed as either significant or non-significant from the printed values. The article's text does not discuss it. Reproducing the reported interval does not establish which marking was intended. Under any reading the odds ratio itself is unchanged.

## Falsification Checks & Alternative Explanations

Three alternatives were considered for the bold marking. The first is that a different correction was applied, such as a count of eight models rather than the Bonferroni count stated in the Methods. Dividing 0.05 by eight gives 0.00625, which is the stated threshold, so that alternative does not explain the mismatch. The second is that the bold marking was applied to a model with a different interval, such as the sensitivity analyses. The Table 3 footnote defines the bolding for the main models only, and the sensitivity models are not printed in the audited tables. The third is a typographical error in one bound. A bound changed by one unit in the second decimal would move the implied p value by only a few thousandths, so it would not bring the value below 0.00625.

The four text phrases that the precheck tool flagged as possible estimate-versus-interval mismatches were checked by hand. Each is a percent-lower restatement of a printed odds ratio and interval. For example, the blunt-use statement for age 50 and over gives 71 percent lower odds, which is one minus the printed 0.29 with interval 0.22 to 0.39. These phrases are consistent with the tables and are not counted as discrepancies.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the eighteen sealed cells and the arithmetic of the Table 1, 2 and 4 counts. It does not cover the weighted percentages in Table 2 and Table 4, which depend on the NSDUH survey design, nor the chi-square markers that depend on the same design. The Table 1 and 2 weighted percentages were not recomputed because the survey weights are not printed. The Figure 1 flowchart counts were not extracted as text. The supplementary files were not retrieved. The Table 4 Hispanic cell and the Table 3 age 26 to 34 applying-topicals bold marking are described above and are not part of the sealed verdict. The verdict is limited to the printed values in the source snapshot, and it does not assess the causal interpretation of the associations, the survey's measurement of cannabis use modality, or the choice of covariates.
