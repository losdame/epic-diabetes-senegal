"""Mean years of schooling by age class and sex, 2010-2023 (input to the Mincer human-capital index).

Construction (documented in Section 4 of the manuscript):

1. Anchor year 2010: Barro and Lee (2013), Senegal, five-year age classes
   (data/raw/barro_lee_senegal_1950_2010.csv). The 65+ class is the Barro-Lee
   population-weighted mean of the 65-69, 70-74 and 75+ classes.
2. Cohort progression for 2015, 2020 and 2025: each five-year class takes the value
   of the next-younger class five years earlier (completed schooling does not change
   once a cohort has left school); the youngest class (15-19) keeps its 2010 value.
   The 65+ class at t+5 is the population-weighted mean of the 60-64 and 65+ classes
   at t (population in year t from the model panel, World Population Prospects 2024).
3. Linear interpolation between the 2010, 2015, 2020 and 2025 snapshots gives the
   annual series 2010-2023.
4. The 10-14 class is set to 5 years of schooling, as in the original panel.

The construction ignores differential mortality and migration across schooling
levels and, by holding the 15-19 class at its 2010 level, gives no schooling gains
to cohorts entering the labour force after 2010; both make the series conservative.
"""
import numpy as np
import pandas as pd

from . import config as C

AGES = ["15-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49", "50-54", "55-59", "60-64"]
SNAP_YEARS = (2010, 2015, 2020, 2025)
YS_10_14 = 5.0


def barro_lee():
    return pd.read_csv(C.ROOT / "data" / "raw" / "barro_lee_senegal_1950_2010.csv")


def _anchor_2010(bl):
    b = bl[bl.year == 2010]
    snap = {}
    for s in ("M", "F"):
        x = b[b.sex == s].set_index("agefrom")
        d = {f"{a}-{a + 4}": float(x.loc[a, "yr_sch"]) for a in range(15, 65, 5)}
        old = x.loc[[65, 70, 75]]
        d["65+"] = float(np.average(old.yr_sch, weights=old["pop"]))
        snap[s] = d
    return snap


def _population(panel):
    """Population by (year, sex, age class) from the model panel (WPP)."""
    return panel.set_index(["Annee", "Sexe", "Age_Group"])["N"]


def _shift(snap, pop, year):
    """Cohort progression from `year` to `year + 5`."""
    out = {}
    for s in ("M", "F"):
        d = {AGES[0]: snap[s][AGES[0]]}
        for i in range(1, len(AGES)):
            d[AGES[i]] = snap[s][AGES[i - 1]]
        py = min(year, C.END)
        w = np.array([pop.loc[(py, s, "60-64")], pop.loc[(py, s, "65+")]], float)
        d["65+"] = float(np.average([snap[s]["60-64"], snap[s]["65+"]], weights=w))
        out[s] = d
    return out


def build(panel):
    """Returns a DataFrame (Annee, Sexe, Age_Group, ys) for 2010-2023, both sexes, 12 classes."""
    pop = _population(panel)
    snaps = {2010: _anchor_2010(barro_lee())}
    for y0 in SNAP_YEARS[:-1]:
        snaps[y0 + 5] = _shift(snaps[y0], pop, y0)
    rows = []
    for y in C.YEARS:
        y0 = max(t for t in SNAP_YEARS if t <= y)
        y1 = y0 + 5
        f = (y - y0) / 5
        for s in ("M", "F"):
            rows.append((y, s, "10-14", YS_10_14))
            for a in AGES + ["65+"]:
                v0, v1 = snaps[y0][s][a], snaps[y1][s][a]
                rows.append((y, s, a, v0 + f * (v1 - v0)))
    return pd.DataFrame(rows, columns=["Annee", "Sexe", "Age_Group", "ys"])
