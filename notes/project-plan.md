# Data Visualization project — NEET topic (chosen 27 Dec 2026)

Course: 2627-1-FDS02Q001-FDS02Q00102 · Exam session 22 Jan 2027
Individual project. Draft PDF first (feedback within 7 days), final by exam session.
Register in Segreterie Online by 19 Jan 2027. Nothing submitted yet.

## Working title
Italy is catching up, but older young people are left behind:
young people not in work or study in Europe, 2015–2025

## Research questions
- Q1: Where does Italy stand in Europe in 2025 for young people aged 15–29
  neither in employment nor in education or training (NEET)?
- Q2: How did Italy change from 2015 to 2025 compared with the EU?
- Q3: Which age group and sex is most affected in Italy?
- Q4: Are Italian NEETs mostly unemployed, or outside the labour force?

## Data (downloaded and checked 27 Dec 2026)
- Eurostat edat_lfse_20, NEET rates (%), updated 10 Dec 2026.
- Filter: 2015–2025, ages 15–29 / 15–19 / 20–24 / 25–29, sex T/M/F,
  wstatus NEMP (all NEET) / UNE (unemployed) / INAC (outside labour force).
- Raw JSON: data/raw/edat_lfse_20_2015_2025.json
- Clean CSV: data/clean/neet_2015_2025.csv (13,803 rows)
- Script: download_data.py
- All 27 EU countries present for 2025. Flags exist (b=break in series,
  u=low reliability, d=definition differs) — document in Exercise 4.

## First findings (verify again before writing PDF)
- 2025: EU 11.0%, Italy 13.3% (4th highest after Romania 19.2%,
  Bulgaria 13.8%, Greece 13.6%; lowest Netherlands 5.3%, Sweden 5.9%).
- Italy 25.7% (2015) → 13.3% (2025); EU 15.2% → 11.0%.
  Italy COVID bump 2020 (23.5%), sharp fall after 2021.
- Italy age 2025: 15–19 = 4.5%, 20–24 = 15.2%, 25–29 = 20.0%
  (EU 25–29 = 14.8%). Story: problem grows with age in Italy.
- Italy sex 2025: women 14.9%, men 11.8% (EU women 12.1%, men 10.0%).
- Italy split 2025: unemployed 4.7 points + outside labour force 8.7 points
  ≈ 13.3% total (rounding). Most are not actively unemployed.

## Charts plan (at least 2 tools)
1. Ranking bars 2025, Italy highlighted, EU line — Python/matplotlib.
2. Trend lines 2015–2025 Italy vs EU — Datawrapper or Flourish.
3. Age groups Italy vs EU grouped bars — Python.
4. Sex gap + unemployed/inactive split — second tool.
Optional map of Europe if time.

## Uniqueness angle
NEET is a Eurostat-suggested area, so another student may use the same dataset.
Template rule: same data is allowed only with different analysis.
Our angle is specific: Italy catching up + 25–29 age group + women +
inactive vs unemployed split. Keep that focus in title, questions and charts.

## Still needed
- GitHub repository (public link in PDF), exercises 1, 4, 7, 11 evidence.
- Campus email access for draft feedback (consultant holds login).
- Licence check for Eurostat data + own CC licence choice.
- AI usage appendix. Never submit without showing Muzamil first.
