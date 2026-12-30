"""All quantitative results of the manuscript. Each function returns a tidy DataFrame."""
import numpy as np
import pandas as pd
from SALib.sample import sobol as sobol_sample
from SALib.analyze import sobol as sobol_analyze

from . import config as C
from .model import Model, CHANNELS


def disc_gdp(inp, r=C.CENTRAL["r"]):
    return float(inp.gdp @ (1 + r) ** -np.arange(len(C.YEARS)))


def models(inp):
    return {s: Model(inp, s) for s in C.SCENARIOS}


# ----------------------------------------------------------------------------
def headline(inp, M):
    m = M["central"]
    B, gap, Yc, Kc = m.run(annual=True)
    und, _, _, _ = m.run(r=0.0, annual=True)
    rows = {
        "burden_ppp2021_million": B,
        "burden_fcfa_billion": B * inp.ppp_factor / 1000,
        "burden_usd_market_million": B * inp.ppp_factor / inp.xr_2021,
        "share_cum_disc_gdp_pct": 100 * B / disc_gdp(inp),
        "share_gdp2010_pct": 100 * B / inp.gdp[0],
        "undiscounted_burden_million": float(gap.sum()),
        "undiscounted_share_cum_gdp_pct": 100 * float(gap.sum()) / inp.gdp.sum(),
        "mean_annual_loss_undiscounted": float(gap.mean()),
        "loss_2023_million": float(gap[-1]),
        "loss_2023_pct_gdp": 100 * float(gap[-1] / inp.gdp[-1]),
        "capital_gap_2023_million": float(Kc[-1] - inp.capital[-1]),
        "extra_population_2023": m.extra_population(),
        "ppp_factor_fcfa_per_id": inp.ppp_factor,
        "xr_fcfa_per_usd_2021": inp.xr_2021,
    }
    return pd.DataFrame({"indicator": list(rows), "value": list(rows.values())})


def trajectory(inp, M):
    m = M["central"]
    _, gap, Yc, Kc = m.run(annual=True)
    return pd.DataFrame({"year": C.YEARS, "gdp_observed": inp.gdp, "gdp_counterfactual": Yc, "output_gap": gap,
                         "output_gap_pct_gdp": 100 * gap / inp.gdp, "capital_observed": inp.capital,
                         "capital_counterfactual": Kc})


def treatment_costs(inp, M):
    m = M["central"]
    che = inp.che_share * inp.gdp
    df = pd.DataFrame({"year": C.YEARS, "health_expenditure": che,
                       "prevalence_pct_population": 100 * m.prev_all / inp.population,
                       "tc_R2": m.treatment_cost("R", 2.0), "tc_R3": m.treatment_cost("R", 3.0),
                       "tc_diagnosed": m.treatment_cost("diagnosed"), "tc_idf_counts": m.treatment_cost("idf_counts"),
                       "tc_per_case_original": m.treatment_cost("per_case"), "savings_rate": inp.savings})
    df["tc_R2_pct_health_exp"] = 100 * df.tc_R2 / df.health_expenditure
    df["tc_R2_pct_gdp"] = 100 * df.tc_R2 / inp.gdp
    df["tc_R2_per_case"] = df.tc_R2 * 1e6 / m.prev_all
    return df


def shapley_table(inp, M):
    rows = []
    for s in C.SCENARIOS:
        total, phi = M[s].shapley()
        for c in CHANNELS:
            rows.append(dict(scenario=s, channel=c, value=phi[c], share_pct=100 * phi[c] / total, total=total,
                             total_pct_cum_gdp=100 * total / disc_gdp(inp)))
    return pd.DataFrame(rows)


