# Audit Report: Mosaic human preimplantation embryos and their developmental potential in a prospective, non-selection clinical trial.

- Work ID: `clin-pmc8715143`
- Track: `clinical-trials`
- DOI: `10.1016/j.ajhg.2021.11.002`
- PMCID: `PMC8715143`
- Journal: American journal of human genetics (2021)
- Trial registration: `NCT03673592`

## Target Work & Canonical Source Anchors

- `pmc_pmc8715143` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8715143&retmode=xml` (SHA-256: `682916d6b644bcdb9ad7ffe2810b679acc45ca8fbefc6b54bb5422b3cf37b2ce`)
- `ctgov_nct03673592` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03673592` (SHA-256: `a101ade14856cea9e4369e6b1f5d1a6d3faca22db0776cb481bfe7969718ab33`)

The paper reports two linked studies. The first is a laboratory analysis of 73 blastocysts, each divided into four trophectoderm biopsies and an inner cell mass biopsy, giving 365 biopsies. The second is a multicentre, double-blinded, non-selection trial comparing single-embryo transfers of euploid embryos (group A, n = 484), low-grade mosaic embryos (group B, n = 282) and medium-grade mosaic embryos (group C, n = 131). The only printed table with counts that the kernel can recompute is Table 1, the reproductive outcomes table. Its rows are the positive pregnancy test, biochemical pregnancy loss, miscarriage and live birth, each with a count and a printed percentage per group. The trial registration record and the cached full text were compared with the paper. The supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

The audited table rows are quoted from the JATS table (xpath `.//table-wrap[@id='tbl1']`). The positive pregnancy test row reads "Positive pregnancy test, % (n) 55.8% (270/484) 55.0% (155/282) 55.7% (73/131)". The biochemical pregnancy loss row reads "Biochemical pregnancy loss, % (n) 10.7% (29/270) 12.3% (19/155) 13.7% (10/73)". The miscarriage row reads "Miscarriage, % (n) 12.0% (29/241) 11.0% (15/136) 12.7% (8/63)". The live-birth row reads "Live birth, % (n) 43.4% (210/484) 42.9% (121/282) 42.0% (55/131)". The Results text gives "LBRs of uniformly euploid embryos and low- and moderate-grade mosaic embryos were 43.4% (95% CI = 38.9–47.9%), 42.9% (95% CI = 37.1–48.9%), and 42% (95% CI = 33.4–50.9%)". The methods state "Proportions were compared via the chi-square test or Fisher exact test for 2 × 2 contingency tables." Every count, denominator and percentage in the quoted rows is printed in the source. The denominators are printed in the table cells themselves, so none is derived.

## Deterministic Forensic Verification

Two contingency checks were run on the four count rows of Table 1 and sealed. Together they cover 12 cells: 4 rows by 3 groups. All 12 printed percentages reproduce exactly at the printed precision of one decimal, with no slack.

- chk-1, positive pregnancy test and biochemical pregnancy loss rows: recomputed 270/484 = 55.79 (printed 55.8), 155/282 = 54.96 (printed 55.0), 73/131 = 55.73 (printed 55.7); 29/270 = 10.74 (printed 10.7), 19/155 = 12.26 (printed 12.3), 10/73 = 13.70 (printed 13.7). REPRODUCED_CLEAN.
- chk-2, miscarriage and live birth rows: recomputed 29/241 = 12.03 (printed 12.0), 15/136 = 11.03 (printed 11.0), 8/63 = 12.70 (printed 12.7); 210/484 = 43.39 (printed 43.4), 121/282 = 42.91 (printed 42.9), 55/131 = 41.98 (printed 42.0). REPRODUCED_CLEAN.

No discrepancy was sealed. The kernel reported no margin or percentage mismatch. The overall verdict is REPRODUCED_CLEAN with two substantive checks, which meets the minimum. The verify output lists 2 checks, both REPRODUCED_CLEAN.

Derived values in this section are the row sums and the rates above. All printed values are the counts, denominators and percentages in the source table.

