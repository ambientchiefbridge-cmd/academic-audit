# Audit Report: Human Mesenchymal Stem Cells Genetically Engineered to Overexpress Brain-derived Neurotrophic Factor Improve Outcomes in Huntington's Disease Mouse Models.

- Work ID: `clin-pmc4881765`
- Track: `clinical-trials`
- DOI: `10.1038/mt.2016.12`
- PMCID: `PMC4881765`
- Journal: Molecular therapy : the journal of the American Society of Gene Therapy

## Target Work & Canonical Source Anchors

The target is a preclinical study that tested human bone-marrow mesenchymal stem cells (MSCs) transduced with a lentiviral vector to overexpress brain-derived neurotrophic factor (MSC/BDNF). The cells were implanted into the striatum of two Huntington's disease transgenic mouse strains, YAC128 and R6/2, under immune suppression. The canonical anchors are the PMC full-text JATS XML (`pmc_pmc4881765`) and three ClinicalTrials.gov records (`ctgov_nct01287936`, `ctgov_nct01310114`, `ctgov_nct01937923`) that the Discussion cites as related or planned trials. Those records were used for context only and no numeric claim was tested against them.

Sample sizes for the efficacy experiments are not printed as group sizes in the text. The imaging study states 3 male and 2 female mice per group (printed). For the efficacy analyses, the printed degrees of freedom imply total sample sizes (derived): 55 mice for the open-field analyses (error df 51), 54 for the stereotypic-behavior analysis (error df 50), 63 for the striatal volume analysis (error df 59), and 30 for the neurogenesis analysis (error df 26). Each total assumes four groups and no excluded animals, because exclusions are not described.

## Audited Claims & Verbatim Quotes

The audit covered the seven printed F statistics that carry a p value, the abstract's qualitative efficacy statements, and the Methods statistics paragraph that names the tests. The open-field overall tests are quoted below as printed: "Repeated measures analysis of variance revealed no significant between-group differences for total distance traveled ( F (3,51) = 0.438, P = 0.727)". The striatal volume test is quoted as: "One-way ANOVA revealed no overall between-group differences ( F (3,59) = 1.631, P = 0.193)". The neurogenesis test is quoted as: "One-way ANOVA revealed an overall between-group differences ( F (3,26) = 5.196, P = 0.007)". The Methods statement that names the histology test is: "Histological data was analyzed using a one-way ANOVA."

The abstract states that "MSC/BDNF treatment decreased striatal atrophy in YAC128 mice" and "MSC/BDNF treatment also significantly reduced anxiety as measured in the open-field assay." These are qualitative claims. The post hoc p values printed in the text for the comparisons that carry them are 0.169 for the Tg + Normosol versus Tg + BDNF hMSC trend, 0.252 for WT versus Tg + BDNF hMSC in the striatal volume analysis, and 0.002 and 0.007 for the WT comparisons. No kernel mode tests whether a significance word matches a printed post hoc value, so these statements are reported and not sealed.

## Deterministic Forensic Verification

Seven nhst checks were sealed, each recomputing the upper-tail p value of a printed F statistic from its numerator and denominator degrees of freedom and comparing it with the printed p at the printed decimals (derived). Five reproduce cleanly: total distance (F = 0.438, P = 0.727, recomputed 0.72677); total movement time (F = 2.537, P = 0.067, recomputed 0.06691); vertical episodes (F = 0.836, P = 0.480, recomputed 0.48037); stereotypic behavior (F = 1.596, P = 0.202, recomputed 0.20205); and center-quadrant time (F = 4.305, P = 0.009, recomputed 0.00889). Each of these five results reproduces at the printed three decimals.

Two checks show a minor drift and are sealed as findings at Tier 3, minor rounding. The striatal volume F(3,59) = 1.631 is printed as P = 0.193 and recomputes to 0.19186, which rounds to 0.192. The neurogenesis F(3,26) = 5.196 is printed as P = 0.007 and recomputes to 0.00603, which rounds to 0.006. Both differences lie outside the rounding interval of the printed F statistic (derived), so each is a real printed-value mismatch at the three-decimal precision, although small.

The verifier noted a possible sphericity correction for both drift checks. That note does not apply. The striatal volume and neurogenesis analyses are one-way ANOVAs on between-subject groups, as the Methods state, so no within-subject correction arises. The five clean checks rest on repeated-measures ANOVAs, and they reproduce without any correction, which indicates the printed omnibus values use the uncorrected form.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the striatal volume test, a printed P of 0.193 requires a p value between 0.1925 and 0.1935 (derived from the printed three-decimal rounding). Rounding the printed F statistic across its full interval, 1.6305 to 1.6315, gives a p value between 0.19175 and 0.19197 (derived), which lies outside the printed range. A printed value of 0.193 would arise with denominator df 54 or 55 (derived), which implies 58 or 59 mice rather than the 63 implied by df 59. Group sizes are not printed, so neither alternative can be confirmed from the paper.

For the neurogenesis test, a printed P of 0.007 requires a p value between 0.0065 and 0.0075 (derived). Rounding the F statistic across its interval, 5.1955 to 5.1965, gives a p value between 0.00603 and 0.00604 (derived). A printed 0.007 would arise with denominator df 22 to 24 (derived), which implies 26 to 28 mice rather than the 30 implied by df 26. Again, group sizes are not printed.

The decision in both cases is unchanged. Each p value lies on the same side of 0.05 whether the printed or the recomputed value is used, so the statements of an overall group difference in neurogenesis and no overall group difference in striatal volume stand. The counterfactual shows that a single printed p value could be matched by a different sample size, which would be consistent with a mouse count or exclusion difference that the Methods do not describe.

## Falsification Checks & Alternative Explanations

Three benign explanations were tested for the two drifts. First, a different denominator degrees of freedom: this is the explanation the counterfactual above examines, and it requires group sizes the paper does not print. Second, rounding of the F statistic: the full interval of the printed F does not reach the printed p value, so rounding alone does not explain either drift. Third, a one-tailed or corrected test: an F statistic has only an upper-tail p value, and the paper prints no correction for the one-way analyses, so neither form applies.

The five repeated-measures checks were tested for the same explanations. Each reproduces at the printed precision with the printed error df, so the benign alternatives do not change their outcome. The cohort design (two cohorts combined for analysis, stated in the Methods) could change the error df, but the clean checks already match the printed df, so the combined analysis is consistent with the printed values.

Post hoc LSD p values printed in the Results were not recomputed. LSD tests need group means, standard deviations and the pooled error term, which are not printed. The survival comparison and the Kaplan-Meier lifespan increases (9.44%, 7.23% and 14.96%) carry no test statistic in the text, so they are not checkable here.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, with two Tier 3 findings that do not affect the headline. Both are small printed-value mismatches in overall one-way F tests. The audit does not reproduce the LSD post hoc comparisons, the survival analysis, the striatal atrophy percentages (11.2%, 6.03% and 8.47%), or the BDNF and vector-copy measurements, because the bundle contains no raw or figure-level data for them. The qualitative efficacy wording in the abstract is reported as inconclusive rather than sealed, since no kernel mode tests it. The verdict covers only the printed statistics checked here and makes no claim about the biology, the safety data or the proposed clinical trials.
