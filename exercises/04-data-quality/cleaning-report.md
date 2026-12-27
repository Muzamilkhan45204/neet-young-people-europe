# Cleaning report — NEET young people in Europe

Exercise 4 · Quality assessment and cleaning of your data.
**My question:** where does Italy stand in Europe for young people aged 15–29 not in
employment, education or training (NEET), how did it change from 2015 to 2025, and
which age group, sex and labour status is most affected?
**My data:** Eurostat dataset `edat_lfse_20` (NEET rates by labour status), downloaded
27 December 2026 with the filters in `download_data.py`: years 2015–2025; ages 15–19,
20–24, 25–29 and 15–29; sex total, males, females; labour status not employed (NEMP),
unemployed (UNE), outside the labour force (INAC); neither formal nor non-formal
education or training; unit percentage. 13,803 values, 18 columns in the clean CSV.

> Prepared with AI help (declared in Appendix A of the project work).
> Verified by Muzamil Khan on 27 December 2026 in Google Sheets with FILTER/COUNTA
> formulas on the clean CSV: 13,803 rows; Italy 2025 (15–29, total, NEET) = 13.3;
> EU 2025 = 11.0.

## 1. Cleaning plan (before changing anything)

**What I looked at.** I inspected the downloaded JSON without changing it, checked the
dimensions and value ranges, and did random checks on 10 entire rows (seed 42). The
structure is right: one row for each combination of country, year, age, sex and labour
status, one column for each variable, plus readable labels and the Eurostat status flag.
The data fit my question: percentages by country and year, with the age, sex and labour
status splits I need. The file also contains non-EU countries and two aggregates
(EU27 and euro area), which I keep in the file and exclude only when charting.

| Problem | Task (checklist item) | Priority |
|---|---|---|
| Data arrives as JSON-stat, not a table: values and flags are in separate dictionaries, so there is no row per observation yet | 1 · Overall structure: convert to a tidy CSV with a repeatable script — one row per country-year-age-sex-labour-status combination, one column per variable | 1 |
| Codes, labels, values and flags must not mix: a flag read as missing data, or a value read as text, would break every chart | 2 · Type and format: keep code and label columns separate, `value` numeric, status flag in its own column | 2 |
| Values are percentages with a decimal point, one decimal place; they are rates, not counts of people | 3 · Measuring conventions: keep the published percentage convention everywhere; never mix with counts | 3 |
| 1,245 combinations of the full grid have no published value, mostly non-EU countries and small subgroups (age 15–19, unemployed); 813 carry a low-reliability flag. An empty status cell is different: it means "no flag" | 4 · NULL values: count the missing combinations, check where they are, fill none of them with estimates | 4 |
| 309 rows carry two flags in one cell (`bu`, `bd`); every other cell holds one value | 5 · Multiple values in the same cell: keep Eurostat's combined flag code and document its meaning instead of splitting rows | 5 |
| Country names could in principle appear in more than one spelling | 6 · Spelling, wording and capitalisation: checked — each geo code has exactly one label and each label one code; nothing to fix | 6 |
| The file mixes EU27 countries, non-EU countries and two aggregates (EU27_2020, EA21); Greece uses code EL | 7 · Disambiguation: define the analysis scope (EU27 + EU aggregate) and filter only in analysis, never delete rows | 7 |
| Possible duplicated combinations after conversion | 8 · Duplicates: check last, remove only true duplicates | Last |

## 2. Cleaning log (one line for each step)

The original file is untouched: `data/raw/edat_lfse_20_2015_2025.json`.
Every step is repeatable from the repository (`download_data.py`).

| Step | What changed | Rows or cells affected | File version |
|---|---|---|---|
| 1 | Downloaded Eurostat JSON with documented filters; saved raw, unchanged | 13,803 values, 4,245 status entries | v1 (raw JSON) |
| 2 | Converted JSON-stat to tidy CSV: one row per combination, codes + labels + value + status flag | 13,803 rows, 18 columns; no values lost | v1 → v2 (clean CSV) |
| 3 | Checked missing combinations against the full grid (15,048): 1,245 have no value; none filled, none estimated | 0 cells changed | v2 (unchanged) |
| 4 | Checked consistency: unemployed + outside labour force = total NEET within 0.1 point (rounding); total between male and female values | 0 cells changed | v2 (unchanged) |
| 5 | Duplicates check on all dimension keys: none found, nothing removed | 0 rows out | v2 (unchanged) |

No irreversible step was needed, so there is one clean version. No missing value was
filled with an estimate; no value was recoded or deleted.

## 3. Before and after

Files in my repository: `data/raw/edat_lfse_20_2015_2025.json` (original);
`data/clean/neet_2015_2025.csv` (clean); `download_data.py` (repeatable conversion);
this report in `exercises/04-data-quality/`.

|  | Before (raw JSON) | After (clean CSV) |
|---|---|---|
| Values / rows | 13,803 values | 13,803 rows |
| Status flags kept | 4,245 entries (813 belong to cells with no value) | 3,432 flagged rows; empty = no flag |
| Duplicated combinations | not applicable | 0 |
| Headline data (EU27 + EU, age 15–29, total) | present | 308/308 cells, 2015–2025 |
| Italy combinations missing | — | 0 |

Before cleaning the data could not be charted or checked row by row; after conversion
every number in my PDF can be traced back to one CSV row and from there to the raw JSON.

## 4. Limits of your data

**Breaks in series.** Italy's headline series has break flags in 2018 and 2021
(72 flagged Italy rows, all `b`). Year-to-year changes across a break must be read with
care; the trend chart notes the breaks instead of hiding them.
**Low reliability.** 1,106 rows carry flag `u` (plus combinations), concentrated in
small subgroups and small countries. My headline Italy and EU values for 2025 are
unflagged; subgroup charts avoid or disclose flagged values.
**Definition differs.** 252 rows carry flag `d`; cross-country comparison is therefore
close but not perfectly identical in method.
**What is missing.** 1,245 combinations have no published value, mostly non-EU
countries (Bosnia and Herzegovina, United Kingdom, Iceland) and small subgroups.
They are not estimated. My EU27 headline analysis is complete (308/308), and Italy
has no missing combination at all.
**Percentages, not people.** The NEET rate is a share of the age group, not a count.
A falling rate does not by itself say how many young people are affected.
**Rounding.** Values are published with one decimal; components can sum to 0.1 point
more or less than the total (Italy 2025: 4.7 + 8.7 = 13.4 vs published 13.3).
**Scope.** The file covers 2015–2025 and ages 15–29 only; it says nothing about
reasons (care, health, discouragement), which would need another source.
