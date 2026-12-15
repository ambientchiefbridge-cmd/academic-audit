# Audit Report: Progress in adolescent health and wellbeing: tracking 12 headline indicators for 195 countries and territories, 1990-2016

- Work ID: `psyc-pmc6429986`
- Track: `psych-behavior`
- DOI: `10.1016/s0140-6736(18)32427-9`
- PMCID: `PMC6429986`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target is the global tracking study of 12 headline adolescent health indicators across 195 countries and territories from 1990 to 2016, published in The Lancet (DOI 10.1016/s0140-6736(18)32427-9). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc6429986`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registration applies to this global epidemiological modelling and indicator-compilation study.

The JATS XML contains two tables (Table 1 and Table 2) and four figure entries, plus an acknowledgement that the online version was corrected on March 21, 2019. No figure image or supplementary appendix file was extracted for numeric verification; all checks rely strictly on printed JATS text and tables.

## Audited Claims & Verbatim Quotes

Three quantitative claims in the Results section (`cesec60`) were tested deterministically: the 2010 global secondary-education completion and non-completion partition for adolescents aged 20–24 years, the 2016 global DALYs partition by country group, and the 2016 global DALYs partition by cause category.

For secondary education, the Results read: "Globally in 2010, an estimated 325 million adolescents aged 20-24 years (just over half the total population of 620 million adolescents aged 20-24 years [303 million males and 317 million females]) had completed secondary education, an increase of 136 million since 1990. However, with little change from the estimated 300 million not completing education in 1990, an estimated 295 million (61%) adolescents aged 20-24 years had not completed secondary education in 2010 (159 million in multi-burden countries, 36 million in injury-excess countries, and 100 million in non-communicable disease-predominant countries)."

For 2016 DALYs, the Results read: "Adolescents had a total burden of 253 million DALYs in 2016 ( figure 2 ); 159 million DALYs (63%) were among adolescents in multi-burden countries; 33 million (13%) in injury-excess countries; and 61 million (24%) in non-communicable disease-predominant countries", alongside cause shares of "25% (63 million of 253 million DALYs)" for group 1 conditions, "48 million [19%]" for injuries, and "56% (142 million) of 253 million" for non-communicable diseases.

## Deterministic Forensic Verification

1. `chk-secondary-ed-2010-noncompletion-pct` (contingency). Testing the 2010 partition `[325, 295]` million against the stated denominator `620` million (`303 + 317 = 620`, `325 + 295 = 620`, and `159 + 36 + 100 = 295`), the true non-completion proportion is `295 / 620 = 47.58%` (`48%` at 0 decimals), whereas the paper prints `61%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-dalys-2016-country-groups` (contingency). The 2016 country-group DALY partition `[159, 33, 61]` sums to `253` million and reproduces `63%`, `13%`, and `24%` (`62.8%`, `13.0%`, `24.1%`) at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-dalys-2016-cause-categories` (contingency). The 2016 cause-category DALY partition `[63, 48, 142]` sums to `253` million and reproduces `25%`, `19%`, and `56%` (`24.9%`, `19.0%`, `56.1%`) at 0 decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The secondary-education discrepancy is insensitive to rounding of the printed integer millions. Even under extreme half-unit rounding bounds (`295.5 / 619.5 = 47.70%` and `294.5 / 620.5 = 47.46%`), the 2010 non-completion share cannot exceed `48%`, leaving a `13.4` percentage-point gap from `61%`. By contrast, subtracting the stated 1990-to-2010 increase of `136` million completers from `325` million implies `189` million completers in 1990 alongside `300` million non-completers (`489` million total in 1990), and `300 / 489 = 61.35%` (`61%`). This indicates that the 1990 non-completion percentage (`61%`) was inadvertently carried over onto the 2010 non-completer count (`295 million`) in the Results sentence.

## Falsification Checks & Alternative Explanations

Before confirming the finding, alternative denominator explanations were checked. Because the immediately preceding sentence states that `325 million` out of `620 million` ("just over half", `52.4%`) completed secondary education and Table 2 reports global secondary completion of `53.3%` for females and `52.6%` for males, `295 million` cannot represent `61%` of the 2010 population (`52.4% + 61% = 113.4%`). Nor do the Barro-Lee country-coverage denominators (`143` countries covering `93%` of population) explain `61%`, since the same sentence decomposes `295 million` into `159 + 36 + 100 = 295` across all three country groups. Additional checks on Table 2 DALY rows confirmed that `Group 1 + Injury + NCD = Total DALYs` within `±0.2` across all eight sex-by-group rows.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict is strictly confined to the parenthetical `61%` non-completion percentage attached to `295 million` in 2010 in the Results text. As stated in `what_still_stands`, the headline global and country-group trends, the 2016 DALYs breakdowns, and Table 2 completion rates (`53.3%` female, `52.6%` male) stand intact. Country-level modelled GBD uncertainty intervals and supplementary appendix tables were not re-executed.
