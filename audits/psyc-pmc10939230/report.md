# Audit Report: The therapeutic alliance between study participants and intervention facilitators is associated with acute effects and clinical outcomes in a psilocybin-assisted therapy trial for major depressive disorder.

- Work ID: `psyc-pmc10939230`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0300501`
- PMCID: `PMC10939230`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc10939230` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10939230&retmode=xml` (SHA-256: `8cf9770027cb483f1e3b7087c280b385b672df1a43bb2bfb679b902fc70ed1b6`)
- `ctgov_nct03181529` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03181529` (SHA-256: `9992e5b5151aec632d284bcead1a8ef6379edb51747efe538cd6715a040189fa`)

The source reports a 2024 analysis of a psilocybin-assisted therapy trial for major depressive disorder. Twenty-four participants completed the full intervention. The working alliance inventory, short revised (WAI-SR), was collected at the final preparatory session and one week after each of two psilocybin sessions. The paper states that four participants did not complete the WAI-SR at the preparatory session, that four did not complete the psychological insight item, and that the sample for the session analysis was n = 20. The cached full text has four tables and no figures. The editorial record gives a received date of 2023-07-17, an acceptance date of 2024-02-23 and a publication date of 2024-03-14. The article cites trial registration NCT03181529 and an OSF data deposit. The registry record was cached but not compared against the paper, and the OSF deposit was not accessed.

## Audited Claims & Verbatim Quotes

Table 1 reports paired comparisons of WAI-SR subscale and total scores, with means, standard deviations, t values, p values and Cohen's d. The verbatim Table 1 text used as the locator for four checks is: "Bond 18.55 1.70 19.29 2.12 1.56 .135 .34 Goal 17.40 3.28 17.79 3.56 .50 .620 .11 Task 14.85 2.80 17.17 3.70 3.99 < .001 *** .65 Total 50.80 6.55 54.25 8.27 2.40 .027 * .43".

The abstract reports the total-alliance correlations used as the locator for three checks: "A stronger total alliance at the final preparation session predicted depression scores at 4 weeks ( r = -.65, p = .002), 6 months ( r = -.47, p = .036), and 12 months ( r = -.54, p = .014)".

The methods state the test used for Table 1: "Next, we used paired samples t tests to compare alliance scores from the final preparatory session to one week following the second". The methods also state that "Pearson correlations and t-tests are robust against violations of the normal distribution assumption", which is the only description of the correlation method in the cached text.

## Deterministic Forensic Verification

Seven rows were run through the `nhst` kernel and all seven returned REPRODUCED_CLEAN. The sealed rows are the four Table 1 paired t-tests (19 degrees of freedom, from n = 20 minus one) and three Pearson correlations from the abstract at the final preparatory session (18 degrees of freedom, from n = 20 minus two) at 4 weeks, 6 months and 12 months. The t and r values and the printed p values are printed in the source. The degrees of freedom are derived from the stated n = 20. The recomputed p values are derived from two-sided t distributions.

Table 1 recomputed p values at 19 degrees of freedom: Bond t = 1.56 gives p = 0.1353 (printed .135). Goal t = 0.50 gives p = 0.6228 (printed .620). The printed p is reproduced when the unrounded t lies between 0.5034 and 0.5048, which is inside the rounding band of the printed t (0.495 to 0.505), so the Goal row is counted as reproduced. Task t = 3.99 gives p = 0.00078 (printed below .001). Total t = 2.40 gives p = 0.0268 (printed .027).

Correlation at 4 weeks: r = -.65 gives p = 0.0019 (printed .002). Correlation at 6 months: r = -.47 gives p = 0.0365 (printed .036). The printed p lies inside the band of 0.0343 to 0.0388 implied by rounding r, so this row sits near the rounding edge and is listed for that reason. Correlation at 12 months: r = -.54 gives p = 0.0140 (printed .014).

Cohen's d in Table 1 did not reproduce. The paper does not state a formula for d. The printed values are compared with derived candidates. Bond is printed as .34, with d_z = 0.349, d_av = 0.387 and d_pre = 0.435. Goal is printed as .11, with d_z = 0.112 and d_av = 0.114, which match. Task is printed as .65, with d_z = 0.892, d_av = 0.714, d_pooled = 0.707, d_pre = 0.829 and d_post = 0.627. Total is printed as .43, with d_z = 0.537, d_av = 0.466 and d_pre = 0.527. No candidate reproduces the Bond, Task or Total value. No kernel check type covers effect sizes, so the d values were not sealed and are listed as unresolved.

