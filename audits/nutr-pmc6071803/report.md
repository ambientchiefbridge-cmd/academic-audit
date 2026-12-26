# Audit Report: Prenatal Exposure to DDT and Pyrethroids for Malaria Control and Child Neurodevelopment: The VHEMBE Cohort, South Africa.

- Work ID: `nutr-pmc6071803`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp2129`
- PMCID: `PMC6071803`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

- `pmc_pmc6071803` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6071803&retmode=xml` (SHA-256: `d1511ddcf4b8c6710a1049250a0b0788be77bcfba0a57581712d08cb2db652a5`)

The target is a prospective birth cohort (the VHEMBE study) in Limpopo, South Africa. The Methods enroll 752 mother-child pairs between August 2012 and December 2013, and analyze 705 children who completed a Bayley Scales of Infant Development (BSID-III) assessment at the 1-year or 2-year visit. The analysis relates maternal serum p,p′-DDT and p,p′-DDE, and maternal urinary pyrethroid metabolites, to scaled BSID-III scores. The audit used the JATS XML full text in the cache. The article has eight tables and no figures in the cache. Supplementary material (a PDF of about 3.1 MB, including Tables S1 to S15 and Figures S1 to S14) was not downloaded, so claims that rest only on supplementary material were not checked. The article metadata links two correction notices (a 2018 erratum and a 2020 erratum); their text was not retrieved.

## Audited Claims & Verbatim Quotes

The audit covered the Abstract, the Results paragraphs, the Methods sample-flow sentences, and the eight tables. Three claims were checked against the printed tables.

1. Results, pyrethroid paragraph: "cis-DCCA [β = − 0.63 (95% CI = − 1.14 , − 1.12 )]". Table 6, Social-Emotional row: "− 0.63 ( − 1.14 , − 0.12 ) *". The Abstract prints "−0.63 (95% CI: −1.14, −0.12)". The Results sentence and the Table 6 cell share the point estimate and differ in the upper limit.
2. Table 1, parity block: "1 190 (26.9)" with a printed denominator of 705 (the parity rows read 308, 190 and 207, which sum to 705).
3. Methods, data analysis: "We analyzed the demographic characteristics for mother-child pairs who completed the BSID at the 1-y and/or 2-y visits."

Quotes are reproduced from the cached JATS XML as flattened text, so spacing around punctuation and inline tags differs from the typeset article.

## Deterministic Forensic Verification

The verification ran 18 checks. Seventeen are `contingency` checks on the categorical blocks of Table 1, each giving counts and printed percentages with a denominator. One is a `claim_consistency` check in `matched` mode comparing the Results sentence with Table 6.

Table 1 blocks. Sixteen blocks reproduced exactly on their printed denominator: the caption n of 705 for every block except low birth weight. The low birth weight rows (55 and 649) sum to 704, and their printed percentages (7.8 and 92.2) reproduce on 704. Footnote a states that birthweight was not available for one infant, and low birth weight is derived from birthweight, so 704 is the block's own sum and is accepted as the denominator. At 705 the 649 row would read 92.1, not 92.2, so the block was checked on its own sum as the audit rules require. The parity block was split into a passing check (308 and 207, both reproducing at 705) and a separate check for the row 190 (26.9%), which does not reproduce. The percentage for that row is 26.9 in print, while 190 / 705 = 26.9504%, which rounds to 27.0%. The printed value lies 0.0004 percentage points outside its rounding interval of 26.85 to 26.95. No integer count out of 705 prints as 26.9%: 189 gives 26.8085% and 190 gives 27.0%. The row is sealed as a tier-3 rounding miss that does not affect any headline claim.

Results versus Table 6. The Results sentence gives the cis-DCCA Social-Emotional upper confidence limit as −1.12. The Abstract and Table 6 print −0.12, and the Results sentence and Table 6 share the same point estimate, −0.63. The printed estimate lies outside the interval the sentence states, because −0.63 is greater than −1.12. The two upper limits differ by 1.00 scaled-score units against a matched-check tolerance of 0.01 (two half-units at two decimals). The sentence is sealed as a tier-2 table-arithmetic discrepancy. The significance decision is unchanged, since both intervals exclude zero.

Text against tables, all matching. The five Abstract coefficients match Table 6: −0.63 (−1.14, −0.12), −0.48 (−0.92, −0.05), −0.58 (−1.11, −0.06), −1.74 (−3.34, −0.13) and −0.40 (−0.77, −0.04). The sample flow matches: 752 enrolled gives 81.7% at baseline (920 eligible), 665 children (88.4%) completed both visits, 40 (5.3%) completed one visit, and 4 + 13 + 7 deaths sum to 24. The 1-year n of 689 equals 665 + 24, the 2-year n of 681 equals 665 + 16, and 705 equals 665 + 24 + 16. The Social-Emotional models with 696, 688 and 687 participants equal the visit n plus the 7 mothers who completed that subtest (689 + 7, 681 + 7 and 680 + 7), as footnotes a and b state. Serum and urine sample counts sum to 705 (555 + 150 and 432 + 263 + 10).

