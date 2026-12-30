"""Labour-force participation rates by sex and five-year age class (ell in the model).

Source: ILOSTAT, "Labour force participation rate by sex and age (%)", Senegal,
file data/raw/ilostat_lfpr_senegal.csv (downloaded from ilostat.ilo.org, micro-data processing).

Central series ("enes"): National Employment Surveys (ENES, source label
"LFS - National Employment Survey") of 2015, 2016, 2017, 2019, 2022 and 2023.
  * ILOSTAT's five-year classes (15-19 ... 60-64, 65+) are those of the model.
  * Rates are interpolated linearly between survey years and held at their 2015
    level for 2010-2014 (no ENES before 2015).
  * The 10-14 class is set to zero.

Sensitivity series ("enes_esps"): same, adding the 2011 Survey to Monitor Poverty
(ESPS, flagged by ILOSTAT as a break in series); 2010 is held at its 2011 level.
"""
import numpy as np
import pandas as pd

from . import config as C

FILE = C.DATA_RAW / "ilostat_lfpr_senegal.csv"
AGES = ["15-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49",
        "50-54", "55-59", "60-64", "65+"]
SOURCES = {
    "enes": ("LFS - National Employment Survey",),
    "enes_esps": ("LFS - National Employment Survey", "HS - Survey To Monitor Poverty"),
}


def ilostat():
    d = pd.read_csv(FILE)
    d = d[d["classif1.label"].str.startswith("Age (5-year bands)")].copy()
    d["Age_Group"] = d["classif1.label"].str.split(": ").str[1]
    d["Sexe"] = d["sex.label"].map({"Male": "M", "Female": "F", "Total": "T"})
    d["year"] = d["time"].astype(int)
    d["rate"] = d["obs_value"] / 100.0
    return d[["source.label", "year", "Sexe", "Age_Group", "rate"]]


def survey_points(variant="enes"):
    d = ilostat()
    d = d[d["source.label"].isin(SOURCES[variant]) & d.Sexe.isin(["F", "M"])
          & d.year.between(C.START - 5, C.END)]
    return d


def build(variant="enes"):
    """Returns DataFrame(Annee, Sexe, Age_Group, ell) covering every model cell."""
    pts = survey_points(variant)
    rows = []
    for s in ("F", "M"):
        for a in AGES:
            p = pts[(pts.Sexe == s) & (pts.Age_Group == a)].sort_values("year")
            if p.empty:
                raise ValueError(f"participation: no survey point for {s} {a}")
            # np.interp holds the first and last observed values outside the observed range
            v = np.interp(C.YEARS, p.year.to_numpy(), p.rate.to_numpy())
            rows += [dict(Annee=y, Sexe=s, Age_Group=a, ell=float(x)) for y, x in zip(C.YEARS, v)]
        rows += [dict(Annee=y, Sexe=s, Age_Group="10-14", ell=0.0) for y in C.YEARS]
    return pd.DataFrame(rows)
