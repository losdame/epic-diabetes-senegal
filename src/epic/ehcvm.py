"""Consistency check of the cost ratio R against the EHCVM 2021/22 household survey (ANSD).

The survey micro-data are not redistributed with this package (ANSD licence). Place the CSV
release (SEN_2021_EHCVM-2_v01_M_CSV) in data/ehcvm/ or point EHCVM_DIR to it. When the files are
absent, the pipeline uses the stored results in data/derived/ehcvm_validation.csv.

R  (cost ratio): the IDF ratio compares spending of people with and without diabetes of the same
   age. Out-of-pocket (OOP) spending of people whose main health problem of the last 30 days was
   diabetes (s03q02 == 12) is compared with people aged 50-70 without diabetes. Undiagnosed people
   are assumed to spend like non-diabetics, so the implied population ratio is
   R = d * ratio + (1 - d), with d = 1 - UNDIAGNOSED_SHARE (IDF Atlas, 2024).
   Annual OOP = 4 x ambulatory spending of the last 3 months (s03q13-s03q18c)
              + last hospitalisation (s03q24) + health transport (s03q24b), 12-month recall.
   The reference group is not age- or sex-standardised; the check is one of consistency, not a
   validation of R (out-of-pocket payments only, 152 people, IDF share of undiagnosed cases).
Uncertainty: cluster (grappe) bootstrap, household weights, seed below.
"""
import os
from pathlib import Path

import numpy as np
import pandas as pd

from . import config as C

EHCVM_DIR = Path(os.environ.get("EHCVM_DIR", C.ROOT / "data" / "ehcvm"))
STORED = C.ROOT / "data" / "derived" / "ehcvm_validation.csv"
N_BOOT = 2000
SEED = 20261218
DIAB, REF_AGE = 12, (50, 70)
AMB_3M = ["s03q13", "s03q14", "s03q15", "s03q16", "s03q17", "s03q18a", "s03q18b", "s03q18c"]


def available():
    return all((EHCVM_DIR / f).exists() for f in
               ("s03_me_sen2021.csv", "ehcvm_welfare_sen2021.csv", "ehcvm_individu_sen2021.csv"))


def _read(name):
    return pd.read_csv(EHCVM_DIR / name, low_memory=False, encoding="latin-1")


def _clean(s):
    return s.where(s != 9999).fillna(0.0)


def _boot(groups, stat, rng):
    """groups: (G, k) array of cluster sums; stat maps a (k,) sum to a scalar."""
    G = len(groups)
    return np.array([stat(groups[rng.integers(0, G, G)].sum(0)) for _ in range(N_BOOT)])


def compute():
    rng = np.random.default_rng(SEED)
    wel = _read("ehcvm_welfare_sen2021.csv")[["grappe", "menage", "hhweight"]]
    ind = _read("ehcvm_individu_sen2021.csv")[["grappe", "menage", "numind", "age"]].rename(columns={"numind": "membres__id"})
    s3 = _read("s03_me_sen2021.csv").merge(wel, on=["grappe", "menage"]).merge(ind, on=["grappe", "menage", "membres__id"], how="left")
    s3["oop"] = 4 * sum(_clean(s3[c]) for c in AMB_3M) + _clean(s3.s03q24) + _clean(s3.s03q24b)
    s3["d"] = (s3.s03q02 == DIAB).astype(float)
    s3["ref"] = (s3.age.between(*REF_AGE) & (s3.d == 0)).astype(float)
    g = s3.assign(wd=s3.hhweight * s3.d, wr=s3.hhweight * s3.ref,
                  a=s3.hhweight * s3.d * s3.oop, b=s3.hhweight * s3.ref * s3.oop).groupby("grappe")[["wd", "wr", "a", "b"]].sum()
    ratio_fn = lambda v: (v[2] / v[0]) / (v[3] / v[1])
    dshare = 1 - C.UNDIAGNOSED_SHARE
    ratio = ratio_fn(g.sum().to_numpy())
    rb = _boot(g.to_numpy(), ratio_fn, rng)

    q = lambda x: (np.quantile(x, .025), np.quantile(x, .975))
    rows = [
        ("n_diabetes", int(s3.d.sum()), np.nan, np.nan),
        ("oop_annual_diabetes_fcfa", np.average(s3.oop, weights=s3.hhweight * s3.d), np.nan, np.nan),
        ("oop_annual_ref_50_70_fcfa", np.average(s3.oop, weights=s3.hhweight * s3.ref), np.nan, np.nan),
        ("ratio_diabetes_vs_ref", ratio, *q(rb)),
        ("R_implied", dshare * ratio + 1 - dshare, *q(dshare * rb + 1 - dshare)),
    ]
    return pd.DataFrame(rows, columns=["indicator", "value", "ci95_low", "ci95_high"])


def validation():
    """Recomputes from the micro-data when present (and refreshes the stored copy), else reads it."""
    if available():
        df = compute()
        STORED.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(STORED, index=False)
        return df, "recomputed"
    return pd.read_csv(STORED), "stored"