Other rows of Table 1 were not run as kernel checks, and they are listed below with the reason. Gestational age and birth weight have no printed standard deviation or n, so only the containment of each mean in its interval was looked at, which is not a substantive check. The adjusted odds ratios are adjusted for covariates that the Methods list, but the participant data are not printed, so the models could not be refit. By hand, each of the four odds ratios in Table 1 sits within 0.02 of the geometric midpoint of its printed interval (derived), and this was not sealed. The monochorial twin row has single counts with no denominator.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path each sealed check follows. A printed count and its printed group size give a rate, which is rounded to the printed decimal and compared with the printed percentage. The kernel requires an exact match at the printed precision, so a percentage passes only when the recomputed value rounds to it. A sensitivity analysis was not needed for the sealed rows, because each rate is determined by printed numbers and no alternative denominator is involved.

Several results in the text were recomputed by hand and are not sealed, for the reasons given in the inventory. The live-birth intervals were recomputed with exact binomial (Clopper-Pearson) limits: group A 38.9 to 47.9, group B 37.1 to 48.9 and group C 33.4 to 50.9, all matching the printed intervals at one decimal. No kernel mode tests single-rate exact intervals.

The non-inferiority difference interval printed as -5.7 to 7.3 points was checked against three comparisons. For euploid minus pooled mosaic (groups B and C together, 176 of 413), the difference is 0.77 with a Wald interval of -5.73 to 7.27, which reproduces the printed interval at one decimal. For euploid minus group B alone, the difference is 0.48 with a Wald interval of -6.79 to 7.75, and its upper limit exceeds the 7.5-point margin. For euploid minus group C alone, the difference is 1.40 with a Wald interval of -8.13 to 10.94. The paper does not state which comparison or interval method it used, so the non-inferiority conclusion for group B alone cannot be determined from the text.

The planned sample size is stated as 421 embryos per group, for 90% power with a 7.5-point margin, under the stated rates of 45.0% and 42.5%. The standard two-proportion non-inferiority formula with these inputs and a two-sided 5% level gives 919 per group when the true rates are equal, and 2,067 per group when the true difference is 2.5 points. The formula used is not stated, so 421 could not be reproduced.

## Falsification Checks & Alternative Explanations

Each sealed check was tested for whether the printed percentage could arise from a different denominator. The denominators are printed in the table cells, so no alternative denominator is needed to explain the printed values. The checks did not require a rerun under a benign alternative, because the sealed rows reproduced without discrepancy.

Count reconciliation across rows was examined but not sealed. The positive pregnancy tests total 498 (270 + 155 + 73). Subtracting the 58 biochemical losses (29 + 19 + 10) gives 440, which equals the miscarriage denominators (241 + 136 + 63). Subtracting the 52 miscarriages (29 + 15 + 8) gives 388, which matches the 388 sustained pregnancies in the text. These sums reconcile exactly, but they are count-only sums and the paper does not state that the rows form a partition, so no check is sealed.

The text states that 26 of 388 sustained pregnancies (6.7%) underwent prenatal diagnosis. Recomputed, 26/388 is 6.70%. The text also states that 38 newborns represent 9.8% of all newborns derived from the study. Recomputed, 38/388 is 9.79% and 38/386 is 9.84%, and both round to 9.8%. The newborn denominator is not stated, so this claim is not sealed.

The registry record differs from the paper on two points. The registry defines the primary outcome, sustained implantation, as the presence of a viable pregnancy at 20 weeks by ultrasound. The paper defines the same outcome as the live-birth rate per embryo transferred. The registry lists 783 enrolled participants (actual), while the paper reports 1,190 couples and 1,603 IVF cycles. These are differences in definition and population unit. No kernel check tests them, so they are reported without sealing.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages of the four count rows in Table 1 and the two checks sealed on them. Two checks were sealed, with 12 cells and no discrepancy. Not sealed: the adjusted odds ratios, the gestational age and birth weight rows, the monochorial twin row, the live-birth intervals (recomputed by hand and reproduced), the non-inferiority interval (reproduced only for a comparison the paper does not name), the planned sample size of 421 (not reproduced from the stated inputs), the 26-of-388 and 38-newborn ratios, the count reconciliation, the mosaicism incidence and the aneuploidy distribution percentages (no counts printed), and the registry differences. The supplementary material was not retrieved, so its tables are untested. Figure content was not used as a source. This verdict does not assess the clinical conclusions of the trial, the statistical model, or the laboratory methods.
