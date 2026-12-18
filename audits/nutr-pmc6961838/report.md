# Extreme mortality and reproductive failure of common murres resulting from the northeast Pacific marine heatwave of 2014-2016.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6961838/) in PloS one (2020, [DOI 10.1371/journal.pone.0226087](https://doi.org/10.1371/journal.pone.0226087)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC6961838/#associated-data). The files used here are `pone.0226087.s007.xlsx`, `pone.0226087.s008.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How well do the records behind a seabird die-off during the North Pacific marine heatwave support the reported scale of the event? I reconciled the number of murres recorded during the event year, the number of surveys and the distance covered. These measurements mix standardized monitoring with reports from other sources.

## Audited Claims & Verbatim Quotes

The selected passages include “TOTALS 708 5798 8253 36352 22318 3365 62035” and “47% were described primarily as emaciated;”. The methods anchor reads “event (May 1, 2015 to April 30, 2016)”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- All reported encounters. The paper gives 62035. The calculation gives 62035.
- Survey detections. The paper gives 36352. The calculation gives 36352.
- Rehabilitation records. The paper gives 3365. The calculation gives 3365.
- Total surveys. The paper gives 5798. The calculation gives 5798.
- Kilometres surveyed. Printed 8253. Monthly distances plus three outside programs gives 8273.128. Replacing two program distances with the corresponding regional values in Table 1 gives 8254.11.
- Emaciated at intake. The paper gives 47. The calculation gives 47.2214.
- Oiled at intake. The paper gives 5. The calculation gives 4.754829.
- Chukchi surveys. The paper gives 25. The calculation gives 25.
- Chukchi birds. The paper gives 14. The calculation gives 14.
- Chukchi km. The paper gives 47. The calculation gives 47.28.
- Aleutians surveys. The paper gives 34. The calculation gives 34.
- Aleutians birds. The paper gives 10. The calculation gives 10.
- Aleutians km. The paper gives 39. The calculation gives 38.68.
- Bering Sea surveys. The paper gives 110. The calculation gives 110.
- Bering Sea birds. The paper gives 23. The calculation gives 23.
- Bering Sea km. The paper gives 114. The calculation gives 114.21.
- Gulf of Alaska surveys. The paper gives 423. The calculation gives 423.
- Gulf of Alaska birds. The paper gives 4289. The calculation gives 4289.
- SE Alaska surveys. The paper gives 91. The calculation gives 91.
- SE Alaska birds. The paper gives 11. The calculation gives 11.
- SE Alaska km. The paper gives 124. The calculation gives 124.29.
- Salish Sea surveys. The paper gives 1771. The calculation gives 1771.
- Salish Sea birds. The paper gives 10. The calculation gives 10.
- N Washington surveys. The paper gives 310. The calculation gives 310.
- N Washington birds. The paper gives 884. The calculation gives 884.
- N Washington km. The paper gives 492. The calculation gives 491.96.
- S Washington surveys. The paper gives 381. The calculation gives 381.
- S Washington birds. The paper gives 914. The calculation gives 914.
- S Washington km. The paper gives 564. The calculation gives 563.51.
- N Oregon surveys. The paper gives 476. The calculation gives 476.
- N Oregon birds. The paper gives 1249. The calculation gives 1249.
- N Oregon km. The paper gives 645. The calculation gives 645.15.
- S Oregon surveys. The paper gives 232. The calculation gives 232.
- S Oregon birds. The paper gives 353. The calculation gives 353.
- S Oregon km. The paper gives 345. The calculation gives 345.01.
- N California surveys. The paper gives 403. The calculation gives 403.
- N California birds. The paper gives 357. The calculation gives 357.
- N California km. The paper gives 428. The calculation gives 428.02.

## Deterministic Forensic Verification

I filtered the second worksheet of S2 to the twelve months starting May 2015 and summed each program region separately. I required a unique region and month per row. I used S1 for all rehabilitation encounters. For the other three monitoring programs, Table 1 contributes 164, 975 and 403 surveys, with 20,240, 2,927 and 5,071 detections. Four public counts of 200, 300, 21,435 and 383 complete the total. Those extra terms come from the paper and have not been independently verified.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The Gulf of Alaska series contains 4,289 survey birds over 370.62 kilometres, versus the printed 359. Dividing the count by those distances gives approximately 11.57 and 11.95 birds per kilometre. These are pooled ratios. The published monthly encounter statistics use a different averaging procedure. In the Salish Sea the discrepancy is 2,082.40 versus 2,075 kilometres for ten detections. Substituting the two table values brings the reconstructed total to 8,254.13 kilometres.

## Falsification Checks & Alternative Explanations

The dates, survey counts and bird counts agree in both affected regions. Different revisions to route lengths could explain the difference. In both calculations the three programs outside S2 contribute 381, 1516 and 1125 kilometres. The aggregate distance test allows three kilometres for six whole-kilometre quantities including the printed total and two replacements. The unaffected nine monthly series round to their printed regional lengths. The original gap exceeds even the combined rounding allowance. The two substitutions isolate the disagreement without implying that any surveys were omitted.

## Limitations & Scope of Verdict

These records cannot verify an extrapolation to mortality at sea, attribution of the deaths to a specific mechanism or population consequences. The total is a count of reported encounters across channels. It includes admissions of live birds. There is no individual linkage across these files for testing overlap between reporting systems.

The distance mismatch affects pooled encounter rates. The reported count near 62,000 is unchanged. The population mortality extrapolation was not independently validated.
