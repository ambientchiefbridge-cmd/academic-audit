# Forensic Audit Report: psyc-pmc8016315

## Target Work & Canonical Source Anchors

This audit examines "Public willingness to participate in personalized health research and biobanking: A large-scale Swiss survey" by Caroline Brall, Claudia Berlin, Marcel Zwahlen, Kelly E. Ormond, Matthias Egger, and Effy Vayena in PLoS ONE (2021; DOI: 10.1371/journal.pone.0249141; PMCID: PMC8016315; OpenAlex: W3149399312; published 2021-04-01; editor Angeliki Kerasidou). Canonical JATS XML was fetched from PubMed Central (SHA-256: 59fb16f43a41886cc9f9261f5d088cfd1b39c0bb343e3f1d8676bd184d035e88) alongside OpenAlex records. Funding (SNSF grant 157556; ETH Zurich), dataset DOI 10.3929/ethz-b-000474690, and no competing interests are disclosed.

Cross-audit links note Matthias Egger and University of Bern on appl-pmc8546498, nutr-pmc2020496, and nutr-pmc2844943, Stanford University on psyc-pmc8196355, and PLoS ONE on clin-pmc5884496, psyc-pmc12857977, and psyc-pmc13422854; these guided screening priority only.

## Audited Claims & Verbatim Quotes

Results report: "We received a total of 5,156 responses, representing an overall response rate of 34.1%. We received 950 responses after the initial invite, 2,834 after the first reminder and 1,372 after the second reminder. ... We deleted 70 responses ... The final analysis thus contained 5,086 complete responses (a 33.7% response rate after excluding incomplete questionnaires)." Table 1 prints unweighted counts beside weighted percentages and modified Poisson adjusted relative proportions (aRPs) with 95% CIs, including total willingness 53.57% [51.86, 55.26], household size 3 to 5 aRP 0.91 [0.81, 1.02], and 6+ persons aRP 0.76 [0.59, 0.99]. Three reference DOIs were anchored: Flores et al. (10.2217/pme.13.57), Zou (10.1093/aje/kwh090), and Porteri et al. (10.1186/1472-6939-15-81).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Eight deterministic checks verified contingency margins, confidence intervals, and citations. Both response rates matched the 15,106 frame (5,156/15,106 = 34.13%; 5,086/15,106 = 33.67%), waves summed to 5,156, and exclusions totaled 70 (63 + 4 + 3). All 13 Table 1 blocks summed to exactly 5,086 (including explicit missing rows), weighted shares summed to 99.99% to 100.00%, and all six Table 2 rows summed to 99.9% to 100.1%. Every Table 1 estimate fell inside its 95% CI. All 29 checked DOI references out of 30 matched OpenAlex cleanly, and anchored citations achieved title Jaccard 1.0.

## Counterfactual Mechanism & Sensitivity Analysis

Any unrecorded exclusion, miscounted subgroup row, or transposed bound would break exact closure at 5,086 or violate log-scale symmetry for Poisson aRPs. Differences between unweighted counts and weighted shares (Italian-region sample 1,463/5,086 = 28.8% versus weighted 4.72%) reflect deliberate minority-region oversampling and survey weights.

## Falsification Checks & Alternative Explanations

Methods document STATA 15 survey weighting by gender, age, and language region and modified multivariable Poisson regression (Zou 2004). Mild two-decimal asymmetry near unity (female sex 1.01 [0.94, 1.07]) sits within 0.005 rounding bounds.

## Limitations & Scope of Verdict

This clean verdict covers published tables, text arithmetic, disclosures, and 29 audited DOI references in PMC8016315. It does not re-estimate survey weights or regressions from external ETH Zurich microdata or inspect supplementary tables S1 and S2.

Disclosure: Audited under antigravity-batch50; report text is released under CC0-1.0 and supporting verification code under Apache-2.0.
