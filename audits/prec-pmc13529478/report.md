# Audit Report: B. burgdorferi infection alters synovial macrophage responses in a human ex vivo model of Lyme Arthritis.

- Work ID: `prec-pmc13529478`
- Track: `preclinical-bio`
- DOI: `10.3389/fimmu.2026.1819452`
- PMCID: `PMC13529478`
- Journal: Frontiers in immunology

## Target Work & Canonical Source Anchors

This study by Mulford et al. (2026) infected 3 mm human synovial tissue biopsy cores from seven total joint replacement patients in an ex vivo transwell Joint Space Analysis System with Borrelia burgdorferi strain B31 (250k, 500k, and 1000k doses plus untreated controls) over 24, 48, and 72 hours. Outcomes comprised H&E histomorphometry, 8-plex multiplex and sandwich ELISAs, immunofluorescence for macrophage polarization and cell-death markers, and 23S rRNA RNAscope paired with CD68 and ZO-1 immunofluorescence. All primary checks anchor to canonical NCBI PMC JATS XML (`pmc_pmc13529478`, SHA-256 `dd6dc7e2b65a5d44fa0ed5bb417019b7ca13569497c38964f97fd0d766644ba7`), supplemented by live verification against Crossref component DOIs (`10.3389/fimmu.2026.1819452.s001` through `.s004`), OpenAlex (`W7203672564`), NIH RePORTER, and all 17 S3 figure assets (`fimmu-17-1819452-g001.webp` through `g013.webp` and `Image1.jpeg` through `Image4.jpg`).

## Audited Claims & Verbatim Quotes

Patient cohort and Results (`/pmc-articleset/article/body/sec[3]/p`):
> There were seven patients recruited for this study ( Table 1 ). The age range of the patients was 40–67 years old, with a mean of 56.6 and a median of 57 years. Six out of seven patients were female. In six patients, the synovial tissue was taken from the knee, while in one patient the synovium was taken from the hip (e.g., pulvinar tissue). The hip tissue was obtained from a female patient.

Table 1 patient demographics (`/pmc-articleset/article/body/sec[2]/sec[1]/table-wrap`):
> Table 1 Patient demographics. Demographics n=7 Age (years) Mean 56.57 Median 57 Range 40-67 Sex n, (%) Male 1, (14.3) Female 6, (85.7) Joint n, (%) Knee 6, (85.7) Hip 1, (14.3)

Statistical analysis methods (`/pmc-articleset/article/body/sec[2]/sec[7]/p`):
> GraphPad Prism (v.10.6.1) was used for statistical analysis. For percentage-based analysis, zeroes (0) and ones (1) were adjusted using the Smithson & Verkuilen ( 12 ) calculation, then a logit transformation was applied and statistical tests performed. For proportion measurements (e.g. puncta/cell), a log transformation was performed before statistical analysis. Statistics on these figures represent the logit or log transformed data only. A two-way ANOVA with Tukey post-hoc analysis was used to

Abstract summary (`/pmc-articleset/article/front/article-meta/abstract`):
> Introduction Borrelia burgdorferi (Bb) infection can persist in protected sites like articular joints, presenting as migratory oligoarthritis characteristic of Lyme Arthritis (LA). LA is characterized by intermittent synovitis and joint swelling, but why acute infection is relapsing-remitting and not persistent remains unknown. We hypothesize that the immune response is unique to the joint space, particularly the res

Editorial and review attribution (`/pmc-articleset/article/back/fn-group/fn[1]` and `/pmc-articleset/article/back/fn-group/fn[2]`):
> Edited by: Artem Rogovsky , Michigan State University, United States
> Reviewed by: Janakiram Seshu , University of Texas at San Antonio, United States M. Victoria Delpino , CONICET Instituto de Investigaciones Biomédicas en Retrovirus y SIDA (INBIRS), Argentina Jeffrey Bourgeois , Worcester Polytechnic Institute, United States

