# Audit Report: Experimental sleep disruption attenuates morphine analgesia: findings from a randomized trial and implications for the opioid abuse epidemic.

- Work ID: `psyc-pmc7674501`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-020-76934-1`
- PMCID: `PMC7674501`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc7674501` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7674501&retmode=xml` (SHA-256: `08584846d538c2615018c0d14b0f00dfbc153c01b96b4bd4c15a1075b14c9f25`)
- `ctgov_nct01794689` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01794689` (SHA-256: `1dacde77dad3efb6b969cb92130e7a258f8f18f8902340b526c076f6ed1bbc81`)

The target work is a 2020 Scientific Reports paper reporting a randomized, double-blind, placebo-controlled experiment with a sleep-condition crossover. The text states that 100 healthy adults were randomized and that six participants were excluded from analyses. The primary outcome is an analgesia index, the change in cold pressor hand withdrawal latency before and after injection of morphine or placebo. Table 1 gives baseline demographics, Table 2 gives fixed-effect estimates from linear mixed-effects models, and Table 3 lists inclusion and exclusion criteria. The registry record NCT01794689 was cached with the full text, but its registered outcomes were not compared with the paper in this audit.

## Audited Claims & Verbatim Quotes

Three statements are counted. Table 2 prints the primary sleep-condition by drug-condition interaction as B = -0.29, SE = 0.15, t = -1.98, p = 0.049, 95% CI [-0.57, -0.001]. The Results text prints a Sleep Condition by Sex interaction on feeling high as B = -0.70, SE = 0.31, p = 0.028, 95% CI -1.33 to -0.08. Table 1 prints female participants as 29 (53.7%) of 54 in the morphine arm and 29 (63.0%) of 46 in the placebo arm, with p = 0.35. Each quote was extracted with `python tools/desk.py quote` and is anchored in `proof.json`.

## Deterministic Forensic Verification

The two coefficients were checked with the `regression_consistency` kernel at 81 residual degrees of freedom (derived as 94 analysed participants minus 13 fixed-effect rows in Table 2). For the primary interaction, the interval rebuilt from B and SE is -0.5885 to 0.0085 (derived); over the rounding bounds of B and SE the upper limit ranges from -0.0065 to 0.0234, which contains the printed -0.001, so the interval is consistent. For the sex interaction, t = -2.258 and p = 0.0266 (derived), with a rounding range of 0.0233 to 0.0302 that contains the printed 0.028, and the rebuilt interval -1.3168 to -0.0832 matches the printed limits within rounding. For the Table 1 sex row, the male counts 25 and 17 are derived from the arm sizes, and the uncorrected Pearson chi-square gives p = 0.3456 (derived), which rounds to the printed 0.35; the printed percentages reproduce at one decimal.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The primary interaction is close to the significance boundary. From the printed B and SE alone, t = -1.93 and p = 0.057 at 81 degrees of freedom (derived). The printed t of -1.98 implies an SE of about 0.146, which lies inside the rounding interval of the printed 0.15. At 81 degrees of freedom t = -1.98 gives p = 0.051 (derived); the printed 0.049 requires a larger effective degrees of freedom, as a mixed model can use. The degrees of freedom are not printed, so this is noted and not counted.

## Falsification Checks & Alternative Explanations

The Table 1 education row prints 2 (8.3%) for high school or GED in the placebo arm of 46; 2 of 46 is 4.35 percent (derived), and 8.3 percent would need a denominator of about 24. The morphine-arm education and employment percentages reproduce with a denominator of 53 rather than 54, which indicates item-level missing data in this block. A single descriptive cell with a likely clerical or missing-data cause is not counted as a defect.

## Limitations & Scope of Verdict

The verdict covers the three counted statements in the cached JATS record. It does not re-estimate the mixed models, which need individual-level data, and the residual degrees of freedom used here are derived rather than printed. A clean result means the checked printed values are internally consistent within rounding.
