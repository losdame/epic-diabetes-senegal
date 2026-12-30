# Data

Every input used by `run_all.py` is in this folder; nothing is downloaded at run time.
Each source keeps its own terms of use: cite it as indicated below when reusing a file.

## Files

| File | Content | Source | Used for |
|---|---|---|---|
| `raw/panel_GBD2023_Senegal_2010_2023.csv` | 336 cells (2010–2023 × 12 age classes × 2 sexes): population, GBD diabetes deaths, YLL, YLD, prevalence (with 95% bounds), original participation rate (kept as `ell_panel_v24`, legacy check only), original schooling (kept as `ys_panel_v24`), observed GDP and capital | GBD 2023 (IHME); UN World Population Prospects 2024 (file POP/02-1, estimates 1950–2023; population matches WPP to 0.0001%); PWT 11.0 | epidemiology, population |
| `raw/ilostat_lfpr_senegal.csv` | labour force participation rate by sex and age (%), Senegal, all surveys available in ILOSTAT (1988–2024) | ILOSTAT, ilostat.ilo.org (micro-data processing) | participation `ell` (see below) |
| `raw/GBD2023_diabetes_Senegal_raw.csv` | GBD 2023 export, diabetes mellitus, Senegal, by age and sex | GBD Results Tool, IHME | source of the panel's GBD values |
| `raw/PWT110_Senegal_extract.csv` | real GDP (`rgdpna`), capital stock (`rnna`), population, `xr`, `pl_gdpo` | Penn World Table 11.0 (Feenstra, Inklaar & Timmer) | output, capital, PPP conversion |
| `raw/barro_lee_senegal_1950_2010.csv` | mean years of schooling by sex and five-year age class, 1950–2010, with population weights | Barro & Lee (2013) | schooling (see below) |
| `external/health_expenditure_pct_gdp.csv` | current health expenditure, % of GDP (`SH.XPD.CHEX.GD.ZS`) | World Bank WDI / WHO GHED | treatment cost |
| `external/gross_savings_pct_gdp.csv` | gross savings, % of GDP (`NY.GNS.ICTR.ZS`) | World Bank WDI | invested share χ |
| `external/idf_reference_values.csv` | IDF Diabetes Atlas values for Senegal (cases 2011 and 2024, undiagnosed share, expenditure 2024) | IDF Diabetes Atlas, 11th ed. (2025) | consistency checks, sensitivity |
| `external/idf_cost_per_case_ppp2021.csv` | IDF per-person expenditure in 2021 PPP dollars (author series) | IDF Diabetes Atlas, author conversion | sensitivity analyses only |
| `derived/ehcvm_validation.csv` | implied cost ratio from the EHCVM 2021/22 (Table A1), stored copy | computed by `src/epic/ehcvm.py` | used when the micro-data are absent |
| `ehcvm/` | empty: place the EHCVM 2021/22 CSV files here (see `ehcvm/README.md`) | ANSD (not redistributed) | Table A1 |

**World Bank series:** the two files in `external/` (current health expenditure, SH.XPD.CHEX.GD.ZS; gross savings,
NY.GNS.ICTR.ZS) come from a World Bank DataBank extract of the World Development Indicators (last updated 16 December 2026,
downloaded 30 December 2026). The original extract is archived in `raw/wdi_extract_2026-12-30/`. They replace an earlier
transcription from a mirror site, whose gross savings series was higher by 0.8 to 6 points from 2014 onwards.

## Schooling (mean years of schooling, `ys`)

Built at run time by `src/epic/schooling.py` from `raw/barro_lee_senegal_1950_2010.csv`:

1. 2010: Barro–Lee values; the 65+ class is the population-weighted mean of the 65–69, 70–74 and 75+ classes.
2. 2015, 2020, 2025: cohort progression — each five-year class takes the value of the next-younger class five years
   earlier; 15–19 keeps its 2010 value; 65+ combines the 60–64 and 65+ classes of the previous period with
   population weights.
3. Linear interpolation between these years; 10–14 is set to 5 years.

The panel's original column (`ys_panel_v24`) is kept for transparency and is not used by the model.

## Participation (`ell`)

Built by `src/epic/participation.py` from `raw/ilostat_lfpr_senegal.csv`.

* **Central series:** National Employment Surveys (ENES; ILOSTAT source "LFS - National Employment Survey") for 2015,
  2016, 2017, 2019, 2022 and 2023, by sex and five-year age class. ILOSTAT's classes (15–19 … 60–64, 65+) are those
  of the model. Rates are interpolated linearly between survey years and held at their 2015 level for 2010–2014.
  The 10–14 class is set to zero.
* **Sensitivity (reported in the package only, not in the manuscript):** the same series adding the 2011 Survey to Monitor Poverty (ESPS), which ILOSTAT flags as
  a break in series; 2010 is held at its 2011 level (`outputs/results/participation_esps.csv`).
* The panel's original column is kept as `ell_panel_v24` and used only to reproduce the working paper v2.4.
