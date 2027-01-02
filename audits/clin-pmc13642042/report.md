# Audit Report: A Systematic Review and Network Meta-analysis of Empirical Antibiotics for Complicated Urinary Tract Infections.

- Work ID: `clin-pmc13642042`
- Track: `clinical-trials`
- DOI: `10.1093/ofid/ofag592`
- PMCID: `PMC13642042`
- Journal: Open forum infectious diseases

## Target Work & Canonical Source Anchors

The target is a systematic review and frequentist random-effects network meta-analysis of randomized trials of single-agent empiric antibiotics for adults hospitalized with complicated urinary tract infection or pyelonephritis, with ceftriaxone as the common comparator. The canonical source is the PMC JATS XML for PMC13642042, retrieved from the NCBI efetch endpoint and recorded in the source snapshot with SHA-256 `4477a692b5c43e48aa8b5b2b9e26a49c8a95506c2b2dec869d897a81b5846695`. The article was published 2026-09-26 in Open Forum Infectious Diseases.

The paper reports 47 included studies in the full set and 17 studies in the primary analysis restricted to trials from 2000 onward evaluating agents available in the United States. Clinical response (CR) was modeled on 17 studies, 16 treatment nodes and 6,997 patients. Microbiological response (MR) was modeled on 17 studies and 7,331 patients. Serious adverse events were analysed at class level. The source has one table (Table 1, a list of the 17 trials with titles, authors, years, journals and DOIs) and six figures, of which the forest plots carry the effect estimates. The supplementary file was not downloaded; it was not retrieved.

## Audited Claims & Verbatim Quotes

The audit examined every printed test statistic in the text and captions. The paper prints five heterogeneity statistics of the form Cochran Q with degrees of freedom and a P value. These are the substantive claims audited:

- Clinical response: Q = 2.816 with 5 degrees of freedom, P = .728 (verbatim: "Cochran Q statistic was 2.816 with 5 degrees of freedom ( P = .728)").
- Microbiological response: Q = 2.433 with 5 degrees of freedom, P = .787 (verbatim: "Q statistic was 2.433 with 5 degrees of freedom ( P = .787)").
- Serious adverse events, overall class-level Q: Q = 13.23, df = 8, P = .10 (verbatim: "Q = 13.23, df = 8, P = .10").
- Serious adverse events, within-design Q: Q = 9.88, df = 6, P = .13 (verbatim: "Q = 9.88, df = 6, P = .13").
- Serious adverse events, between-design Q: Q = 3.34, df = 2, P = .19 (verbatim: "Q = 3.34, df = 2, P = .19").

The methods sentence that names the statistic is quoted in the falsification section. The paper also prints I2 = 0% and tau2 = 0 for the CR and MR networks, and the text describes the heterogeneity results as indicating no meaningful heterogeneity. These values are consistent with the printed Q values, since Q is below its degrees of freedom in both networks, but they were not separately sealed as checks.

Other printed numbers were reviewed without becoming checks. The abstract and Results both give 47 studies and 17 post-2000 studies. The text says 59% of the 17 trials had a low risk of bias, which is 10 of 17 (58.8%) rounded. The PRISMA counts of 5,739 citations, 3 retractions and 1,408 duplicates leave 4,328 records, which reconciles exactly. The step from 4,328 records to 1,951 screened records is described only as automated screening with no printed count.

## Deterministic Forensic Verification

Five chi-square tests were recomputed with the printed statistic and degrees of freedom, and each was compared with the printed P value at the printed number of decimals. The recomputed values are derived by the audit from the printed Q and df; the printed values are the P values and statistics in the text.

| Check | Printed Q (df) | Printed P | Recomputed P | Result |
| --- | --- | --- | --- | --- |
| chk-cr-q | 2.816 (5) | .728 | 0.72833 | pass |
| chk-mr-q | 2.433 (5) | .787 | 0.78655 | pass |
| chk-ae-q | 13.23 (8) | .10 | 0.10418 | pass |
| chk-ae-within | 9.88 (6) | .13 | 0.12980 | pass |
| chk-ae-between | 3.34 (2) | .19 | 0.18825 | pass |

Five nhst rows were run, five passed and five were sealed. The recomputed values all round to the printed P value at the printed precision. Bindings for each check point to the printed Q value, the printed degrees of freedom and the printed P value inside the quoted sentence.