Regression tables. Tables 4 to 7 print coefficients with 95% confidence intervals but no standard errors or t statistics, so `regression_consistency` checks test only interval containment and are not treated as substantive checks. The 262 printed cells were tested for containment of the estimate in its interval and for agreement between the significance star and an interval excluding zero. All 262 cells contain their estimate. One star disagrees with the printed interval: Table 7, 2-year girls, 3-PBA, Expressive Communication, −0.55 (−1.10, 0.00)*. The printed upper limit is 0.00, which at two decimals is consistent with an unrounded limit just below zero, so the cell was not treated as a finding.

Table 8 conditional posterior inclusion probabilities. Within each exposure group the conditional values sum to 1.00, with deviations of at most 0.02 from rounding across four or two printed values. This is a consistency observation and not a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values (the Abstract and Table 6): the cis-DCCA Social-Emotional upper limit is −0.12. Derived values: the Results sentence gap is 1.00 (−0.12 minus −1.12), and the matched-check tolerance is 0.01. Had the Results sentence printed −0.12, it would agree with Table 6 and the interval would contain −0.63. Read off the diagram: none; the diagram shows the three values only.

Parity row. Derived value: 190 / 705 = 26.9504%. Rounding to one decimal gives 27.0%, which is the value that would have reproduced the printed row. Sensitivity: half-even rounding gives the same 27.0%. A denominator of 704 gives 26.9886% (27.0%). A denominator of 706 gives 26.9122% (26.9%), but no 706 appears in the paper and the parity counts sum to 705, so it is not adopted.

## Falsification Checks & Alternative Explanations

For the Results sentence, the alternatives considered were a different model, a different population and a transcription difference in the Abstract. None applies. The Abstract and Table 6 print the same interval and the Results sentence shares the estimate −0.63, so the same model is implied. The sentence states the upper limit only in the Results, and no other printed source gives −1.12.

For the parity row, the alternatives considered were a different rounding rule (no change), a different denominator (704 or 706, as above) and a footnote-explained denominator. Footnote a concerns birthweight only and does not change the parity rows.

For the low birth weight block, the alternative considered was that the 704 denominator is an assumption. The check was run on the block's own sum, which reproduces every printed percentage in the block, so the denominator is treated as the block sum rather than as a value inferred from the printed percentages.

## Unsealed Items

The following were not sealed, each with its reason.

1. Results, 1-year follow-up: "By the 1-y follow-up, 11.6% of the mothers were at risk for depression and 42.5% were food insecure". Table 1 gives the 1-year food-security categories as low 182 (25.8%) and very low 97 (13.8%). Their sum, 279 of 705, is 39.57% and prints as 39.6%. The 42.5% figure matches the at-delivery count, 300 of 705 (42.55%), which the Results also state. A derived sum of two printed categories has no kernel mode that takes it as the claim value, so the sentence was not sealed. It is listed for review.
2. Results, at delivery: "42.5% had low or very low food security". The exact count is 300 of 705, which is 42.553% and rounds to 42.6%. The sentence reproduces only as the sum of the printed rounded parts (31.2 + 11.3 = 42.5). Not sealed for the same reason as item 1.
3. Table 1, family characteristics at the 1-year visit: the rows sum to 705 (for example 82 + 623 and 426 + 182 + 97). The 1-year visit n is 689 (Table 4 header; Methods: 665 + 24), so the 16 children who completed only the 2-year visit appear to be included in the 1-year rows. The paper does not state how the 1-year questionnaire items were obtained for them. The rows were checked on the printed sum of 705 and reproduce, but the denominator is not stated; the rows are not treated as a finding.
4. Results, cognition: "Maternal p,p′-DDT and p,p′-DDE levels were associated with higher average Cognitive scores at the 1-y visit". In Table 4 the p,p′-DDT estimate is 0.15 (−0.02, 0.33), not starred, and its interval includes zero. This is a wording point; no kernel check applies.
5. Results, pyrethroid ranking: group posterior inclusion probabilities for pyrethroids are described as higher than for DDT/DDE "with the exception of Cognitive". Two outcomes tie at 1 year (Expressive Communication 0.06 and 0.06; Gross Motor 0.10 and 0.10).
6. Results, trans-DCCA motor composite: the boys' interval is printed as "β=1.93 (95% CI: −0.23), 4.09", with the bracket misplaced. The numbers agree with Table 7 (boys 1.93, −0.23 to 4.09; girls −1.76, −3.27 to −0.25; p for interaction 0.01).
7. Units: the Methods give the serum limit of quantification as 0.05 ng/mL, while the Table 2 footnote and caption give ng/g wet weight and lipid-adjusted values. The unit labels differ; no numeric check applies.
8. Table 7 labels one analyte "cis-DrBCA"; elsewhere it is cis-DBCA. Label only.

## Limitations & Scope of Verdict

The verdict covers the printed content of the cached JATS XML: eight tables, the Abstract, the Results and the Methods sample-flow sentences. Supplementary material was not downloaded, so Tables S1 to S15 and the supplementary figures were not checked. The article has no figures in the cache, so no figure-based values were read. Regression standard errors are not printed, so the coefficient tables were checked for interval containment and star agreement only, and no regression-consistency check is treated as substantive. The correction notices linked from the article metadata were not retrieved, and this audit makes no statement about their content. The findings concern two printed values: one interval limit in a Results sentence and one parity percentage that differs from its printed count by a rounding step. Neither changes the significance decision or any headline claim in the Abstract. The audit does not evaluate the study design, the covariate choices or the causal interpretation of the associations.