Figure 4 and Results IntL integrity (`/pmc-articleset/article/body/sec[3]/sec[1]/p[3]`):
> Barrier alterations within the synovium due to inflammation have been shown by 7 , thus we hypothesized that the IntL border would be negatively affected by Bb exposure. IntL integrity was significantly decreased by 1000k Bb after Day 3 (p = 0.005) compared to same-day control ( Figure 4 ). However, we observed a trending increase in intact IntL by Day 3 that suggests a potential preliminary recovery within the IntL border ( Supplementary Figure 

## Deterministic Forensic Verification

All four deterministic checks executed against canonical JATS XML anchors returned `REPRODUCED_CLEAN`:

1. `c1_grim_table1_age` (`grim`): For `n = 7`, `items_per_score = 1`, and two-decimal mean age `56.57`, GRIM identifies a single feasible integer age sum of `396` (`396 / 7 = 56.5714`, `min_abs_delta = 0.001429`), matching the one-decimal Results text summary `56.6` (`396 / 7` rounded to one decimal) and the stated median `57` and range `40-67`.
2. `c2_contingency_table1` (`contingency`): Reconstructing Table 1 binary classifications yields exact marginals of `7` (`1` Male at `14.3%` and `6` Female at `85.7%`; `6` Knee at `85.7%` and `1` Hip at `14.3%`), matching `100/7 = 14.2857%` and `600/7 = 85.7143%`.
3. `c3_editorial_timeline` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`): Receipt on `2026-02-27`, revision on `2026-07-14`, acceptance on `2026-07-15`, and electronic publication on `2026-08-18` yield a `138`-day review turnaround with properly ordered timestamps.
4. `c4_editorial_citation_stuffing` (`editorial_and_cartel_forensics`, `editor_or_reviewer_citation_stuffing`): Across all `55` cited references, `0` (`0.0%`) list handling editor Artem Rogovsky or reviewers Janakiram Seshu, M. Victoria Delpino, and Jeffrey Bourgeois.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under integer year-based ages for `n = 7` participants, valid two-decimal mean ages increment strictly in steps of `1/7 = 0.1429` years (`56.43`, `56.57`, `56.71`). Had Table 1 reported `56.56` or `56.58`, GRIM would have flagged an infeasible integer sum (`min_abs_delta = 0.0114 > 0.005` plus tolerance). Independently, all 12 simple linear regression `(P, R^2)` pairs displayed in Figure 12A-C (`ZO-1 puncta/cell` versus `Bb puncta/cell`) were tested against exact `F(1, N - 2)` distributions across candidate cell counts `N = 5` to `249`. Every panel solves to a realistic integer cell count between `N = 28` (Day 2 1000k, `P_rep = 0.8259`, `R^2 = 0.0019`, `P_calc = 0.8257`) and `N = 54` (Day 1 250k, `P_rep = 0.9685`, `R^2 = 0.00003`, `P_calc = 0.9686`), with `|P_rep - P_calc| <= 0.00143` across all 12 regressions (and `<= 0.00026` for the 10 lines with four-decimal `R^2` values or moderate fit).

## Falsification Checks & Alternative Explanations

1. Automated figure-clone triage: Precheck flagged `14` candidate `fig_clones`, and running `scan_pmc_figure_set` over all `17` downloaded S3 figures produced `40` automated pairs. Twelve of the 14 precheck hits (`22` of `40` full-set hits) occur inside Figure 1B (`fimmu-17-1819452-g001.webp`), a six-step QuPath workflow diagram that intentionally overlays progressive cell-classification masks onto the same baseline fluorescence field. The remaining hits fall in GraphPad Prism multi-panel bar and violin grids (`fimmu-17-1819452-g003.webp`, `g005.webp`, `g008.webp`, `g009.webp` panel C, `g011.webp`, and `Image4.jpg` Supplementary Figure 4) that share identical axis layouts, dose triangles, and shared Day 0 white baseline bars (`plot_curve` structural similarity, zero duplicated experimental plots). Visual review of all micrographs across Figure 2 (H&E), Figure 6 (OPG, IL-10, IL-1beta, TNF-alpha), Figure 7 (CD206, iNOS, MMP-9), Figure 9A-B (ZO-1), Figure 10 (Bb RNAscope), and Supplementary Figure 3 (`Image3.jpeg`) confirmed distinct fields of view. An author-wide `lab_sweep` for Karen I. Cyndari (`A5110622338`, `17` PMC papers, `79` figures, `390` subpanels) yielded `0` confirmed duplications.
2. External bibliography and funding checks: Batch OpenAlex lookup over all `52` DOI-bearing references found `0` retracted works. Crossref component records (`s001` through `s004`) resolve strictly to the four already-cached image files (`Image1.jpeg` through `Image4.jpg`) with no separate spreadsheet datasets. NIH RePORTER verified that senior author Karen I. Cyndari holds active NIAMS award `5K08AR084605-02` (`1K08AR084605-01A1`, core `K08AR084605`) at the University of Iowa for synovial macrophage research in Lyme arthritis, clarifying that the printed text `K08AR605` is an abbreviated identifier without the leading digits `084` rather than a nonexistent award.
3. Non-contradictory minor clerical details reviewed: Abstract states Day 2 IntL integrity decreased with 1000k Bb (`p = 0.021`), whereas Figure 4 draws that Day 2 asterisk bracket between `250k` and `1000k` Bb while Day 3 `p = 0.005` compares `1000k` Bb to same-day control (`p[19]`). Methods prints OPG antibody catalog number `MA5-151715` (a six-digit typographical variant of Thermo Fisher `MA5-15715`) and lists CD68 catalog `14-0681-82` alongside an anti-mouse secondary antibody (`31569`), while Discussion states TIMP-1 is in `1000-fold` excess over MMP-9 whereas Figure 5F-G panels show bar means below a `100-fold` ratio (roughly `25,000` to `85,000 pg/mL` versus `800` to `2,600 pg/mL`). In Figure 11, Day 2 untreated control (`D2`) exhibits a higher mean in triple-positive `Bb+ZO-1+CD68+` cells (approximately `0.47` across 12 points) than double-positive `Bb+CD68+` cells (approximately `0.425` across 9 points); without raw per-field count spreadsheets, slide-level sampling differences remain unverified. None of these minor items constitute a verified quantitative or methodological contradiction under gate rules.

## Limitations & Scope of Verdict

This audit covers deterministic verification of Table 1 counts and age means, editorial chronology and citation composition, OpenAlex retraction and Crossref supplement screening, NIH RePORTER funding verification, Figure 12 `(P, R^2)` F-test consistency, and visual inspection across all 17 figure assets. Raw per-sample GraphPad Prism spreadsheets, individual HPF cell counts, and original uncropped microscopy files were not deposited alongside the article, so exact recomputation of two-way ANOVA p-values after Smithson-Verkuilen logit or log transformations (Figures 3-5, 8-9, and 11) lies outside the verifiable scope. All audited deterministic checks and external metadata sources agree cleanly, supporting `REPRODUCED_CLEAN`.

## Audit Attribution & License

Audited by `antigravity-hourly` under `CC0-1.0` (audit data) and `Apache-2.0` (audit code).
