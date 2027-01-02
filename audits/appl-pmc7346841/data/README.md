# Inputs for the US calculations

The sandbox reads three files in this directory. The filenames for the two author CSVs are shorter than the originals. File contents are unchanged. Sizes, source URLs and SHA-256 values are in [source_snapshot.json](../source_snapshot.json). Each check lists the same three hashes. The script also verifies them before parsing the inputs.

## Occupational Employment Statistics

- [May 2018 national estimates, US Bureau of Labor Statistics](https://www.bls.gov/oes/2018/May/oes_nat.htm)
- [Original national release](https://www.bls.gov/oes/special-requests/oesm18nat.zip)
- [Archive used for the workbook](https://reproducibility.worldbank.org/catalog/146/download/397), entry `RR_LAC_2024_144/Reproducibility package/Data/bls/national_M2018_dl.xlsx`. The archive contains an unchanged copy of the workbook used here. The direct BLS archive was inaccessible during collection. The workbook was also compared with the public BLS table for the overlapping rows and fields.
- [Archive notice](LICENSE-WB-archive.txt) from `RR_LAC_2024_144/LICENSE.txt`, with line endings standardized.

Use worksheet `national_dl`. Columns A through D give the occupation code, title, level and employment. Columns F and G hold the mean hourly and annual rates. The employment totals use detailed rows. Broad rows provide the second set of weights for Table 1. A code can appear at both levels. An asterisk in column F is a missing hourly value. The annual column enters sensitivity checks only.

## Occupational feasibility scores

Jonathan I. Dingel and Brent Neiman released the classification and their manual scores in [their replication repository](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/README.md). The June 20, 2020 revision is `122ee54754712fbec2ae5f165710d3e7b143c58e`.

- [blscodes.csv](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/onet_to_BLS_crosswalk/output/onet_teleworkable_blscodes.csv) supplies the authors' O*NET-based scores matched to BLS occupation codes.
- [manual.csv](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/occ_manual_scores/input/Teleworkable_BNJDopinion.csv) supplies the independent manual column. Use a CSV reader that skips the space before the opening quote in the title for 53-1040.
- The [repository license](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/LICENSE) is preserved in [LICENSE-Dingel-Neiman.txt](LICENSE-Dingel-Neiman.txt). The source notices apply to their respective materials.

## Offline use

From the audit directory run `python -I -B repro.py`. The script reads only these local data files. The two national results are percentages. The 44 Table 1 entries are fractions. The additional output sections list the 59 affected codes and provide sensitivity calculations. Those sections do not supply published targets.
