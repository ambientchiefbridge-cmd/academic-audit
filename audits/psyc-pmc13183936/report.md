# Audit Report: Acute and chronic dosing of the GABA A alpha 2,3 selective agonist BAER-101 do not alter behavior but may impact auditory-evoked EEG responses in adults with fragile X syndrome.

- Work ID: `psyc-pmc13183936`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-026-44380-0`
- PMCID: `PMC13183936`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13183936` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13183936&retmode=xml` (SHA-256: `9c5f0305c02e480e52f49225d56d004cf1ff54a0a056941b974bbb77ee53441b`)
- `ctgov_nct03140813` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03140813` (SHA-256: `faecf52955861654aac774c4080907883b208cbd99160cfc512811d6f369b9e3`)

The target is a double-blind, placebo-controlled, three-period trial in adults with fragile X syndrome. Participants received BAER-101 at 5 mg (low dose) or 15 mg (high dose) twice daily, or placebo, with an acute pre- and post-dose session and a chronic session after two weeks of dosing. Table 1 reports N = 13 at baseline and a mean age of 29.73 years (SD 7.96). The audit used the cached JATS XML and the registry record listed above. Sample sizes per model were not printed in the extracted text, so they were not recomputed.

## Audited Claims & Verbatim Quotes

Four omnibus F-test p-values from the behavioural results were audited. Each is quoted verbatim from the Results:

- Distractibility errors, chronic condition: "In the chronic condition, there was a marginal effect of treatment, ( F (2, 20.61) = 2.65, p = 0.09)."
- Caregiver CGI-I: "There was no impact of treatment on clinician-rated scores of improvement, F (2, 24) = 0.46, p = 0.64."
- Alertness, standard deviation of RT: "There was a significant effect of treatment ( F (2,32) = 4.86, p = 0.01) on change in the standard deviation of the RT during the Alertness task."
- Chronic drug effect on words remembered: "in the chronic treatment condition, there was a marginal effect of drug ( F (2, 22) = 3.13, p = 0.06)"

The Methods state the analysis model: "Linear mixed-effects models (LME) LME with a random intercept for participant were used to assess the effects of treatment (Placebo, Low-dose, High-dose) on behavioral change scores." They also state: "Follow-up pairwise tests were corrected for multiple comparisons using Tukey's method."

## Deterministic Forensic Verification

Four `nhst` checks were run. Each recomputes the p-value from the printed F statistic and degrees of freedom, and compares it with the printed p-value at the printed number of decimals.

- chk-1 (F(2, 20.61) = 2.65, printed p = 0.09): recomputed p 0.0946. Clean at two decimals.
- chk-2 (F(2, 24) = 0.46, printed p = 0.64): recomputed p 0.6367. Clean at two decimals.
- chk-3 (F(2, 32) = 4.86, printed p = 0.01): recomputed p 0.01435. Clean at two decimals.
- chk-4 (F(2, 22) = 3.13, printed p = 0.06): recomputed p 0.06364. Clean at two decimals.

All four checks reproduce, so the verdict is REPRODUCED_CLEAN.

Derived checks on the follow-up pairwise tests were not counted as verifier checks, because the verifier does not model the Tukey adjustment the Methods describe. The precheck flagged nine statistics. Under a derived Tukey adjustment (studentized range, three treatment levels), six of the seven flagged t-tests reproduce their printed p-values to two decimals (for example, t = 2.2 with df 21.7 gives 0.0937, printed 0.09). The flagged F(2, 32) = 0.31 (printed p = 0.73, recomputed 0.7356) is consistent only if the printed F lies near the top of its rounding interval; the point value rounds to 0.74. This is recorded as a minor discrepancy and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the checks. Each recomputed p-value falls inside the two-decimal tolerance of its printed value at the printed statistic, so the rounding intervals of the statistics were not needed to reach the clean verdicts.

One follow-up statistic was examined and set aside. The chronic distractibility paragraph prints the omnibus test as F(2, 20.61) = 2.65, p = 0.09, and the next sentence prints the pairwise test as t(20.61) = 2.65, p = 0.08. A t of 2.65 on 20.61 df gives an unadjusted two-sided p of 0.0151 and a derived Tukey-adjusted p of about 0.0385, neither of which is 0.08. Under the Tukey adjustment, a printed p of 0.08 corresponds to a t near 2.26 to 2.32. Because the t statistic and its degrees of freedom are identical to the F statistic and its denominator degrees of freedom in the previous sentence, the most plausible explanation is that the F values were copied into the t-test report. The printed p of 0.08 may therefore be correct for an unprinted t statistic. This is a transcription-level inconsistency with a plausible benign explanation, so it is not counted as a finding.

## Falsification Checks & Alternative Explanations

For each counted check, the Methods quote on the LME model was attached as the falsification check. The degrees of freedom are fractional (for example 20.61 and 20.84), which indicates that a denominator degrees-of-freedom approximation was used. The Methods do not name the approximation in the extracted text, so the F tests were recomputed from the printed degrees of freedom only, treated as F distributions with the printed numerator and denominator degrees of freedom.

For the set-aside t-test, three alternatives were considered: the stated Tukey adjustment, rounding of the printed statistic, and a different analysis sample. None reconciles t = 2.65 with p = 0.08. The duplicated statistic and degrees of freedom point to a copying slip rather than a computational error, and the text gives no way to recover the intended t value, so no deterministic defect is asserted.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN and covers four omnibus F-test p-values only. The follow-up pairwise tests were evaluated only as derived, uncounted checks because the verifier does not implement the Tukey adjustment. Table 1 reports N = 13, while the denominator degrees of freedom in the omnibus tests range from 20.6 to 32; the analysed observations per model were not stated in the extracted text, so these degrees of freedom were not reconciled to a sample size. Only printed statistics were used; no individual-level data, no supplementary tables, and no figures were examined. The paper's summary that the drug does not alter behaviour is a claim about the overall pattern of results, which this audit does not evaluate.