def annual_shapley(inp, M, scenario="central"):
    """Shapley attribution of each year's (undiscounted) output gap, central parameters."""
    from itertools import combinations
    from math import factorial
    m = M[scenario]
    gaps = {}
    for k in range(4):
        for S in combinations(CHANNELS, k):
            gaps[frozenset(S)] = m.run(channels=S, annual=True)[1]
    rows = []
    for c in CHANNELS:
        others = [o for o in CHANNELS if o != c]
        phi = sum(factorial(len(S)) * factorial(2 - len(S)) / 6 * (gaps[frozenset(S) | {c}] - gaps[frozenset(S)])
                  for k in range(3) for S in combinations(others, k))
        rows += [dict(year=y, channel=c, value=v) for y, v in zip(C.YEARS, phi)]
    return pd.DataFrame(rows)


def rho_profile(inp, M):
    rows = []
    for s in C.SCENARIOS:
        for rho in np.round(np.linspace(0, 1, 11), 2):
            rows.append(dict(scenario=s, rho=rho, burden=M[s].run(rho=rho)))
    return pd.DataFrame(rows)


def sensitivity(inp, M):
    m = M["central"]
    specs = [
        ("central", {}),
        ("chi_mane", dict(chi=C.CHI_MANE)),
        ("R3", dict(R=3.0)),
        ("cost_diagnosed", dict(cost_method="diagnosed")),
        ("cost_idf_counts", dict(cost_method="idf_counts")),
        ("cost_per_case", dict(cost_method="per_case")),
        ("alpha_030", dict(alpha=0.30)),
        ("alpha_040", dict(alpha=0.40)),
        ("alpha_pwt", dict(alpha=round(1 - 0.4994, 4))),
        ("delta_003", dict(delta=0.03)),
        ("delta_008", dict(delta=0.08)),
        ("p_085", dict(p=0.85)),
        ("p_099", dict(p=0.99)),
        ("xi_050", dict(xi_mult=0.5)),
        ("xi_150", dict(xi_mult=1.5)),
        ("r_0", dict(r=0.0)),
        ("r_3", dict(r=0.03)),
    ]
    rows = []
    for name, kw in specs:
        total, phi = m.shapley(**kw)
        r = kw.get("r", C.CENTRAL["r"])
        rows.append(dict(spec=name, total=total, pct_cum_gdp=100 * total / disc_gdp(inp, r),
                         chi=kw["chi"] if isinstance(kw.get("chi"), float) else np.nan,
                         **{f"{c}_pct": 100 * phi[c] / total for c in CHANNELS}))
    # human capital of the 65+ class set equal to that of the 60-64 class
    m2 = Model(inp, "central")
    for t in range(m2.T):
        for sex in ("F", "M"):
            sel = (m2.yi == t) & (inp.panel.Sexe.to_numpy() == sex)
            m2.h[sel & (m2.age_index == 11)] = m2.h[sel & (m2.age_index == 10)][0]
    m2.H_obs = np.bincount(m2.yi, weights=m2.h * m2.ell * m2.N, minlength=m2.T)
    total, phi = m2.shapley()
    rows.append(dict(spec="h65_equal_h6064", total=total, pct_cum_gdp=100 * total / disc_gdp(inp),
                     **{f"{c}_pct": 100 * phi[c] / total for c in CHANNELS}))
    return pd.DataFrame(rows)


