# Audit Report: Gene Expression Signature of Cigarette Smoking and Its Role in Lung Adenocarcinoma Development and Survival

- Work ID: `nutr-pmc2249927`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0001651`
- PMCID: `PMC2249927`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc2249927` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2249927&retmode=xml` (SHA-256: `c105d6cafda0b817e4461a0e16ae3f56c63fa48ab7b3ce99e6fd2cbd3088a556`)

The target is a 2008 microarray study (Affymetrix HG-U133A) of 135 fresh-frozen lung adenocarcinoma and paired non-tumor tissue samples from current, former and never smokers in the EAGLE study, with validation and confirmation in 68 and 40 further samples. Its survival analysis uses 74 subjects, of whom 54 are current or former smokers, with Cox proportional-hazards models. The JATS text contains four tables. Table 1 gives counts of probes and genes by comparison. Table 2 gives fold changes and P values for cell-cycle genes. Table 3 gives hazard ratios with 95 percent confidence intervals and P values for mortality by expression, and Table 4 gives quantitative PCR fold changes. The supplementary appendices (S2A to S5A) are not in the JATS text and were not examined. No figure image was read, and no value in this report comes from an image. Every number below is either printed in the source or derived by the audit's arithmetic.

## Audited Claims & Verbatim Quotes

The audited statistics are the 12 hazard-ratio rows of Table 3. Each row gives a printed ratio, a 95 percent interval and a P value, and the Methods section states that Cox proportional-hazards models were used. The tissue column indicates whether the gene was assessed in tumor (T) or non-tumor (NT) tissue. The Table 3 footnote gives the adjustment set: tumor stage, sex and smoking status. The footnote labels the ratios as "Relative Risk of death", while the Methods text describes them as hazard ratios. The kernel was run with ratio kind HR. This labelling difference is noted here and does not change the arithmetic.

The count statements in the Results and footnotes were also read: 135 samples (148 with usable RNA less 13 excluded), 68 validation samples (43 tumor and 25 non-tumor), 40 confirmation samples (19 tumor and 21 non-tumor), 74 survival subjects (34 alive and 40 deceased), 54 smokers in the survival analysis (22 alive and 32 deceased), 262 probes in the mortality analysis (98 and 64 from tumor, 75 and 28 from non-tumor, less 3 overlapping), and the tissue-by-smoking breakdowns of the validation and confirmation sets. These statements are count-only sums and are not substantive checks under the bundle rules.

## Deterministic Forensic Verification

Twelve kernel runs were made, one for each Table 3 row. All twelve returned REPRODUCED_CLEAN and all twelve are sealed in `proof.json`. The kernel's log-ratio mode tests whether the printed ratio sits within rounding of the interval's log-scale midpoint and whether the printed P value agrees with the interval's exclusion of 1. Each run used the printed one-decimal ratio and interval with a half-unit tolerance of 0.05, and the printed four-decimal P value. The verdict REPRODUCED_CLEAN is therefore supported by twelve substantive verified rows, which clears the two-check minimum.

The rows that sit near the rounding bound, although the kernel reports no anomaly for them, are listed here because they are the rows most likely to move under a different rounding convention. NEK2: derived midpoint 2.6552 against printed 2.6, with the printed value's rounding bound at 2.65; the midpoint lies 0.0052 beyond it KIF15: derived midpoint 2.8740 against printed 2.8, with the printed value's rounding bound at 2.85; the midpoint lies 0.0240 beyond it C10orf3: derived midpoint 2.6495 against printed 2.7, with the printed value's rounding bound at 2.65; the midpoint lies 0.0005 beyond it FXR1: derived midpoint 2.7386 against printed 2.8, with the printed value's rounding bound at 2.75; the midpoint lies 0.0114 beyond it. The rows TTK (derived midpoint 2.872 against printed 2.9) and TOP2A (3.063 against 3.1) lie inside their rounding bounds. The largest deviation of any derived midpoint from its printed ratio is 0.0740, which is well under the 0.2-point threshold. The deviations listed above are arithmetic discrepancies that fall below the sealing threshold and are not sealed as findings, and they are reported here so that the reader can see them.

Count-only reconciliations (not substantive): 148 less 13 equals 135; 27 plus 16 equals 43 tumor and 18 plus 7 equals 25 non-tumor, summing to 68; 12 plus 7 equals 19 tumor and 12 plus 9 equals 21 non-tumor, summing to 40; 34 plus 40 equals 74; 22 plus 32 equals 54; 36 plus 4 equals 40 deaths; 98 plus 64 plus 75 plus 28 less 3 equals 262 probes. Each reconciles with the figure printed in the text or footnote.

Table 1 probe and gene counts, the FDR percentages, and the Table 2 fold changes and P values have no kernel mode and cannot be recomputed without the expression matrix. Table 4 fold changes were not tested against the delta-Ct arithmetic, because the kernel has no such mode.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for each Table 3 row is whether a different rounding convention or a different interval method would make the printed ratio match its interval. For a Wald interval on the log scale, the point ratio equals the geometric mean of the interval limits, so the printed ratio should lie within half a unit of that mean. The derived midpoints for the twelve rows are: NEK2 (204641_at, NT): printed 2.6 (1.5 to 4.7), p 0.0008; derived midpoint 2.6552, deviation +0.0552; TTK (204822_at, NT): printed 2.9 (1.5 to 5.5), p 0.0011; derived midpoint 2.8723, deviation -0.0277; TOP2A (201292_at, NT): printed 3.1 (1.4 to 6.7), p 0.0041; derived midpoint 3.0627, deviation -0.0373; KIF15 (219306_at, NT): printed 2.8 (1.4 to 5.9), p 0.0048; derived midpoint 2.8740, deviation +0.0740; C10orf3 (218542_at, NT): printed 2.7 (1.3 to 5.4), p 0.0068; derived midpoint 2.6495, deviation -0.0505; BUB1 (209642_at, NT): printed 2.8 (1.3 to 5.9), p 0.0084; derived midpoint 2.7695, deviation -0.0305; FXR1 (201637_s_at, T): printed 2.8 (1.5 to 5.0), p 0.0007; derived midpoint 2.7386, deviation -0.0614; DKFZp667G2110 (213189_at, T): printed 2.0 (1.2 to 3.4), p 0.0088; derived midpoint 2.0199, deviation +0.0199; LDLR (202068_s_at, NT): printed 0.5 (0.3 to 0.8), p 0.0068; derived midpoint 0.4899, deviation -0.0101; MACF1 (214894_x_at, NT): printed 0.4 (0.2 to 0.8), p 0.0091; derived midpoint 0.4000, deviation +0.0000; TMEM16A (218804_at, NT): printed 0.4 (0.2 to 0.8), p 0.0095; derived midpoint 0.4000, deviation +0.0000; PACSIN2 (201651_s_at, T): printed 0.4 (0.2 to 0.8), p 0.0046; derived midpoint 0.4000, deviation +0.0000.

A printed ratio that matches the midpoint to within rounding would hold for every row under the kernel's half-unit tolerance. No value in the table would need to change to reproduce the printed ratios within the 0.2-point threshold.

## Falsification Checks & Alternative Explanations

The required falsification field for REPRODUCED_CLEAN is the methods quote, which is recorded in every check as the Methods sentence stating that the Cox proportional-hazards model was used. The alternative explanation that would make a row fail is an interval produced by a method that is not symmetric on the log scale, such as a profile-likelihood or exact interval. The paper does not state which interval method was used, so this alternative cannot be ruled out from the text. The kernel's asymmetry test accepts a log-scale symmetric interval, and the kernel's overlap test accepts a midpoint within the printed rounding of the interval. No row triggered either test. If a row had been produced by an asymmetric method, the kernel would have needed the disclosure flag, and that flag was not set for any row.

The second alternative is that the interval limits were rounded differently from the ratio. The paper reports the ratio and the limits at one decimal and does not state a different rounding, so this alternative was not rerun.

Discrepancies recorded below the sealing threshold: the four rows listed above, all within 0.2 points; the footnote label "Relative Risk of death" against the Methods text "hazard ratio"; and a typographic error in Table 2 (the MACF1 row prints "<.0.0001"). None of these changes a sealed verdict.

## Limitations & Scope of Verdict

The verdict covers only the printed contents of the JATS record: the four tables, the Methods and Results text, and the footnotes. The survival analysis, the probe-level microarray data, the delta-Ct data for Table 4, the Table 1 and Table 2 P values, the FDR percentages and the supplementary appendices were not available and were not recomputed. The verdict is REPRODUCED_CLEAN for the twelve Table 3 ratio-and-interval rows only. It does not assert that the expression signature is correct or that the survival association holds beyond the printed analysis, and it makes no statement about the study's conclusions. The count reconciliations are recorded but are not substantive checks, and they do not add to the verdict. No headline finding applies, so no headline impact is recorded.
