# Audit Report: Blood n-3 fatty acid levels and total and cause-specific mortality from 17 prospective studies.

- Work ID: `nutr-pmc8062567`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-021-22370-2`
- PMCID: `PMC8062567`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is a 2021 Nature Communications pooled analysis of circulating n-3 polyunsaturated fatty acid (PUFA) biomarkers and mortality across 17 prospective cohorts in the FORCE15 consortium. The main results are hazard ratios (HRs) for total and cause-specific death, shown in Table 2 and summarized in quintile form in Table 3. The canonical source is the PMC JATS XML, retrieved from the NCBI efetch endpoint and pinned by SHA-256 in `source_snapshot.json`. The cached XML contains three tables and two figures. The media manifest lists three supplementary files (MOESM1 to MOESM3) that were not retrieved into the cache. Precheck found no retraction and no linked code repository. The citation-integrity lookup returned HTTP 429, so reference-level checks were not completed.

Rows run: two count-sum checks from Table 1 and Table 2, and 20 HR midpoint checks from Table 2. Rows sealed: 22. Table 3 was also run through the same midpoint check on all 80 quintile HRs, outside the sealed bundle, with no flags. Rows released: none.

## Audited Claims & Verbatim Quotes

The population claim in the Results reads: "The pooled analyses included circulating n-3 PUFA measurements on 42,466 individuals, 15,720 (37%) of whom died during follow-up (Table 1)." Table 2 repeats the death total in its header ("17 cohorts; 15,720 deaths") for all-cause mortality. Table 2 gives HRs with 95% CIs for five fatty acid measures (ALA, EPA, DPA, DHA and EPA + DHA) across four outcomes. The Table 2 footnote states that HRs compare the midpoints of the top and bottom cohort-specific quintiles.

## Deterministic Forensic Verification

Printed values are the cohort sample sizes and death counts in Table 1, the total of 42,466 and 15,720 in the Results text, and the HRs and CIs in Table 2. Derived values are the sums, the death percentage (15,720 divided by 42,466 equals 37.02 percent), and the log-scale CI midpoints.

- C01, individuals: the 17 printed cohort sample sizes sum to 42,466, equal to the printed total. Pass.
- C02, deaths: the 17 printed cohort death counts sum to 15,720, equal to the printed total and to the Table 2 header. Pass. The printed 37 percent falls within its rounding bounds of 36.5 to 37.5 (derived 37.02).
- C03 to C22, Table 2: for each of the 20 HRs, the geometric midpoint of the printed CI agrees with the printed HR within the kernel tolerance. The largest gap is 0.83 percent of the HR (DPA, cancer, printed 0.87 with CI 0.81 to 0.95). The largest asymmetry value is 0.24, against a flag level of 0.35. No row flags.

Table 3, run but not sealed: the same midpoint check on all 80 quintile HRs (Q2 to Q5 for five measures across four outcomes; the Q1 reference is excluded) produced no flags. The largest gap is 0.76 percent of the HR (Q5, CVD, printed 0.79 with CI 0.72 to 0.88). P-for-trend values were not checked.

Sibling variables: Table 1 has two count columns (N adults and N deaths). Both were run, and both pass, so no sibling failed. The pooled means and sex percentages were treated separately (see the next paragraph) and were not counted.

Pooled means in the text, not counted. Weighting each cohort mean by its sample size gives a pooled age of 64.0 years, against the printed "average age was 65 years". The unweighted average of the 17 cohort means is 64.9, which rounds to 65. The printed value therefore reproduces only under the unweighted average, and the paper does not state which denominator it uses. Sample-size weighting of the printed sex percentages gives 52.9 percent women, against the printed "55%". That figure is 54.9 if the MESA cell is read as about 50 rather than the printed 5, which suggests the MESA cell is truncated. Both mismatches are recorded here and left out of the checks. No pooled BMI is printed, so that column could not be tested.

Cause-specific deaths, not counted: CVD (4,571 deaths, 15 cohorts), cancer (4,284, 15 cohorts) and other causes (6,022, 14 cohorts) sum to 14,877, which differs from 15,720. The cause-specific cohort subsets differ from the 17-cohort total and per-cohort cause counts are not printed in the cached XML, so this is not a partition test.

Text consistency: the text states that EPA, DPA, DHA and EPA + DHA are associated with 9 to 13 percent lower all-cause risk, and Table 2 agrees (HRs 0.87 to 0.91). It states an EPA + DHA HR of 0.87 (0.83 to 0.90), which matches Table 2. It states 15 to 18 percent lower risk across the top and bottom quintiles, and Table 3 agrees (Q5 HRs 0.82 to 0.85).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed count sums, which both reconcile, and the Table 2 midpoint checks, which all pass. Changing any one printed cohort count would break its own sum, so no counterfactual adjustment reconciles a discrepancy here.

Rounding sensitivity: the printed 37 percent has bounds of 36.5 and 37.5, and the derived 37.02 falls inside them. For each HR, the kernel uses a half-unit of 0.005 on the printed two-decimal values. A row is flagged only when the midpoint gap exceeds the larger of 2.5 half-units and 3 percent of the HR, and the log-scale asymmetry is at least 0.35. The largest asymmetry in Table 2 is 0.24 and the largest in Table 3 is 0.27, so no row approaches the flag level.

For the pooled age, the sample-size-weighted value (64.0) misses the printed 65 by about 0.5 years, and the unweighted value (64.9) falls inside the rounding bound of 64.5 to 65.5. These are derived values, not printed ones.

## Falsification Checks & Alternative Explanations

The methods quote in the bundle states that cohort-specific HRs were pooled by inverse-variance weighted meta-analysis. Under that method, the CI midpoints should be symmetric on the log scale, and the checks test exactly that.

Alternative one: the printed 15,720 deaths might exclude some cohorts. The sum over all 17 cohorts equals 15,720, so no cohort exclusion is needed to reproduce it.

Alternative two: the pooled age and sex values use a different averaging scheme. Both schemes were computed. The unweighted scheme reproduces the printed age, and neither scheme reproduces the printed sex figure without changing the MESA cell. These are listed above and are not counted.

Alternative three: Table 2 HRs were computed from a different reference quintile. The Table 2 footnote states the midpoint comparison, and the CI midpoints agree with the printed HRs, so the reported scale is internally consistent.

Discrepancies seen but not counted: the pooled age and sex mismatches, the MESA sex cell, and the cause-specific death sum described above.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN rests on two count sums and 20 HR midpoint checks. It does not re-run the meta-analysis, the Cox models, the heterogeneity statistics (I-squared and Q), the random-effects or sensitivity analyses, or the P-for-trend values. The supplementary files were not retrieved, so the cohort-specific percentile values in Supplementary Table 4 were not read and the cohort-level data were not available. Figures 1 and 2 were not read, so no value in this report was read off a figure image. The citation-integrity lookup did not complete. The verdict says nothing about whether the associations are causal or whether the pooled effects are correct.
