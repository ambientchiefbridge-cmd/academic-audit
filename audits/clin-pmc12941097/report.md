# Audit Report: clin-pmc12941097

## Target Work & Canonical Source Anchors

This audit examines Rosa et al. (2026), "Therapeutically Motivated Cannabis Use for Anxiety: Daily and Longitudinal Reductions Vary Between Flower and Edible Products," in IJERPH (DOI 10.3390/ijerph23020224, PMCID PMC12941097, NCT03491384). Verification used the cached PMC JATS XML (SHA-256 prefix 4df8493b367a), the NCT03491384 ClinicalTrials.gov JSON (prefix f5bcdc3754d3), and OpenAlex metadata for all 29 DOI-bearing references.

Cross-audit metadata links L Cinnamon Bidwell, Angela D Bryan, and the University of Colorado Boulder to clin-pmc12066606 (arithmetic and NHST findings). That link informed triage only; every verdict here rests strictly on PMC12941097.

## Audited Claims & Verbatim Quotes

In Results section 3.3, the text reports: "A similar pattern emerged with participants in the CBD-dominant group when compared to the THC-dominant group (β = 0.03, 95% CI [−0.03, −0.002], p = 0.04)."

In Table 1, Flower CBD (n = 81) prints "More than one race/ethnicity" as "5 (6.1)", while Flower THC (n = 74) prints "7 (9.4)" in three rows (Unemployed/other, Hispanic/Latino, and More than one race/ethnicity). Table 1's footnote states "all other measures had number of participants (percentage within the group)." Control anchors include Table 2's "F (1, 334) = 9.46, p = 0.002", section 3.3's "F (2, 6027) = 2.93, p = 0.053", and Reference 1 (Azcarate et al. 2020, DOI 10.1007/s11606-020-05800-7).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Deterministic regression verification confirms an interval impossibility in section 3.3: beta = +0.03 lies completely outside its own strictly negative 95% confidence interval [-0.03, -0.002]. Deterministic contingency checks confirm Table 1 percentage mismatches: 5/81 equals 6.173% (rounds to 6.2%, not 6.1%) with all 81 participants summed across ethnicity rows, and 7/74 equals 9.459% (rounds to 9.5%, not 9.4%) across three Flower THC rows.

Table 1 also repeats identical Age SDs across Flower and Edible arms (14.5, 16.2, 13.6 in both triplets), and its footnote reports F(1, 339) = 21.30, p = 0.002 (exact p = 5.58e-06, below the kernel's 0.005 delta cutoff). Control checks reproduced cleanly for F(1, 334) = 9.46 (exact p = 0.00227), F(2, 6027) = 2.93 (exact p = 0.05347), and all 29 DOI references.

## Counterfactual Mechanism & Sensitivity Analysis

The symmetric center of [-0.03, -0.002] is -0.016 (SE = 0.0071), so merely adding a minus sign to 0.03 still places beta on the lower bound; either the slope or an interval limit was mis-transcribed. In Table 1, standard half-up rounding appears in 44/74 (59.459% to 59.5%) and 33/74 (44.595% to 44.6%), ruling out uniform truncation for the 9.4% and 6.1% cells.

## Falsification Checks & Alternative Explanations

Three automated leads were ruled out. Introduction paragraph 7 discloses that this is a preregistered secondary outcome of NCT03491384 extending Bidwell et al. (2024), ruling out endpoint divergence. Automated bounded-scale leads misapplied GAD-7 bounds [4, 21] to 14-day substance-use counts [0, 14]. Table 2's footnote F(1, 334) implies N = 336 versus 345 enrolled, indicating 9 missing baseline values and ruling out header-n GRIM checks on Table 2.

## Limitations & Scope of Verdict

This audit confirms a slope-interval impossibility in section 3.3 and percentage mismatches in Table 1 without raw REDCap data; no further inference is drawn.

License and provenance: CC0-1.0 report, Apache-2.0 code, antigravity-batch50.
