# Audit Report: Ovarian cancer population screening and mortality after long-term follow-up in the UK Collaborative Trial of Ovarian Cancer Screening (UKCTOCS): a randomised controlled trial

- Work ID: `clin-pmc8192829`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00731-5`
- PMCID: `PMC8192829`
- Journal: The Lancet (2021)

## Target Work & Canonical Source Anchors

The target is the 2021 long-term follow-up report of the UK Collaborative Trial of Ovarian Cancer Screening (UKCTOCS) published in The Lancet (DOI 10.1016/s0140-6736(21)00731-5, PMCID PMC8192829). The canonical anchors are the full JATS XML (`pmc_pmc8192829`) and the ClinicalTrials.gov record NCT00058032 (`ctgov_nct00058032`), both verified by SHA-256 against live public endpoints in `source_snapshot.json`.

All values described as printed come directly from Tables 1 to 3 and the Results text. Between April 17, 2001, and Sept 29, 2005, 202 638 women were randomly allocated in a 1:1:2 ratio to annual multimodal screening (MMS), annual transvaginal ultrasound screening (USS), or no screening, and 202 562 women were eligible for analysis (50 625 MMS, 50 623 USS, and 101 314 no screening). By June 30, 2020, 2055 women were diagnosed with ovarian or tubal cancer and 1206 women died of the disease.

## Audited Claims & Verbatim Quotes

Four sets of claims were verified: (1) Table 2 stage-stratified deaths and case fatality rates under Ovarian and tubal cancers (WHO 2014 classification); (2) Table 2 stage-stratified incident cases; (3) Table 3 secondary Cox hazard ratio for MMS over 2001-20; and (4) ClinicalTrials.gov NCT00058032 endpoint and enrollment alignment.

In Table 2 (`tbl2`), the Ovarian and tubal cancers Deaths rows print stage counts across I, II, III, IV, and Unable to stage followed by a Total column: for No screening, `20 (9·4%)`, `24 (32·9%)`, `391 (76·7%)`, `174 (83·7%)`, `10 (76·9%)`, and Total `609 (59·9%)`; for MMS, `23 (14·8%)`, `16 (38·1%)`, `190 (78·5%)`, `62 (79·5%)`, `4 (80·0%)`, and Total `291 (55·7%)`; for USS, `8 (6·6%)`, `6 (16·7%)`, `188 (74·3%)`, `88 (83·8%)`, `2 (100·0%)`, and Total `290 (56·1%)`. In Table 3 (`tbl3`), the secondary Cox analysis (2001-20) for MMS prints `0·96 (0·83 to 1·10; 0·068)` with `p=0·52`.

## Deterministic Forensic Verification

1. `chk-t2-ovarian-tubal-deaths` (`contingency`). Summing all five stage columns yields 619 deaths for No screening (`20+24+391+174+10`), 295 deaths for MMS (`23+16+190+62+4`), and 292 deaths for USS (`8+6+188+88+2`), for a grand total of 1206 deaths. Every printed Total cell disagrees with its row sum (`609` vs `619`, `291` vs `295`, `290` vs `292`), triggering `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t2-ovarian-tubal-cases` (`contingency`). The three Cases rows in Table 2 sum exactly to their printed Totals (`1016`, `522`, and `517`), and all checked stage percentages reproduce to 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-hr-secondary-2001-20` (`table_ratio_and_subgroup`). The geometric midpoint of the MMS Cox 95% CI bounds (0.83 and 1.10) is 0.956, matching the printed HR of 0.96 within rounding, and the CI includes 1.0 consistent with p=0.52. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct00058032` (`registry_diff`). The NCT00058032 primary outcome matches the WHO 2014 ovarian and tubal cancer death endpoint (token overlap 0.36), and analyzed sample size (202 562) is 99.96% of registered enrollment (202 638). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism behind the Table 2 discrepancy is exact and uniform across all three arms. Summing only stages I through IV gives `20+24+391+174 = 609` (No screening), `23+16+190+62 = 291` (MMS), and `8+6+188+88 = 290` (USS). Those partial sums match the printed Total death counts verbatim, whereas the `Unable to stage` deaths (`10`, `4`, and `2`, totaling 16) were omitted from the Total column. Simultaneously, the printed Total case fatality percentages (`609/1016 = 59.9%`, `291/522 = 55.7%`, and `290/517 = 56.1%`) used the all-stage case counts (`1016`, `522`, `517`) as denominators. Including the `Unable to stage` deaths raises the true row totals to 619 (60.9%), 295 (56.5%), and 292 (56.5%), and brings their grand total (`619+295+292 = 1206`) into exact agreement with the 1206 deaths stated in the Findings and Results text.

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes to test whether the Total column intentionally excluded unstaged cases. No footnote excludes `Unable to stage` from Total deaths. On the contrary, the `Cases` rows immediately above in Table 2 include `Unable to stage` in their totals (`1016`, `522`, `517`), and the `Invasive epithelial ovarian and tubal cancers` `Deaths` rows immediately below in Table 2 also include `Unable to stage` in their totals (`18+24+391+174+10 = 617`, `22+16+190+62+4 = 294`, `7+6+186+87+2 = 288`). Registration timing was also checked: although NCT00058032 was first submitted in 2003, the paper discloses prospective registration in ISRCTN22488978 (registered April 6, 2000, prior to April 17, 2001 recruitment start).

## Limitations & Scope of Verdict

This audit verified Table 2 counts and case fatality percentages, Table 3 secondary hazard ratios, and ClinicalTrials.gov alignment. Uncounted minor prose-to-table differences were also observed in the Results: the text states `1805 (87·8%) of 2055 women (452 [0·9%] in the MMS group; 445 [0·9%] in the USS group; 905 [0·9%] in the no screening group)` had invasive epithelial ovarian or tubal cancers, where `452+445+905 = 1802` (Table 2 lists 906 for no screening, summing to 1803); the Results text states `619 (0·6%)` invasive epithelial deaths in no screening while Table 3 prints `617`; and Table 3 lists `50 622` women in USS versus `50 623` in Table 1. As stated in `what_still_stands`, the primary versatile test and secondary Cox mortality conclusions remain unaffected because Table 3 uses the complete death counts.
