"""Regression tests. Run with:  python -m pytest -q tests"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
from epic import data, analysis as A
from epic.model import Model

INP = data.load()


def test_legacy_working_paper_v24():
    # original specification: panel human capital, chi = 0.10, cost per case x GBD prevalence
    m = Model(INP, "central", legacy_h=True)
    total, phi = m.shapley(chi=0.10, cost_method="per_case")
    assert abs(total - 517.275285) < 1e-3
    assert abs(100 * phi["morbidity"] / total - 42.84) < 0.01


def test_no_neutralisation_reproduces_observed_gdp():
    m = Model(INP, "central")
    B, gap, Yc, Kc = m.run(rho=0.0, annual=True)
    assert abs(B) < 1e-6 and np.allclose(Yc, INP.gdp) and np.allclose(Kc, INP.capital)


def test_shapley_efficiency():
    for s in ("low", "central", "high"):
        total, phi = Model(INP, s).shapley()
        assert abs(sum(phi.values()) - total) < 1e-8


def test_central_result():
    assert abs(Model(INP, "central").run() - 492.820) < 1e-2


def test_treatment_cost_consistency_with_idf():
    tc = Model(INP, "central").treatment_cost("R", 2.0)
    assert 0.85 < tc[-1] / 159.5 < 1.0     # 2023 model value vs IDF 2024 national total


def test_ehcvm_consistency():
    """Consistency check of R (EHCVM 2021/22); uses the stored copy when the survey files are absent."""
    from epic import ehcvm as E
    ev, _ = E.validation()
    v = dict(zip(ev.indicator, ev.value))
    assert abs(v["R_implied"] - 1.9888) < 1e-3



def test_schooling_construction():
    """Schooling equals Barro-Lee in 2010 and has no break: annual changes stay below 0.2 years."""
    from epic import schooling
    P = INP.panel
    bl = schooling.barro_lee()
    b10 = bl[bl.year == 2010].set_index(["sex", "agefrom"]).yr_sch
    for s in ("M", "F"):
        for a in range(15, 65, 5):
            v = P[(P.Annee == 2010) & (P.Sexe == s) & (P.Age_Group == f"{a}-{a + 4}")].ys.iloc[0]
            assert abs(v - b10.loc[(s, a)]) < 1e-9
    jumps = P.sort_values("Annee").groupby(["Sexe", "Age_Group"]).ys.apply(lambda x: x.diff().abs().max())
    assert jumps.max() < 0.2


def test_participation_enes():
    """Participation equals the ILOSTAT ENES rates in survey years, 2015 level in 2010-2014, zero at 10-14."""
    from epic import participation
    P = INP.panel.set_index(["Annee", "Sexe", "Age_Group"]).ell
    pts = participation.survey_points("enes")
    for r in pts.itertuples():
        assert abs(P[(r.year, r.Sexe, r.Age_Group)] - r.rate) < 1e-12
    for s in ("F", "M"):
        for y in range(2010, 2015):
            assert abs(P[(y, s, "35-39")] - P[(2015, s, "35-39")]) < 1e-12
        assert (INP.panel[INP.panel.Age_Group == "10-14"].ell == 0).all()


def test_morbidity_link_sensitivity():
    """YLD/YLL multiplier: 1 reproduces the central Shapley values; 0.5 and 1.5 give the reported rows;
    the participation cap never binds; morbidity falls below mortality at 0.5."""
    m = Model(INP, "central")
    t0, p0 = m.shapley()
    t1, p1 = m.shapley(xi_mult=1.0)
    assert abs(t1 - t0) < 1e-10 and all(abs(p1[c] - p0[c]) < 1e-10 for c in p0)
    ml = A.morbidity_link(INP, A.models(INP))
    rows = ml.dropna(subset=["multiplier"]).set_index("multiplier")
    assert abs(rows.loc[0.5, "total"] - 376.97) < 0.01 and abs(rows.loc[1.5, "total"] - 608.75) < 0.01
    assert not rows.loc[0.5, "morbidity_exceeds_mortality"] and rows.loc[1.5, "morbidity_exceeds_mortality"]
    assert (rows.cells_at_participation_cap == 0).all()