The within-design and between-design components sum to 13.22 (9.88 + 3.34), against a printed overall Q of 13.23. With half a unit of rounding on each printed value, the sum lies between 13.21 and 13.23, which includes 13.23. This difference is inside rounding tolerance and is recorded as an explained item in the examination inventory, not as a finding.

The degrees of freedom match the structure the paper describes: 5 for CR and MR, and 8 = 6 + 2 for the class-level analysis. The I2 values of 0% for CR and MR follow from Q below df. The AE network did not print I2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A printed Q value is only known to the precision printed, so each recomputed P value was also evaluated over the rounding bounds of its statistic. For Q = 2.816 the P value ranges from 0.72825 to 0.72840, which rounds to .728 throughout. For Q = 3.34 with 2 df the range is 0.18778 to 0.18872, which rounds to .19. For Q = 13.23 with 8 df the range is 0.10402 to 0.10434, which rounds to .10. For Q = 9.88 with 6 df the range is 0.12958 to 0.13002, which rounds to .13.

The microbiological response value is the closest to a rounding boundary. For Q = 2.433 with 5 df the point value is 0.78655, which rounds to the printed .787. The rounding range of the statistic (0.78648 to 0.78662) straddles the 0.7865 boundary, so part of that range would round to .786 instead. The difference between the point value and the printed .787 is 0.00045, inside the half unit of 0.0005 at three decimals. This check is listed as near a threshold and is sealed as a pass. No alternative value of the printed statistic was needed.

A different heterogeneity statistic would change the conclusion only if it moved a P value across .05. None of the five recomputed values lies near .05. Every printed P value is well above .05, so the conclusion of no meaningful heterogeneity does not depend on rounding.

All values in this section are derived by the audit from the printed statistics. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The verdict is REPRODUCED_CLEAN. The methods text that names the test is quoted as follows: "Heterogeneity was assessed using Cochran's Q statistic". The paper states that heterogeneity was assessed with Cochran's Q across each network, and the printed statistics carry their degrees of freedom, which is consistent with the chi-square recomputation.

Alternative explanations were considered for each row. A different degrees-of-freedom convention could change the recomputed P value. The printed df were used as printed, and each printed P value reproduces with that df, so no alternative df is needed. No denominator enters a chi-square heterogeneity test, so none was varied. The paper does not describe a one-sided test or a multiplicity correction for these statistics, and each printed P value reproduces as a two-sided upper-tail value without one.

The inconsistency checks reported in the paper, including the design-by-treatment interaction test and node-splitting, are described in the text without printed statistics or P values, so they were not recomputed. The CR and MR forest plot estimates, the class-level risk ratios and the network node sizes are in figures only. Those were not downloaded or read, and no estimate or interval from them was recomputed. Reading an estimate from a figure would not be deterministic, so these items are listed as unavailable rather than as passes.

The citation-integrity lookup for the reference list returned an HTTP 429 rate-limit response and was not completed, so no retraction status was checked for the references. The precheck Crossref update lookup for the article's own DOI returned no update records.

The patient totals (6,997 for CR and 7,331 for MR) differ between outcomes. The paper does not state per-outcome denominators in the text, so the difference is not a finding. It may reflect different trial populations per outcome, which the text does not spell out.

## Limitations & Scope of Verdict

This verdict covers only the heterogeneity statistics printed in the Results text and checked by the recomputation above. It does not verify the pooled odds ratios, confidence intervals, risk ratios, node splitting results, GRADE certainty ratings or the risk-of-bias assessments, because those appear in figures or supplementary material that were not downloaded or read. The supplementary search strategy and the PRISMA flow diagram were not examined.

The number of checks is five, all nhst chi-square tests, each on a separate printed statistic. Five substantive checks meet the two-check minimum for REPRODUCED_CLEAN. The verdict does not address whether the included trials were appropriate, whether the network is transitive, or whether the class-level adverse event aggregation is valid. These are methodological judgments that a recomputation cannot settle.

The claim that the 17 agents are currently available in the United States is not checked against any regulatory source. The article's own conclusion about ceftriaxone is not tested here.

The canonical source is the cached JATS XML. Quotations were verified against that XML with the same anchor rules applied in sealing. Where a P value is printed with an italic P in the XML, the quotation keeps the printed spacing. The verdict applies to the version of the article retrieved on 2027-01-02.
