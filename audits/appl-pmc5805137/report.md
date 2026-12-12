# Audit Report: Assembly of functionally integrated human forebrain spheroids.

- Work ID: `appl-pmc5805137`
- Track: `applied-econ`
- DOI: `10.1038/nature22330`
- PMCID: `PMC5805137`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc5805137` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5805137&retmode=xml` (SHA-256: `2de8ef823c981f2138749aaa3728fb7055bfcd28b761972d434299d4fa0e33b1`)

The target is 'Assembly of functionally integrated human forebrain spheroids.', published in the journal recorded in the header. The canonical source is the PMC JATS XML recorded above. The statistics audited here are printed in the figure legends of the main article, where each F statistic appears with its degrees of freedom and a printed p-value. The Methods Statistics paragraph names the Student t-test, Mann-Whitney U test, chi-square test and ANOVA with post hoc tests. Figure images were not digitized for this audit. Every value in this report is printed in the source, derived by the deterministic kernel from printed values, or derived by the auditor with scipy.stats from printed values.

## Audited Claims & Verbatim Quotes

Three F statistics printed in the figure legends with their degrees of freedom and a p-value were counted as checks. Each quote in proof.json was extracted with the desk.py quote tool and is verbatim from the JATS source.

- chk-4 (printed): one-way ANOVA for cells at 17 days after assembly, F(2, 32) = 8.24, P = 0.001.
- chk-5 (printed): one-way ANOVA, rim versus outside region, F(2, 30) = 22.12, P < 0.001.
- chk-6 (printed): one-way ANOVA across four cell groups, F(3, 719) = 5.86, P < 0.001.

Three further legend statistics were examined and are described in the limitations but not counted: F(2, 91) = 3.0, P = 0.50 (saltation length); F(2, 15) = 0.20, P = 0.81; and F(1, 15) = 0.16, P = 0.68 (ventral forebrain induction, two-way ANOVA).

## Deterministic Forensic Verification

The nhst kernel recomputes the upper-tail p-value of each printed F statistic at its printed df and compares it with the printed P at the printed precision. For F(2, 32) = 8.24 the recomputed p is 0.0013, which rounds to the printed 0.001. For F(2, 30) = 22.12 it is 1.25e-06, below the printed bound of 0.001. For F(3, 719) = 5.86 it is 0.00059, also below 0.001. The kernel returns REPRODUCED_CLEAN for all three. The parameters used are listed in proof.json. Values in this section are derived by the kernel or by scipy.stats from printed values.

These checks test the internal consistency of the printed statistic, df and P triplets. Group sizes are not fully printed for every legend, so the df were taken as printed and were not reconciled with cell counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from a printed F to a recomputed p and a per-check verdict. For chk-4, the rounding bounds of the statistic (8.235 to 8.245) give recomputed values of about 0.0013, which round to 0.001 at the printed precision. For chk-5 and chk-6 the recomputed values sit well below the printed bounds, so modest changes in df would not alter the verdicts.

For the uncounted lines, F(2, 91) = 3.0 recomputes to 0.0547 (0.0522 to 0.0574 across rounding bounds), against the printed 0.50. F(2, 15) = 0.20 recomputes to 0.8209 (0.8169 to 0.8249) against 0.81, and F(1, 15) = 0.16 recomputes to 0.6948 (0.6903 to 0.6993) against 0.68. None of the three differences changes a significance decision at 0.05.

## Falsification Checks & Alternative Explanations

The printed P = 0.50 for F(2, 91) = 3.0 was not counted as a finding because the recomputed 0.0547 rounds to 0.05 at two decimals, so a misplaced zero (0.50 for 0.05) is a plausible transcription explanation, and the legend's wording ('one-way ANOVA, interaction') leaves the exact model unclear. The 0.81 and 0.68 values differ from the recomputed values by about 0.01; printing F to two decimals from unrounded values close to the bounds, or a slightly different error df, could explain differences of that size. None is a deterministic defect under the policy of the audit.

The legends also contain t-tests and Mann-Whitney tests that print no test statistic, and several P = 0.001 entries whose recomputed values are below 0.0005; these were not recomputed or counted.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on three counted checks drawn from the main-article figure legends in the cached JATS XML. It does not cover the three uncounted legend p-values described above, which do not reproduce at the printed precision; readers may wish to consult the authors' source data for those panels. Figure images were not digitized, Extended Data legends were read only where they appear in the XML, and supplementary material was not searched. The audit does not evaluate the experimental design, sample sizes, or whether the conclusions follow from the data. Values in this report are printed in the source, derived by the kernel from printed values, or derived by the auditor with scipy.stats from printed values.
