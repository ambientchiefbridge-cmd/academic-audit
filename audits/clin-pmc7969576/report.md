# Audit Report: Prolonged ketamine infusion modulates limbic connectivity and induces sustained remission of treatment-resistant depression.

- Work ID: `clin-pmc7969576`
- Track: `clinical-trials`
- DOI: `10.1007/s00213-021-05762-6`
- PMCID: `PMC7969576`
- Journal: Psychopharmacology

## Target Work & Canonical Source Anchors

The target is an open-access report published in Psychopharmacology in 2021. Its abstract describes 23 adults with treatment-resistant depression who received a 96-hour intravenous ketamine infusion with clonidine, followed by clinical follow-up to 8 weeks and resting-state functional MRI before and 2 weeks after the infusion. The paper cites ClinicalTrials.gov record NCT01179009 as its registration.

Two canonical sources were used. The first is the PMC JATS XML of the article (`pmc_pmc7969576`, `jats_xml`, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7969576&retmode=xml`, SHA-256 `92c7ec2e30384264a2b54037fb32b0a59675df579d2eae3cdf639b526291b856`). The second is the ClinicalTrials.gov v2 JSON record (`ctgov_nct01179009`, `clinicaltrials_json`, `https://clinicaltrials.gov/api/v2/studies/NCT01179009`, SHA-256 `e2e4e4aa6cde809b7059bee0216ea37b02ce5f2301af31f209300d0f2ca54b34`). Every quotation in this report was extracted from the JATS XML with the verified quote tool. Registry fields were read from the JSON record.

## Audited Claims & Verbatim Quotes

The audit covers three claim groups. The first concerns the number and identity of primary outcomes, which was examined and is not a counted check. The paper states: "In total, eight primary outcomes (two clinical + six neuroimaging) were chosen." The statistical approach section names two of them: "Primary outcomes for this study were improvements in MADRS relative to baseline, and CGI-I—specifically, number of patients scoring “much” or “very much improved.”"

The registry record lists two primary outcomes, both at 8 weeks: "Montgomery-Asberg Depression Rating Scale (MADRS) Total Score" and "Clinical Global Impression (CGI) Global Improvement Score." The registry record contains no neuroimaging primary outcome. This comparison uses the current record only; the archived captures are discussed under the falsification section.

The second claim group concerns four functional connectivity statistics. The paper reports "Connectivity within the DMN decreased 2 weeks after ketamine infusion ( p = 0.003, T = - 3.2, DF = 37; Fig. S4 A-C)" and "Connectivity between sgACC and the remainder of the DMN decreased 2 weeks after ketamine infusion ( p = 0.001, T = - 3.5, DF = 37; Fig. 2a-c )." It also reports "The interaction of time and response yielded a p value of 0.051 (T = 2.0, DF = 37)" and a responder-by-time difference for sgACC-DMN connectivity with p = 0.028 and T = 2.3, DF = 37.

The third claim group is design. The abstract describes the study as "open-label, proof-of-principle," and the limitations section states that "no placebo condition was used."

## Deterministic Forensic Verification

Printed values are the t statistics, degrees of freedom, p values, and participant counts that appear in the quotations above. Derived values are two-tailed p values computed from the printed t statistics with 37 degrees of freedom and rounding bounds computed from the printed precision of T. Registry fields were read from the JSON record and are described below; the registry comparison is not a counted check. No value in this report was read off a figure image.


Checks chk-2 through chk-5 (nhst, two-tailed t test, 37 degrees of freedom, p printed to three decimals) produced these results:

| Check | Printed T | Printed p | Derived two-tailed p | Rounding-bound range of p |
|---|---|---|---|---|
| DMN time effect | 3.2 | 0.003 | 0.00282 | 0.00246 to 0.00323 |
| sgACC-DMN time effect | 3.5 | 0.001 | 0.00123 | 0.00107 to 0.00142 |
| DMN time-by-response interaction | 2.0 | 0.051 | 0.05288 | 0.04750 to 0.05878 |
| sgACC-DMN responder interaction | 2.3 | 0.028 | 0.02719 | 0.02422 to 0.03048 |

Each printed p value lies inside the rounding-bound range. These four checks therefore reproduce at the printed precision and contain no decision mismatch.

Arithmetic on printed counts was also recomputed. Response and remission percentages (16 of 22 = 72.7 percent, printed 73; 13 of 22 = 59.1 percent, printed 59; 11 of 21 = 52.4 percent, printed 52; 8 of 21 = 38.1 percent, printed 38; 8 of 11 = 72.7 percent, printed 73) agree with the printed integers. Table 1 percentages (13 of 23 = 56.5 percent, 10 of 23 = 43.5 percent, 22 of 23 = 95.7 percent, 7 of 23 = 30.4 percent, 15 of 23 = 65.2 percent, 1 of 23 = 4.3 percent) also agree with the printed values. These percentages were not counted as separate checks because they are reported at integer precision and do not test a statistical claim.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram runs from each printed T statistic and its printed degrees of freedom to a two-tailed p value. For each of the four checks, the printed T was varied across its rounding interval (plus or minus 0.05), and the resulting p range was compared with the printed p. All four printed p values fall inside their ranges, so none of the four statistics depends on an unstated adjustment to reproduce.

The sensitivity of the conclusions to the multiple-comparison threshold was also computed. The paper's Bonferroni threshold follows from eight outcomes: 0.05 divided by 8 equals 0.00625 (derived), which matches the stated threshold. The DMN time effect (printed p = 0.003) and the sgACC-DMN time effect (printed p = 0.001) pass that threshold. The sgACC-DMN responder interaction (printed p = 0.028) does not, which agrees with the paper's own statement that it does not pass the corrected threshold. The DMN time-by-response interaction (printed p = 0.051) is above 0.05 at any threshold.

The registry comparison was examined but is not part of the verdict. Its counts are 8 outcomes in the paper's Bonferroni sentence against 2 registered primary outcomes, a difference of 6 (derived), but the reasons in the next section make that difference an unresolved comparison rather than a deterministic defect.

## Falsification Checks & Alternative Explanations

The four nhst checks give no evidence of a decision mismatch. The degrees-of-freedom method for the mixed-effects model is not stated in the paper, and the model's 40 observations with 21 subjects do not allow the printed df of 37 to be reproduced without that method. The checks therefore test the printed T, df and p as a set, not the model fit.

A registry comparison was drafted and then removed from the counted checks after review. The paper cites NCT01179009. The current record for that number describes a randomized, double-blind, parallel design with two arms (a 100-hour infusion and a 40-minute infusion after a placebo infusion) and an actual enrollment of 20. The paper describes an open-label, single-group, proof-of-principle study with N = 23, and its limitations section states that no placebo condition was used. The paper's reference list includes a 2016 pilot randomised controlled trial of a 96-hour ketamine infusion with clonidine. The registry design therefore matches the earlier pilot more closely than the reported study, and the cited record may register a related protocol rather than this study.

The outcome comparison also has a benign reading inside the paper. The statistical approach section states that the primary outcomes were MADRS improvement and CGI-I response, and the current registry lists MADRS and CGI at 8 weeks as its two primary outcomes. Those two match. The sentence that counts eight primary outcomes (two clinical and six neuroimaging) appears in the multiple-comparison paragraph and sets the Bonferroni family. Read that way, the six neuroimaging outcomes are the members of a correction family, not a changed registered endpoint set.

Two archived ClinicalTrials.gov captures (2012-10-18 and 2014-11-08) list a different primary outcome, a reduction in HRSD scores by more than 50 percent over about 5 years. That history concerns the registry record itself and does not settle which study the record describes. The Supplementary Methods (ESM 1) were not in the cached material and were not searched. For these reasons the registry comparison cannot support a deterministic verdict and is recorded only as a discrepancy.

## Limitations & Scope of Verdict

The overall verdict is limited to the four reproduced t-to-p checks. It does not cover the registry comparison described above, which depends on whether NCT01179009 registers this open-label study or the earlier randomized pilot. A reader who needs that answer should consult the registry history and the study team.

The scope excludes the supplement (ESM 1), the Fig. 1 and Fig. 4 image values, and any value read off a figure image. The mixed-model degrees of freedom are not reproducible from the printed information. The Cohen's d value for the one-day MADRS change (d = 1.7) depends on a definition the paper does not state, so it was not recomputed. The sample size behind the hippocampal volume correlation (r = 0.52, p = 0.023) is not printed, so that correlation was not checked.

Other discrepancies were observed and not counted. The registry describes a randomized, double-blind, two-arm design with 20 enrolled, while the paper describes an open-label single-group design with 23 initiated and 21 in the connectivity model. The limbic responder comparison (T = 0.61, DF = 37, printed p = 0.54) yields a two-tailed p of 0.5456 at the printed T. The printed p is reproduced only if T lies near the upper end of its rounding interval, so it is not counted. The response, remission and Table 1 percentages listed above agree with their printed integers and were not counted as checks. A subset of the paper's remaining numbers depends on supplementary tables that were not available.

This verdict describes the printed text only. It makes no statement about the clinical merit of the intervention.
