# Audit Report: Trajectories of lifetime vaping in teens and young adults: latent transition analyses over one year.

- Work ID: `nutr-pmc13196071`
- Track: `nutrition-epi`
- DOI: `10.1186/s12889-026-27204-8`
- PMCID: `PMC13196071`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

The target is a 2026 BMC Public Health article that analyses three survey waves (Waves 5, 7 and 9, December 2020 to December 2021) from the PACE Vermont cohort. The analysis uses 432 participants aged 12 to 25 who answered four lifetime-vaping items at all three waves. It reports a three-class latent class solution at baseline (Never 202, Experimenting 168, Experienced 62), a latent transition analysis, and Poisson rate-ratio models of class transitions (Table 3). The paper has three printed tables (Tables 1 to 3) and one figure (Figure 1).

The canonical source is the JATS XML for PMC13196071, pinned in `source_snapshot.json`:

- `pmc_pmc13196071` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13196071&retmode=xml` (SHA-256: `846db0b5db38e961460951b71bdd2968c03cf319c549b297b3e946a889daa705`)

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 1 (Wave 5 totals for each vaping item), Table 2 (baseline demographics by latent class) and Table 3 (rate ratios with 95% confidence intervals and p-values). The text claim "The three lifetime vaping classes emerged at baseline: Never (46.8%, n = 202), Experimenting (38.9%, n = 168), and Experienced (14.4%, n = 62; Table 1)" was also checked against the Table 2 overall row.

Key verbatim passages used as locators or denominators:

- Table 2 footnote: "*Missing: sex (2), race/ethnicity (2), rural county (2), past 30-day alcohol use (2), past 30-day marijuana use (2)"
- Methods: "Information on respondent’s most likely latent class was exported from Mplus and imported into Stata 17.0"
- Methods (Poisson models): "used a Poisson regression with robust standard errors to model the relative risk of moving between classes over time"
- Results: "For those starting in the Never vaped class, participants reporting past 30-day tobacco (IRR = 9.91, 95% CI: 2.95, 33.29) and alcohol use (IRR = 5.16, 95% CI: 2.00, 13.31) at baseline had a greater risk of moving into the Experimenting class over the 12-month time period (Table 3)."

The Table 2 overall row prints 432 total, 202 Never, 168 Experimenting and 62 Experienced. The Table 1 Wave 5 totals print 432 for each item. Those printed totals are the denominators used throughout.

## Deterministic Forensic Verification

Rows run: 42 kernel checks, all submitted as checks in proof.json. The checks are:

- 7 Table 2 variables with all denominators printed (age group, gender identity, sexual identity, depressive symptoms, anxiety symptoms, past 30-day tobacco, and relative harm). Each sealed as REPRODUCED_CLEAN. Counts reconcile to 432, 202, 168 and 62, and every printed percentage reproduces at one decimal.
- 2 Table 2 harm variables (weekly EVP harm and weekly marijuana harm). Each sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY. Details are in the next paragraph.
- 4 Table 1 item totals (nicotine, flavoring, marijuana, CBD). Each sealed as REPRODUCED_CLEAN. All 10 printed percentages reproduce over 432.
- 29 Table 3 rate ratios, each run through the log-scale CI midpoint mode with its printed p-value. Each sealed as REPRODUCED_CLEAN. This mode tests CI symmetry and whether the significance decision matches the CI. It does not test the exact p-value.

Table 2 harm rows (finding). In the weekly EVP harm variable the three rows are 88, 190 and 153, which sum to 431. The Never column is 24, 94 and 83, which sum to 201. The printed overall row says 432 and 202. The printed percentages (44.1 and 35.5 for the total, 46.8 and 41.3 for Never) do not reproduce at 432 and 202. At 432 the exact values are 43.98, 35.42, 46.53 and 41.09. The gap is 0.08 to 0.27 percentage points. At 431 and 201 they reproduce (44.08, 35.50, 46.77, 41.29). The weekly marijuana harm variable shows the same pattern. Its rows are 68, 197, 104 and 62, which sum to 431, and its Never column (13, 69, 72, 47) sums to 201. Its printed percentages reproduce at 431 and 201 and do not reproduce at 432 and 202, with gaps of 0.06 to 0.16 points in the six failing cells (for example 197 over 432 is 45.60, printed 45.7).

Sibling variables and failures. Every variable in Table 2 was run or explained. Only the two harm variables fail. The other variables either pass (the seven checks above) or were not sealed for the reason given below.

Table 2 variables not sealed. Sex, race/ethnicity, rural county, past 30-day alcohol use and past 30-day marijuana use each reproduce when the footnote-listed missing counts are removed. The inferred denominators are 430 for the total, 200 for Never (201 for marijuana), 168 for Experimenting (167 for marijuana) and 62 for Experienced. These denominators are not printed anywhere in the article, so the kernel cannot bind them to a printed token and they are not sealed as checks.

Table 3 intercept. The Experimenting to Experienced intercept is printed as 0.07 [0.00, 1.49] with p = 0.089. A lower bound that prints as 0.00 cannot form a log-scale midpoint, so the row is not sealed as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to recomputed percentages and the comparison step. For the two harm variables the sensitivity question is which denominator reproduces the printed percentages. Rerunning each variable at 431 total and 201 Never reproduces every printed percentage in both variables. At 432 and 202 the printed values do not reproduce. The inferred denominators are therefore 431 and 201, which equal the row sums.

Rounding bounds. For one-decimal printed values, the exact value must lie within 0.05 of the printed value. At 431 and 201 every harm cell lies inside the one-decimal rounding interval. At 432 and 202, four of the 12 EVP harm cells and six of the 16 marijuana harm cells fall outside it. Example: Never EVP moderate, 94 over 201 is 46.77 (printed 46.8), while 94 over 202 is 46.53, a gap of 0.27 points.

Printed, derived and figure values. Every count, percentage, denominator and CI in this report is printed in the article. Every percentage recomputed from a count and a denominator is derived. The text values 43.7% (rural), 89.3% (white), 54.7% (alcohol) and 24.4% (cannabis) were derived as 188 over 430, 384 over 430, 235 over 430 and 105 over 430, and they reproduce. The transition percentages (4.9%, 9.0%, 6.9%, 17.9%) are stated in the Results text as outputs of the latent transition model. They are not count-based, so they were not sealed as checks.

Effect on the sealed model results. The article does not print the sample size used in the Poisson models. Whether one fewer participant in the harm rows changes Table 3 therefore cannot be determined from the article.

## Falsification Checks & Alternative Explanations

The methods statement about the class solution and the Poisson models is quoted under each check.

Alternative explanation 1 (one unlisted missing harm response). The most plausible benign explanation is that one Never participant has no response on the two harm items, and that this missing value is not listed in the table footnote. Under that explanation every printed percentage in both harm variables reproduces. I did not treat this as a genuine non-finding, because the footnote lists missing counts for five variables and omits these two. The discrepancy is therefore sealed as a provisional finding with headline impact recorded as unclear.

Alternative explanation 2 (printed overall row is wrong). If the printed 432 and 202 were wrong, Table 1, the text (n = 432) and the other Table 2 variables would also need to be wrong. Those other rows reproduce at 432 and 202, so this explanation is not supported.

Alternative explanation 3 (recoded lifetime responses). The Methods section says that decreases in lifetime use were recoded to carry the higher value forward. That recoding applies to the four vaping items, not to the harm perception items, so it does not explain a missing harm response.

Table 3 p-values. For the 29 rate ratios the kernel confirmed the log-scale midpoint and the significance decision. It does not test the exact p-value. A CI-inferred approximation (normal approximation from the printed bounds) gives values close to the printed p-values in most rows. The largest gap is in the Marijuana Never-to-Experimenting row (CI-inferred about 0.175 against printed 0.192), but the CI lower bound of 0.03 is printed to only two decimals, which allows a wide range. I did not seal exact p-values.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of two provisional Table 2 harm rows, each off by one participant. The headline impact is recorded as unclear because the model sample size is not printed. The rest of the paper reproduces at the level of the kernel checks listed above.

Not tested: the one-year transition probabilities stated in the Results text, which come from the latent transition model and are not printed in a count table. The Supplementary Material (survey instruments, Tables S1 and S2) was not retrieved. The exact p-values in Table 3 and the Intercept row with a lower bound of 0.00 were not sealed.

Data availability. The article states that the data cannot be shared publicly and that anonymised data may be requested under a research plan and IRB approval. Nothing in this bundle depends on data outside the article.
