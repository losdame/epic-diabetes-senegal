# Changes relative to working paper v2.4

| Item | v2.4 | This version | Reason |
|---|---|---|---|
| Treatment cost | IDF cost per case × GBD prevalence (15+) | Top-down: health expenditure × (R−1)π/(1+(R−1)π), R = 2 | v2.4 mixed the IDF cost (defined per IDF case) with GBD case counts; costs reached 19% of health expenditure |
| χ | 0.10 (own assumption) | annual gross savings rate (World Bank), as in Chen et al. (2026) | reference convention; 0.10 kept as sensitivity (savings rate used by Mané et al. 2019) |
| Mincer η1 | 0.090 in the data, 0.091 in the text | 0.091 everywhere (h recomputed in code) | consistency with Chen et al. (2023) |
| Monetary unit | "constant 2021 US$" | constant 2021 international (PPP) $ | PWT rgdpna/rnna are PPP series; FCFA conversion unchanged |
| Monte Carlo | Table 4 mixed a 6-factor run (central row) and a 5-factor run (low/high) | single 4-factor design, seeded: α, δ, p, R (savings-rate scale factor removed: no empirical basis for its range) | consistency |
| Discount rate | sampled in MC and Sobol | fixed at 2%, 0% and 3% reported separately | normative choice, not uncertainty |
| Sobol | unseeded | seeded (SALib, seed 20260924) | reproducibility |
| Cost by scenario | same cost in all GBD scenarios | recomputed with each scenario's prevalence | consistency |
| Schooling 2011–2023 | values pasted from a worksheet (`FINAL`), method not documented; break in 2015 | rebuilt from Barro–Lee 2010 by cohort progression + linear interpolation (`src/epic/schooling.py`) | reproducibility; removes the 2014–2015 break |
| Pipeline | several scripts and notebooks | one entry point `run_all.py` + regression tests | reproducibility |

The original v2.4 central result (517.275) is reproduced exactly by `tests/test_model.py::test_legacy_working_paper_v24`.

## EHCVM consistency check (December 2026)

- New module `src/epic/ehcvm.py`: implied cost ratio R = 1.99 (95% CI 1.59-2.57) from out-of-pocket
  spending in the EHCVM 2021/22, cluster bootstrap (2,000 replications, seed 20261218). Reported in the
  text as a consistency check of R = 2; it does not enter the model or the sensitivity analysis.
- Survey-based values of chi were tried and then dropped: the share of households citing savings as a
  coping strategy does not measure the share of avoided spending that would be invested.
- Central specification and all other results unchanged at that stage (485.568).


## Schooling series rebuilt (December 2026)

- The panel column `ys` (kept as `ys_panel_v24`) came from a worksheet whose construction after 2010 could not be
  reproduced. `src/epic/schooling.py` now rebuilds mean years of schooling from the Barro–Lee 2010 values
  (`data/raw/barro_lee_senegal_1950_2010.csv`) by cohort progression (2015, 2020, 2025) and linear interpolation.
- Central burden: 485.568 → 483.242 million 2021 PPP dollars (−0.48%); channel shares 28.1 / 45.8 / 26.1%.
  All results, tables, figures and manuscript numbers were regenerated.
- The legacy check (517.275) is unaffected: it uses the panel's original human-capital column.


## Participation series rebuilt from ILOSTAT (ENES)

The panel's participation rates for women were close to those for men (e.g. 0.94 vs 0.93 at ages 35–39 in 2010),
about 23 points above ILOSTAT for women aged 15+ in 2023; men matched ILOSTAT only in 2022–2023. Participation is now
built from ILOSTAT's National Employment Surveys (2015–2023) for both sexes (`src/epic/participation.py`).

| | Central burden (M$ PPP 2021) | Mortality / Morbidity / Treatment (%) |
|---|---|---|
| Schooling rebuilt, panel participation | 483.242 | 28.1 / 45.8 / 26.1 |
| Schooling rebuilt, ENES participation (central) | 507.545 | see outputs |
| Sensitivity: ENES + ESPS 2011 | 506.652 | 29.5 / 45.6 / 24.9 |

The legacy check (517.275) still uses the panel's original participation and schooling.


## Sensitivity to the disability–participation link (December 2026)

A multiplier on the YLD/YLL ratio of equation (5) tests how far the morbidity channel depends on the assumed
conversion of disability into lower participation. The central specification and all earlier results are unchanged
(multiplier 1 reproduces them exactly; regression test `test_morbidity_link_sensitivity`).

| YLD/YLL multiplier | Burden (M$ PPP 2021) | Mortality / Morbidity / Treatment (%) |
|---|---|---|
| 0.5 | 391.689 | 38.3 / 29.5 / 32.2 |
| 1 (central) | 507.545 | 29.6 / 45.6 / 24.8 |
| 1.5 | 623.478 | 24.1 / 55.7 / 20.2 |

The participation cap (0.95) never binds. Morbidity and mortality contributions are equal at a multiplier of
about 0.648 (computed in `morbidity_link`, not cited in the manuscript).


## Official World Bank series (30 December 2026)

The two World Bank series were first transcribed from a site mirroring World Bank data. They are now taken from a
World Bank DataBank extract of the WDI (last updated 16 December 2026; archived in `data/raw/wdi_extract_2026-12-30/`).
Health expenditure (SH.XPD.CHEX.GD.ZS) is identical. Gross savings (NY.GNS.ICTR.ZS) is identical for 2010–2013 but
0.8 to 6.0 points lower for 2014–2023 (range 14.4–22.3% instead of 14.4–26.0%). Only the treatment–capital channel
changes, since χ_t enters no other channel.

| | Before (mirror series) | Official WDI series |
|---|---|---|
| Central burden (M$ PPP 2021) | 507.545 | 492.820 |
| Mortality / Morbidity / Treatment (%) | 29.6 / 45.6 / 24.8 | 30.4 / 47.0 / 22.6 |
| Monte Carlo median [95%], central | 508.3 [430.5; 600.5] | 491.8 [419.6; 576.1] |
| Sobol S1: R / p | 0.806 / 0.183 | 0.767 / 0.224 |
| YLD/YLL multiplier 0.5 | 391.689 (38.3 / 29.5 / 32.2) | 376.966 (39.8 / 30.7 / 29.5) |
| YLD/YLL multiplier 1.5 | 623.478 | 608.751 |

With the official series, at a multiplier of 0.5 morbidity ranks second (behind mortality), no longer last.
The tables above this section report the values computed with the earlier series.
