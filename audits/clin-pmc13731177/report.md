# Audit Report: Population pharmacokinetics modeling of albendazole and its active metabolite, albendazole sulfoxide in mass drug administration against lymphatic filariasis.

- Work ID: `clin-pmc13731177`
- Track: `clinical-trials`
- DOI: `10.1128/aac.00562-26`
- PMCID: `PMC13731177`
- Journal: Antimicrobial agents and chemotherapy

## Target Work & Canonical Source Anchors

- `pmc_pmc13731177` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13731177&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The target paper develops a population pharmacokinetic model for albendazole (ALB) and its active metabolite albendazole sulfoxide (ALB-OX) after a single 400 mg oral dose, using pooled data from three clinical studies (NCT02845713, NCT03664063, NCT04410406). The Results state that 2,545 plasma samples from 140 subjects were available for model building. Table 1 summarizes the three studies and their arms. Table 2 summarizes demographic and clinical characteristics. Table 3 reports final population parameter estimates with bootstrap medians. Table 4 reports model-based simulated AUClast and Cmax of ALB-OX by sex, using 200 virtual subjects. The precheck counted four tables, ten figures and three registered trial identifiers. No supplementary files were present in the cache.

## Audited Claims & Verbatim Quotes

Results, total subjects (printed):

> A total of 2,545 plasma samples from 140 subjects were available for model building.

Table 1, arm sizes (printed), read as the number of subjects who received ALB: healthy adults in Papua New Guinea n = 26; LF-infected adults in Côte d'Ivoire n = 32; uninfected adults in Côte d'Ivoire n = 24; LF patients in Côte d'Ivoire n = 58.

Table 2, sex split (printed): "No. of males (%) 98 (70%) No. of females (%) 42 (30%)".

Table 2, geographic area (printed): "Côte d'Ivoire (%) 114 (81%) Papua New Guinea (%) 26 (19%)".

Table 2, infection status (printed): "Lymphatic filariasis -ve (%) 50 (36%) Lymphatic filariasis +ve (%) 90 (64%)".

Covariate equations in the Results (printed): CL(ALB-OX)/F = 61.2 times e to the power 0.44 times Sex, and V(ALB-OX)/F = 569.5 times e to the power 0.44 times Sex, with Sex coded 0 for female and 1 for male.

Simulation results (printed): AUClast and Cmax of ALB-OX are described as 33.6% and 33.7% lower in males than females, and Table 4 gives the medians 4,446.94 and 6,699.3 ng.h/mL for AUClast and 325.6 and 491.7 ng/mL for Cmax (male and female respectively).

## Deterministic Forensic Verification

Three denominator checks were run. Each reproduced. Values are printed (taken from the paper), derived (arithmetic in this audit), or read off a figure (none were used).

chk-1 (supplement_conservation, denominator_conservation). The four printed arm sizes in Table 1 are 26, 32, 24 and 58 (printed). Their sum is 140 (derived), equal to the printed total of 140 subjects in the Results text. Declared missing or excluded subjects: zero, as stated by the parameter set. The check reproduces.

chk-2 (supplement_conservation, denominator_conservation). The printed sex counts are 98 males and 42 females (printed). Their sum is 140 (derived), matching the Results total. The printed percentages reproduce: 98/140 = 70.00% (derived; printed 70) and 42/140 = 30.00% (derived; printed 30). The check reproduces.

chk-3 (supplement_conservation, denominator_conservation). The printed Côte d'Ivoire count is 114 (printed). The three Côte d'Ivoire arm sizes in Table 1 are 32, 24 and 58 (printed), summing to 114 (derived). The printed 81% reproduces as 114/140 = 81.43% (derived). The printed Papua New Guinea count of 26 equals the single Papua New Guinea arm (printed) and 26/140 = 18.57% (derived; printed 19). The check reproduces.

Other printed percentages in Table 2 were recomputed from the same denominator and reproduce within integer rounding: LF-negative 50/140 = 35.71% (printed 36) and LF-positive 90/140 = 64.29% (printed 64). These are supporting evidence for chk-2 and are not counted separately.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the subject-count denominators that were reconciled. The covariate effect of sex on ALB-OX clearance and volume is printed as an exponential term with coefficient 0.44 (Table 3 and the Results equations). Under that printed form, the typical male clearance is 61.2 times e^0.44, which is 95.0 L/h (derived), and the male-to-female clearance ratio is 1.553 (derived).

Two simulation-based values were compared against that printed form. The printed AUClast ratio (female to male) is 6,699.3 / 4,446.94 = 1.507 (derived). The printed Cmax ratio is 491.7 / 325.6 = 1.510 (derived). Neither equals 1.553. The simulation draws 200 virtual subjects with Monte Carlo sampling, and the number of replicate runs and the random seed are not printed. The simulated medians therefore cannot be recomputed deterministically from the paper, and the gap is recorded here as a discrepancy that was not counted.

The printed "33.6% and 33.7%" statement is compared against the printed Table 4 medians. The AUClast reduction is 1 - 4,446.94/6,699.3 = 33.62% (derived; printed 33.6). The Cmax reduction is 1 - 325.6/491.7 = 33.78% (derived). Allowing the printed one-decimal values of 325.6 and 491.7 to vary over their rounding intervals gives a range of 33.76% to 33.80% (derived). The printed 33.7% lies 0.06 point below that range, which is smaller than the 0.2 point tolerance, so it is not counted.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the Table 1 arm sizes count subjects who received ALB, while the Table 2 totals might describe a different analysis population. The arm sum equals the Results total of 140 and the Côte d'Ivoire arm sum equals the Table 2 Côte d'Ivoire count, so this explanation is not supported by the printed numbers.

Alternative explanation 2: the Papua New Guinea healthy adults may not be LF-negative. The LF-negative count of 50 in Table 2 could be reproduced by the uninfected arm (24) plus the healthy adults (26), but the paper does not state the infection status of the healthy adults. This mapping is therefore not used as a check.

Alternative explanation 3: the simulated sex ratios in Table 4 differ from the printed covariate effect because of Monte Carlo sampling noise with 200 virtual subjects, or because of non-proportional effects on AUClast. Neither can be tested from the printed numbers.

Falsification checks: the denominator checks would have flagged a sum that differed from the printed total, a percentage outside its rounding interval, or a Côte d'Ivoire sum that differed from 114. None did.

## Limitations & Scope of Verdict

The verdict covers three denominator reconciliations. It does not cover the bootstrap intervals in Table 3, the random-effect parameters, the visual predictive checks in Figures 8 and 9, the simulation results in Table 4 beyond the two arithmetic checks above, or any figure-read values. No value in this report was read off a figure. The verdict is REPRODUCED_CLEAN because at least two substantive checks reproduced within rounding. It makes no statement about model adequacy, the choice of covariates, or the clinical interpretation of the exposure findings. The sex-stratified simulation discrepancy is left open and is not interpreted.