def morbidity_link(inp, M, mults=(0.5, 1.0, 1.5)):
    """Sensitivity to the assumed link between disability and labour force participation.

    The YLD/YLL ratio of equation (5) is multiplied by a constant; every other parameter stays central.
    Reports burden, Shapley shares, whether morbidity still exceeds premature mortality, whether the
    participation cap binds, and (documented, not cited in the text) the multiplier at which the
    morbidity and mortality contributions are equal.
    """
    from scipy.optimize import brentq
    m = M["central"]
    p = C.CENTRAL["p"]
    rows = []
    for k in mults:
        total, phi = m.shapley(xi_mult=k)
        sx = m.sigma[m.J] * (k * m.xi[m.J]) * m.mask
        pl = np.prod(1 - p ** (m.Kk - 1) * sx, axis=1)
        rows.append(dict(multiplier=k, total=total, pct_cum_gdp=100 * total / disc_gdp(inp),
                         **{f"{c}_value": phi[c] for c in CHANNELS},
                         **{f"{c}_pct": 100 * phi[c] / total for c in CHANNELS},
                         morbidity_exceeds_mortality=bool(phi["morbidity"] > phi["mortality"]),
                         cells_at_participation_cap=int((m.ell / pl > C.ELL_CAP).sum())))
    f = lambda k: (lambda ph: ph["morbidity"] - ph["mortality"])(m.shapley(xi_mult=k)[1])
    k_star = brentq(f, 0.05, 1.0, xtol=1e-6)
    rows.append(dict(multiplier=np.nan, total=np.nan, pct_cum_gdp=np.nan, threshold_morbidity_equals_mortality=k_star))
    return pd.DataFrame(rows)


# ----------------------------------------------------------------- uncertainty
def _draws(rng, n):
    out = {}
    for k, (law, prm) in C.MC_DISTRIBUTIONS.items():
        out[k] = rng.uniform(*prm, n) if law == "uniform" else rng.triangular(*prm, n)
    return out


def _eval(m, d, r=C.CENTRAL["r"], batch=5000):
    n = len(d["alpha"]); out = np.empty(n)
    chi = m.chi_series("savings")
    for s in range(0, n, batch):
        e = slice(s, min(n, s + batch))
        hb = m.hbar(1.0, 1.0, d["p"][e])
        tc = m.treatment_cost("R", d["R"][e])
        out[e] = m.simulate(d["alpha"][e], d["delta"][e], chi, tc, hb, r)
    return out


def monte_carlo(inp, M):
    rng = np.random.default_rng(C.SEED)
    d = _draws(rng, C.N_MC)
    summary, draws = [], {}
    for s in C.SCENARIOS:
        y = _eval(M[s], d)
        draws[s] = y
        summary.append(dict(scenario=s, n=len(y), mean=y.mean(), sd=y.std(ddof=1), median=np.median(y),
                            q025=np.quantile(y, .025), q975=np.quantile(y, .975),
                            median_pct_cum_gdp=100 * np.median(y) / disc_gdp(inp),
                            q025_pct=100 * np.quantile(y, .025) / disc_gdp(inp),
                            q975_pct=100 * np.quantile(y, .975) / disc_gdp(inp)))
    return pd.DataFrame(summary), pd.DataFrame(draws)


def sobol(inp, M):
    names = list(C.SOBOL_BOUNDS)
    prob = {"num_vars": len(names), "names": names, "bounds": [list(C.SOBOL_BOUNDS[k]) for k in names]}
    X = sobol_sample.sample(prob, C.N_SOBOL, calc_second_order=False, seed=C.SEED)
    d = {k: X[:, i] for i, k in enumerate(names)}
    Y = _eval(M["central"], d)
    S = sobol_analyze.analyze(prob, Y, calc_second_order=False, seed=C.SEED)
    return pd.DataFrame({"parameter": names, "S1": S["S1"], "S1_ci95_halfwidth": S["S1_conf"],
                         "ST": S["ST"], "ST_ci95_halfwidth": S["ST_conf"]})


def participation_esps(inp):
    """Sensitivity (appendix): participation series adding the ESPS 2011 survey point."""
    m = Model(inp, "central", ell_col="ell_enes_esps")
    total, phi = m.shapley()
    return pd.DataFrame([dict(spec="participation_enes_esps", total=total,
                              pct_cum_gdp=100 * total / disc_gdp(inp),
                              **{f"{c}_pct": 100 * phi[c] / total for c in CHANNELS})])


def legacy_check(inp):
    """Reproduces the working-paper v2.4 central result (517.275) with its original specification."""
    m = Model(inp, "central", legacy_h=True)
    return m.run(chi=0.10, cost_method="per_case")
