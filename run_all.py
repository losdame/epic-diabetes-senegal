#!/usr/bin/env python3
"""Reproduces every number, table and figure of the manuscript.

Usage:  python run_all.py            (full run, ~1 minute)
        python run_all.py --quick    (skips Monte Carlo and Sobol)
"""
import importlib.metadata
import json
import platform
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
import SALib

from epic import config as C, data, analysis as A, figures as F, tables as T, ehcvm as E


def main(quick=False):
    t0 = time.time()
    inp = data.load()
    M = A.models(inp)

    legacy = A.legacy_check(inp)
    assert abs(legacy - 517.275285) < 1e-3, legacy

    ev, ev_source = E.validation()
    res = {
        "ehcvm_validation": ev,
        "headline": A.headline(inp, M),
        "trajectory": A.trajectory(inp, M),
        "treatment_costs": A.treatment_costs(inp, M),
        "shapley": A.shapley_table(inp, M),
        "annual_shapley": A.annual_shapley(inp, M),
        "rho": A.rho_profile(inp, M),
        "sensitivity": A.sensitivity(inp, M),
        "morbidity_link": A.morbidity_link(inp, M),
        "participation_esps": A.participation_esps(inp),
    }
    if not quick:
        res["mc_summary"], res["mc_draws"] = A.monte_carlo(inp, M)
        res["sobol"] = A.sobol(inp, M)

    out = C.OUTPUTS / "results"
    out.mkdir(parents=True, exist_ok=True)
    for k, v in res.items():
        if k == "mc_draws":
            v.to_csv(out / "monte_carlo_draws.csv.gz", index=False, compression="gzip")
        else:
            v.to_csv(out / f"{k}.csv", index=False)

    if not quick:
        for lang in ("fr", "en"):
            F.all_figures(res, lang, C.OUTPUTS / "figures" / lang)
            T.all_tables(res, lang, C.OUTPUTS / "tables" / lang)

    meta = {
        "legacy_check_working_paper_v2_4": legacy,
        "central_specification": {k: v for k, v in C.CENTRAL.items()},
        "seed": C.SEED, "n_mc": C.N_MC, "n_sobol_base": C.N_SOBOL,
        "python": platform.python_version(), "numpy": np.__version__, "pandas": pd.__version__,
        "matplotlib": matplotlib.__version__, "SALib": importlib.metadata.version("SALib"),
        "ehcvm_validation_source": ev_source,
        "runtime_seconds": round(time.time() - t0, 1),
    }
    (out / "run_metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    hd = dict(zip(res["headline"].indicator, res["headline"].value))
    print(f"Central burden: {hd['burden_ppp2021_million']:.3f} million 2021 PPP $  "
          f"({hd['share_cum_disc_gdp_pct']:.4f}% of cumulative discounted GDP)")
    print(f"Legacy check (working paper v2.4): {legacy:.6f}")
    print(f"Done in {meta['runtime_seconds']} s. Outputs in {C.OUTPUTS}")


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
