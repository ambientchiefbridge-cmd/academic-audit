# Audit Report: Time-restricted feeding plus resistance training in active females: a randomized trial.

- Work ID: `clin-pmc6735806`
- Track: `clinical-trials`
- DOI: `10.1093/ajcn/nqz126`
- PMCID: `PMC6735806`
- Journal: The American journal of clinical nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc6735806` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6735806&retmode=xml` (SHA-256: `1129af7a1f314e3dab3b8ddfbbdca2975320b021db7a748f4e7a579f5950708a`)
- `ctgov_nct03404271` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03404271` (SHA-256: `ac046350eb374af44e3263455869ab57b9b758eab3b00099270fa698f32495c7`)

The target is a randomized, placebo-controlled, reduced factorial trial of time-restricted feeding (TRF), with or without HMB supplementation, against a control diet (CD) during eight weeks of progressive resistance training in female participants. The paper reports 40 randomized participants (groups of 14, 13 and 13) in the intention-to-treat analysis and 24 in the per-protocol analysis. The registry record for NCT03404271 lists an actual enrollment of 40, a start date of 2018-01-17, a primary completion date of 2018-08-15, and a first submission date of 2018-01-04. The paper states that data collection ran from January to August 2018.

The cached JATS full text contains three tables and four figures. Tables 1 to 3 were read in full. The supplementary tables (Supplemental Tables 1 to 17) and the figure images were not part of the cached source and were not audited.

## Audited Claims & Verbatim Quotes

The paper states that "Forty participants were randomly assigned and included in the ITT analysis" and that "No baseline differences were present between groups" (Results). The Methods state that "The study was prospectively registered at clinicaltrials.gov as NCT03404271" and that "Healthy female participants aged between 18 and 30 y were recruited" (Methods). The Methods name five a priori primary outcome measures: fat mass (FM), fat-free mass (FFM), body fat percentage, and muscle thickness of the elbow flexors and knee extensors (MTEF and MTKE). The Results also state that "Carbohydrate and fat intake generally did not change during the intervention" (Results, Nutrition and supplementation).

Table 2 reports age as 22.0 ± 2.4 (CD), 22.1 ± 2.1 (TRF) and 22.3 ± 3.4 (TRFHMB), with group p-values of 0.95 for age, 0.89 for body mass, 0.07 for height, 0.85 for resistance training experience and 0.22 for current training frequency. Table 3 reports nutrient intake before and during the intervention, with change (Δ), percentage change (Δ %), and the group, time and interaction p-values.

The audited claims in this bundle are the registered primary outcome set, the enrollment count, the arithmetic feasibility of the three printed age means, the internal arithmetic of Table 3, and the recomputed baseline p-values in Table 2.

## Deterministic Forensic Verification

Four checks were run and are sealed in `proof.json`. Each is a REPRODUCED_CLEAN result.

1. `registry_diff` against NCT03404271: the five registered primary outcomes (fat mass, fat-free mass, body fat percentage, and the two muscle thickness measures) match the five primary outcomes named in the paper. The registered actual enrollment of 40 matches the 40 analysed participants (printed in the registry record and in the Results). The registry submission date of 2018-01-04 precedes the registered start date of 2018-01-17, and the paper states prospective registration.
2. `grim` on the CD age mean: n = 14, printed mean 22.0. The only integer sum that rounds to 22.0 is 308 (308 / 14 = 22.000). Passes.
3. `grim` on the TRF age mean: n = 13, printed mean 22.1. The only integer sum that rounds to 22.1 is 287 (287 / 13 = 22.077). Passes.
4. `grim` on the TRFHMB age mean: n = 13, printed mean 22.3. The only integer sum that rounds to 22.3 is 290 (290 / 13 = 22.308). Passes.

The three GRIM checks assume that ages were recorded as whole years. The text does not state this, so these checks are conditional on that assumption. All three means are feasible under that assumption, so the GRIM checks have limited power.

Two further recomputations were run outside the kernel and were not counted as checks. The first is the Table 2 p-values. Each was recomputed as a one-way ANOVA from the printed means, SDs and group sizes (the test is not named in the paper, so this is an assumed test; the "±" values are assumed to be SDs). The derived F values are 0.0433, 0.1065, 2.9850, 0.1024 and 1.2345, on (2, 37) degrees of freedom, giving point p values of 0.958, 0.899, 0.063, 0.903 and 0.303 for age, body mass, height, training experience and current training frequency. The second recomputation is the Table 3 arithmetic: all 30 rows were checked for Δ = during minus pre-intervention and Δ % = Δ / pre-intervention. Twenty-eight rows match exactly after rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the verification path from the printed registry and table values to the four sealed checks.

Rounding bounds for the Table 2 p values were computed by evaluating all 64 corner combinations of the printed means and SDs, each moved by plus or minus 0.05, with the group sizes held fixed. The resulting p intervals are 0.920 to 0.982 for age (printed 0.95), 0.883 to 0.914 for body mass (printed 0.89), 0.055 to 0.072 for height (printed 0.07), 0.842 to 0.949 for training experience (printed 0.85), and 0.114 to 0.564 for current training frequency (printed 0.22). Every printed value lies inside its interval. A Welch-type variant gives 0.967, 0.892, 0.108, 0.919 and 0.200 for the same five variables. None of the five printed values changes the significance decision at 0.05 under either variant.

For Table 3, two percentage values differ from the recomputed value from the printed rounded means. For the CD fat (g/kg) change, the printed value is 13 and the value recomputed from the printed means is 12.5. For the TRFHMB carbohydrate (%) change, the printed value is -3 and the recomputed value is -2.5. Both differences lie within the rounding of the printed means: for example, pre-intervention 0.78 and during 0.88 give 12.8 percent, and pre-intervention 40.4 and during 39.1 give -3.2 percent. These are not counted as findings.

Printed values, derived values, and values read from a figure image are separated here. Printed values are the Table 2 and Table 3 entries, the registry fields, and the sample sizes in the text. Derived values are the F statistics, p values, rounding intervals, GRIM sums and Table 3 change arithmetic. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

The registration check was tested against the registry record's own dates. The record shows a first submission on 2018-01-04 and a start on 2018-01-17, so the registration preceded enrollment and no retrospective registration is indicated.

The GRIM checks were tested for the alternative that the ages were recorded with decimals. Under that alternative the checks would not apply, and no integer-sum conclusion would follow. The text does not settle which alternative holds, which is why the GRIM results are reported as conditional.

The Table 2 p values were tested under the one-way ANOVA and the Welch variant. Both produce p values inside the printed-value intervals for age, body mass, training experience and current training frequency. Height falls inside the one-way interval but lies outside the Welch point estimate; the decision (not significant at 0.05) is the same under both.

Table 3 shows a baseline difference in pre-intervention fat intake. The printed pre-intervention values are 51 ± 10 g (CD), 52 ± 11 g (TRF) and 75 ± 11 g (TRFHMB). A one-way ANOVA on those printed summaries gives F(2, 37) = 21.4, p of about 7 × 10^-7, under the same assumptions as above. The text's statement "No baseline differences were present between groups" cites Table 2 and Supplemental Table 1, not Table 3. The printed group p value for fat (g) is 0.46, which is a mixed-model term that cannot be recomputed from the printed summaries. This observation is reported and not counted.

The Results state that carbohydrate and fat intake "generally did not change." The printed time p value for carbohydrate percentage is 0.045, and the TRFHMB fat change is -22 g (-29 percent). The word "generally" is a hedge, so this is reported and not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four sealed checks: registry agreement on primary outcomes and enrollment, and GRIM feasibility of three printed age means. The GRIM checks are conditional on whole-year ages. The verdict does not cover the primary outcome data themselves (fat mass, fat-free mass, body fat percentage and muscle thickness). Those values are in the supplementary tables and figures, which were not in the cached source. The mixed-model p values in Table 3 and the Supplemental Tables could not be recomputed from the printed summaries. The Table 2 test is not named in the paper, so the recomputed p values rest on an assumed one-way ANOVA and are reported within rounding bounds only. The Table 3 arithmetic was computed outside the kernel and is not a sealed check. The verdict makes no statement about the design, the conduct of the trial, or the causal interpretation of the results.
