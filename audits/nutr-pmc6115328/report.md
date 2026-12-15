# Audit Report: Vulnerability to snakebite envenoming: a global mapping of hotspots

- Work ID: `nutr-pmc6115328`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31224-8`
- PMCID: `PMC6115328`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a global geospatial and health-system vulnerability analysis of snakebite envenoming published in The Lancet (DOI `10.1016/s0140-6736(18)31224-8`, PMCID `PMC6115328`). Because this is an ecological and geospatial modeling study rather than a clinical trial, no trial registry record applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc6115328`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The JATS XML contains one table (`tbl1`, Vulnerable population count per HAQ Index decile) and five figures. All audited values come from the printed XML text and Table 1; no figure image, external GitHub repository code, or appendix PDF was executed.

## Audited Claims & Verbatim Quotes

Four structural counts and percentages were anchored with exact verbatim locators in `proof.json`:

1. Antivenom coverage partition (`cesec20`): WHO's antivenoms database documents antivenom for `159` of `278` mapped snake species (`159 + 119 = 278`).
2. Species lacking specific therapy (`cesec100`): `119 (43%)` of `278` mapped species have no specific therapy, comprising `24 (20%)` category one and `95 (80%)` category two species.
3. Table 1 (`tbl1`) HAQ Index Decile 8 total: `12 110 536` vulnerable people across six countries (`Brunei`, `China`, `Oman`, `Russia`, `Saudi Arabia`, `Ukraine`).
4. Table 1 (`tbl1`) HAQ Index Decile 9 total: `65 022` vulnerable people across four countries (`China`, `Greece`, `Japan`, `USA`).

## Deterministic Forensic Verification

Four deterministic checks were executed using `supplement_conservation` (`denominator_conservation`) and `contingency`:

1. `chk-species-antivenom-partition` (`supplement_conservation`): `159` species with WHO-listed antivenom plus `119` species with no specific therapy sum to `278` mapped snake species. Verdict: `REPRODUCED_CLEAN`.
2. `chk-no-therapy-categories` (`contingency`): Category one (`24`) and category two (`95`) species sum to `119`, and `24/119 = 20.17%` (`20%`) and `95/119 = 79.83%` (`80%`) match at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-decile8-sum` (`supplement_conservation`): `9630 + 8 414 197 + 84 388 + 1 205 085 + 2 392 280 + 4956 = 12 110 536`, matching the Decile 8 total exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-decile9-sum` (`supplement_conservation`): `14 142 + 7327 + 38 825 + 4728 = 65 022`, matching the Decile 9 total exactly. Verdict: `REPRODUCED_CLEAN`.

In addition, an automated sum check across all ten columns of Table 1 (`Decile 1` through `Decile 10`) confirmed zero arithmetic discrepancies between the country rows and the printed `Total` row (`46 793 442`, `15 673 554`, `30 195 273`, `10 664 383`, `13 672 804`, `22 046 628`, `14 880 752`, `12 110 536`, `65 022`, and `6288`, summing globally to `166 108 682`). Summing Deciles 1–3 (`46 793 442 + 15 673 554 + 30 195 273`) equals `92 662 269`, reproducing the `92·66 million` vulnerable population headline reported in the Abstract and Results.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All deterministic table additions and species-count partitions are exact integer identities. Note that in the JATS XML source of Table 1, two country cells contain irregular internal spacing (`Niger` printed as `15 45 113` for `1,545,113` and `Venezuela` printed as `3 3465 88` for `3,346,588`); stripping spaces yields the exact integer values that reproduce the printed Decile 1 (`46 793 442`) and Decile 6 (`22 046 628`) totals.

## Falsification Checks & Alternative Explanations

Inspection of the Abstract alongside Methods and Results revealed a semantic complement inversion in the Abstract's `Findings` section. The Abstract states: `"Antivenoms were available for 119 (43%) of 278 snake species evaluated by WHO"`. By contrast, Methods states `"any form of antivenom (either monospecific or polyvalent) exists for 159 species"` (`57.2%`), and Results states `"we identified 119 (43%) of the 278 mapped species with no specific therapy"` (`24` category one plus `95` category two). Thus `119 (43%)` is the count of species lacking specific antivenom therapy, not the count for which antivenoms were available. Because existing deterministic kernel checks evaluate arithmetic conservation and counts rather than semantic prose polarity, the four kernel checks return `REPRODUCED_CLEAN` while this Abstract complement inversion is documented explicitly here and in `plain_summary`.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers Table 1's decile column additions and the species-count arithmetic in Methods and Results. It does not execute the linked external analysis code repository or validate the 5 × 5 km raster models, Healthcare Access and Quality Index overlays, or supplementary appendix tables.
