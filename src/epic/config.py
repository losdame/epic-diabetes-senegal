"""Central configuration of the EPIC-H retrospective model for diabetes in Senegal.

Every number used by the pipeline is defined here, with its source, so that a
reviewer can audit the specification in one place.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = ROOT / "data" / "raw"
DATA_EXT = ROOT / "data" / "external"
OUTPUTS = ROOT / "outputs"

PANEL_FILE = DATA_RAW / "panel_GBD2023_Senegal_2010_2023.csv"
GBD_RAW_FILE = DATA_RAW / "GBD2023_diabetes_Senegal_raw.csv"
PWT_FILE = DATA_RAW / "PWT110_Senegal_extract.csv"
CHE_FILE = DATA_EXT / "health_expenditure_pct_gdp.csv"
SAVINGS_FILE = DATA_EXT / "gross_savings_pct_gdp.csv"
IDF_REF_FILE = DATA_EXT / "idf_reference_values.csv"
IDF_COST_FILE = DATA_EXT / "idf_cost_per_case_ppp2021.csv"

START, END = 2010, 2023
YEARS = list(range(START, END + 1))
SCENARIOS = ("low", "central", "high")

# --- Central specification -------------------------------------------------
CENTRAL = dict(
    alpha=0.35,          # output elasticity of capital (Bloom et al. 2020; Chen et al. 2026: standard value)
    delta=0.05,          # depreciation (Grossmann et al. 2013, as in Chen et al. 2023)
    p=0.95,              # morbidity persistence, p = 1 - 1/D with D = prevalence/incidence (~20 years)
    r=0.02,              # social discount rate (Chen et al. 2023, 2026)
    rho=1.0,             # full neutralisation of the modelled effects
    R=2.0,               # diabetes cost ratio (IDF Diabetes Atlas, R = 2)
    chi="savings",       # chi_t = gross savings rate of year t (World Bank NY.GNS.ICTR.ZS), as in Chen et al. 2026
    cost_method="R",     # top-down attributable-fraction method
)

# Mincer coefficients (Chen et al. 2023, eTable 1)
ETA = (0.091, 0.1301, -0.0023)   # schooling (Psacharopoulos & Patrinos 2018); experience, experience^2 (Heckman et al. 2006)
SCHOOL_ENTRY_AGE = 5
AGE_REP_65PLUS = 70              # representative age of the open 65+ class
ELL_CAP = 0.95                   # upper bound on counterfactual participation (never binding in the central case)

# IDF reference values used for the consistency check and the sensitivity variants
UNDIAGNOSED_SHARE = 0.787        # IDF Atlas 11th ed., Senegal 2024
IDF_TOTAL_2024_ID_MILLION = 159.5

# Monetary conversion (PWT 11.0, Senegal 2021)
#   PPP conversion factor = xr * pl_gdpo = 222.738 FCFA per international dollar
#   market exchange rate  = xr          = 554.531 FCFA per US dollar
CHI_MANE = 0.10                  # savings rate used by Mane, Diagne & Kpegli (2019)

# --- Uncertainty analysis ----------------------------------------------------
SEED = 20260924
N_MC = 100_000
N_SOBOL = 2 ** 14
MC_DISTRIBUTIONS = {
    # name: (law, parameters)
    "alpha": ("uniform", (0.30, 0.40)),
    "delta": ("uniform", (0.03, 0.08)),
    "p": ("uniform", (0.85, 0.99)),
    "R": ("triangular", (1.5, 2.0, 3.0)),
}
SOBOL_BOUNDS = {
    "alpha": (0.30, 0.40),
    "delta": (0.03, 0.08),
    "p": (0.85, 0.99),
    "R": (1.5, 3.0),
}