Star levels in Tables 2 to 4 were recomputed for all 48 cells that carry stars, using a two-sided t test on r with n - 2 degrees of freedom. At the n stated in each table header, 44 cells agree and 4 do not. The four are the Table 3 MEQ one-week rows for Bond after session 1 (r = .416, printed one star, p = 0.0681 at n = 20) and Task after session 2 (r = .439, printed one star, p = 0.0528 at n = 20), and the Table 3 insight rows for Goal after session 1 (r = .481, printed one star, p = 0.0593 at n = 16) and Goal after session 2 (r = .596, printed four stars, p = 0.0148 at n = 16). The footnote does not define four stars.

These disagreements depend on the n used for each row. The one-week MEQ rows agree at n = 24 (Bond after session 1 p = 0.0432, Task after session 2 p = 0.0319). The one-week insight rows agree at n = 20 except for the four-star marking. The final-preparatory insight rows agree at n = 16, and the final-preparatory MEQ rows agree at n = 20. Under this n pattern 47 of 48 cells agree, and the only remaining disagreement is the undefined four-star marking. The paper does not state the n for the one-week rows, so those rows are reported and not counted.

Text-to-table check: the paragraph on total alliance states "3 months (r = .42, p = .041)" for the session 1 row. Table 2 prints -.420 with one star. The recomputed p at n = 24 is 0.0410, which matches the printed text p, while n = 20 gives 0.0652. The sign in the text is positive, while the table is negative, so the text is discrepant in sign. This is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The seven sealed rows depend only on printed statistics, the stated n and the printed p values. For Table 1 Goal, the printed p of .620 requires an unrounded t between 0.5034 and 0.5048, and both values round to the printed 0.50. For Task d (printed .65), the implied standardizer must lie between 3.542 and 3.597, computed as 2.32 divided by 0.655 and by 0.645. The pooled SD is 3.281 and the post-session SD is 3.70, so neither SD in the table reproduces it. No counterfactual formula is asserted for d.

For the Table 3 MEQ one-week rows, the printed stars require n = 24. At n = 20, Bond after session 1 gives p = 0.0681 and Task after session 2 gives p = 0.0528, so neither would carry a star at the .05 level. At n = 24 they give p = 0.0432 and p = 0.0319. The printed text p of .029 for Bond after session 2 (r = .447) matches n = 24 (p = 0.0285) and not n = 20 (p = 0.0482). The Table 2 one-week text p values also match n = 24: 0.0410 for session 1 at 3 months, 0.0063 for session 1 at 12 months and 0.0095 for session 2 at 3 months. The source therefore uses one n for the final-preparatory rows and a different n for the one-week rows, and the diagram marks the counted rows and the uncounted rows.

## Falsification Checks & Alternative Explanations

The final-preparatory t tests and abstract correlations use n = 20, which the paper states as the sample size, so their degrees of freedom are not an assumption beyond the text. The abstract correlations match n = 20 at 4 weeks (p = 0.0019), 6 months (p = 0.0365) and 12 months (p = 0.0140). These are the only correlation rows counted as checks.

The first alternative explanation for the four disagreements is that the analysed n differs by row because of exclusions. The paper reports four participants with missing WAI-SR at the final preparatory session and four with a missing psychological insight item. Under that explanation the one-week rows use n = 24 for the MEQ and n = 20 for insight, and the disagreements disappear. The paper does not state the n for each row. A mismatch that disappears under another plausible, undisclosed denominator is not a finding under the audit rules, so the four disagreements are listed and not counted.

The second alternative explanation for the Table 1 Cohen's d values is a different standardizer, such as the pooled SD, the average SD, the pre-session SD, the post-session SD or the SD of the difference. The candidates in the deterministic section do not reproduce the Bond, Task or Total values. The discrepancy is listed as unresolved. It is not counted because no kernel check covers effect sizes and the formula is not stated.

The four-star marking in Table 3 is not defined in the footnote, which lists one, two and three stars. This is a typesetting discrepancy and is not counted.

The text sign for the session 1 three-month correlation (+.42 in the text against -.420 in Table 2) is a sign discrepancy in the text. It is not counted.

The authors note that several variables violated normality and state that they proceeded because Pearson correlations and t tests are robust. The text reports no multiplicity correction for the 80 correlation cells in Tables 2 to 4, so the nominal p values are unadjusted. This is a scope note and is not counted as a recomputation failure.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the seven sealed rows only. Those rows establish that the printed t values, the abstract correlations, the printed p values and the stated n = 20 are internally consistent. They do not endorse the Cohen's d values, the star levels of the one-week rows, or the interpretation in the discussion. The source contains no figures, so no figure image was read. The OSF data deposit and the trial registry record were not used in any recomputation. Every number in this report is printed in the source, derived from printed values by the stated formula, or computed with the nhst kernel or a two-sided t distribution on the stated degrees of freedom. The verdict applies to the paper as published and does not address any other version of the manuscript.
