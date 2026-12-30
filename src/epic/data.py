"""Data loading. All inputs are read from data/; nothing is downloaded at run time."""
from dataclasses import dataclass
import numpy as np
import pandas as pd

from . import config as C
from . import schooling
from . import participation


@dataclass
class Inputs:
    panel: pd.DataFrame          # 336 cells: year x 12 age classes x 2 sexes
    gdp: np.ndarray              # real GDP, million 2021 PPP dollars (PWT rgdpna)
    capital: np.ndarray          # capital stock, million 2021 PPP dollars (PWT rnna)
    population: np.ndarray       # total population, persons (PWT pop)
    che_share: np.ndarray        # current health expenditure, share of GDP
    savings: np.ndarray          # gross savings, share of GDP
    cost_per_case: np.ndarray    # IDF-based cost per case, 2021 PPP dollars (sensitivity only)
    ppp_factor: float            # FCFA per 2021 international dollar
    xr_2021: float               # FCFA per US dollar, 2021


def _series(df, col):
    s = df.set_index("year")[col]
    missing = [y for y in C.YEARS if y not in s.index]
    if missing:
        raise ValueError(f"{col}: missing years {missing}")
    return s.loc[C.YEARS].to_numpy(dtype=float)


def load() -> Inputs:
    panel = pd.read_csv(C.PANEL_FILE, sep=";", encoding="utf-8-sig")
    panel = panel.sort_values(["Annee", "Age_Index", "Sexe"]).reset_index(drop=True)
    if len(panel) != 336:
        raise ValueError("panel must contain 336 cells")
    # Schooling: rebuilt from Barro-Lee 2010 by cohort progression (src/epic/schooling.py).
    # The panel's original column is kept as ys_panel_v24 (used only by the legacy check, through h).
    ys = schooling.build(panel)
    panel = panel.rename(columns={"ys": "ys_panel_v24"}).merge(ys, on=["Annee", "Sexe", "Age_Group"], how="left")
    if panel.ys.isna().any():
        raise ValueError("schooling: missing cells")
    # Participation: ILOSTAT ENES rates by sex and age (src/epic/participation.py).
    # The panel's original column is kept as ell_panel_v24 (used only by the legacy check).
    ell = participation.build("enes")
    ell_esps = participation.build("enes_esps").rename(columns={"ell": "ell_enes_esps"})
    panel = (panel.rename(columns={"ell": "ell_panel_v24"})
             .merge(ell, on=["Annee", "Sexe", "Age_Group"], how="left")
             .merge(ell_esps, on=["Annee", "Sexe", "Age_Group"], how="left"))
    if panel[["ell", "ell_enes_esps"]].isna().any().any():
        raise ValueError("participation: missing cells")
    pwt = pd.read_csv(C.PWT_FILE)
    che = pd.read_csv(C.CHE_FILE)
    sav = pd.read_csv(C.SAVINGS_FILE)
    cpc = pd.read_csv(C.IDF_COST_FILE)

    gdp = _series(pwt, "rgdpna")
    cap = _series(pwt, "rnna")
    # consistency with the panel (the panel stores the same PWT series)
    pg = panel.groupby("Annee")[["GDP_obs", "K_obs"]].first().loc[C.YEARS]
    assert np.allclose(pg.GDP_obs, gdp, rtol=1e-6) and np.allclose(pg.K_obs, cap, rtol=1e-6)

    row21 = pwt.set_index("year").loc[2021]
    return Inputs(
        panel=panel,
        gdp=gdp,
        capital=cap,
        population=_series(pwt, "pop") * 1e6,
        che_share=_series(che, "che_pct_gdp") / 100,
        savings=_series(sav, "gross_savings_pct_gdp") / 100,
        cost_per_case=_series(cpc, "cost_per_case_PPP2021"),
        ppp_factor=float(row21.xr * row21.pl_gdpo),
        xr_2021=float(row21.xr),
    )
