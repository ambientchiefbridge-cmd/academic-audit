# Audit Report: ml-pmc11564093

## Target Work & Canonical Source Anchors

This audit examines Shen et al. (2024), "Nonlinear dynamics of multi-omics profiles during human aging," in Nature Aging (DOI 10.1038/s43587-024-00692-2, PMCID PMC11564093). Stanford University School of Medicine investigators profiled 108 longitudinal participants across ten omics layers with NIH funding (226-day review). All checks anchor to canonical PMC JATS XML (SHA-256 prefix da5e5fc1c184) and OpenAlex snapshots. The XML front matter includes a July 15, 2026 Editor's Note alerting readers that some aging-peak analyses are under review with author agreement.

Prior corpus audits record a confirmed link sharing team members Xiaotao Shen and Xin Zhou (ml-pmc13012505, contingency margin impossibility and clean controls).

## Audited Claims & Verbatim Quotes

With no main-text tables, verification targeted explicit counts, proportions, and DOIs in Results. Section 2.1 (`/pmc-articleset/article/body/sec[2]/sec[1]/p[2]`) states: "Interestingly, using this approach, 81.03% of molecules (9,106 out of 11,305) exhibited changes in at least one age stage compared to the baseline (Fig. 1e and Extended Data Fig. 2a )."

Control claims include linear features ("749 out of 11,305, 6.6%"), transcript share ("8,556 out of 11,305, 75.7%"), specimen totals ("5,405 biological samples" across 1,440 blood, 926 stool, 1,116 skin, 1,001 oral, and 922 nasal swabs), and reference 1 (DOI 10.1038/s41582-019-0244-7).

## Deterministic Forensic Verification

Contingency verification confirms a percentage-to-count impossibility in the headline nonlinear proportion. Exact division of 9,106 by 11,305 yields 80.5484% (80.55%), contradicting the printed 81.03% by 0.48 percentage points, nearly 100 times the 0.005-point two-decimal rounding bound.

All control checks pass cleanly: 749 / 11,305 = 6.63% (6.6%), 8,556 / 11,305 = 75.68% (75.7%), specimen counts sum exactly to 5,405 (and raw feature counts sum to 135,239), and all 50 checked DOIs match OpenAlex records.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Reconciling 81.03% requires shifting either the numerator from 9,106 to 9,160 (+54 features out of 11,305) or the denominator from 11,305 to 11,238 (-67 features). Because adjacent sentences apply the denominator 11,305 accurately (749 / 11,305 = 6.6%; 8,556 / 11,305 = 75.7%), the gap indicates an unsynchronized percentage or numerator left over from an earlier filtering pass.

## Falsification Checks & Alternative Explanations

We tested whether 81.03% could represent an unweighted across-omics average, weighting, or missing-data exclusions. The very next sentence explicitly marks an across-omics mean as "(mean, 16.2%)", whereas the audited sentence pairs 81.03% directly with the unweighted ratio "(9,106 out of 11,305)". Methods (`/pmc-articleset/article/body/sec[4]/sec[9]/p[2]`) confirm no post-preprocessing data exclusions, ruling out hidden denominator shrinkage.

## Limitations & Scope of Verdict

This audit checks internal JATS XML arithmetic and citations without executing the external GitHub R scripts or evaluating the DE-SWAN peak-detection pipeline cited in the July 15, 2026 Editor's Note. The confirmed 0.48-point ratio discrepancy is numerically modest and independent of that editorial review.

License: Audit text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.
