"""Retrospective EPIC-H model (Bloom et al. 2020; Chen et al. 2023, 2026) adapted to Senegal, 2010-2023.

Notation follows the manuscript:
    Y_t = A_t K_t^alpha H_t^(1-alpha)
    H_t = sum_{a,s} h_t(a,s) l_t(a,s) N_t(a,s)
    K_{t+1} = (1-delta) K_t + gamma_t Y_t  (+ rho chi_t TC_t in the counterfactual)
A_t and gamma_t are calibrated each year so that the no-neutralisation path
reproduces observed GDP and capital exactly.

All functions are vectorised over Monte Carlo draws: parameters may be scalars
or 1-D arrays of length D; outputs then carry a leading draw dimension.
"""
from itertools import combinations
from math import factorial
import numpy as np

from . import config as C

CHANNELS = ("mortality", "morbidity", "treatment")


def mincer(ys, age, eta=C.ETA):
    x = np.maximum(age - ys - C.SCHOOL_ENTRY_AGE, 0.0)
    return np.exp(eta[0] * ys + eta[1] * x + eta[2] * x ** 2)


def _age_to_index(age):
    if age < 10:
        return None
    if age >= 65:
        return 11
    return int((age - 10) // 5)


class Model:
    def __init__(self, inp, scenario="central", legacy_h=False, ell_col=None):
        P = inp.panel
        self.inp = inp
        self.scenario = scenario
        self.years = np.array(C.YEARS)
        self.T = len(C.YEARS)
        self.yi = (P.Annee - C.START).to_numpy()
        self.age_index = P.Age_Index.to_numpy()
        self.N = P.N.to_numpy(float)
        # legacy check: original panel participation; otherwise the ILOSTAT ENES series (or ell_col)
        self.ell = P[ell_col or ("ell_panel_v24" if legacy_h else "ell")].to_numpy(float)
        age = np.where(self.age_index == 11, C.AGE_REP_65PLUS, P.Age_Mid.to_numpy(float))
        self.h = P.h.to_numpy(float) if legacy_h else mincer(P.ys.to_numpy(float), age)

        suffix = {"central": "", "low": "_lower", "high": "_upper"}[scenario]
        self.sigma = P["sigma_r" + suffix].to_numpy(float)
        yld = P["YLD" + suffix].to_numpy(float)
        yll = P["YLL" + suffix].to_numpy(float)
        self.xi = np.where(yll > 0, yld / np.where(yll > 0, yll, 1), 0.0)
        self.prev = P["prevalence" + suffix].to_numpy(float)

        # look-back structure of the cohort reconstruction (section 3.3.1)
        key = {(int(t), int(a), s): i for i, (t, a, s) in enumerate(zip(self.yi, self.age_index, P.Sexe))}
        rows = []
        for i, (t, a, s) in enumerate(zip(self.yi, self.age_index, P.Sexe)):
            x = C.AGE_REP_65PLUS if a == 11 else int(P.Age_Mid.iloc[i])
            terms = []
            for k in range(1, int(t) + 1):
                ai = _age_to_index(x - k)
                if ai is None:
                    break
                j = key.get((int(t) - k, ai, s))
                if j is not None:
                    terms.append((k, j))
            rows.append(terms)
        kmax = max(len(r) for r in rows) or 1
        self.J = np.zeros((len(rows), kmax), int)
        self.Kk = np.ones((len(rows), kmax))
        self.mask = np.zeros((len(rows), kmax), bool)
        for i, terms in enumerate(rows):
            for m, (k, j) in enumerate(terms):
                self.J[i, m], self.Kk[i, m], self.mask[i, m] = j, k, True

        self.H_obs = np.bincount(self.yi, weights=self.h * self.ell * self.N, minlength=self.T)
        self.prev15 = np.bincount(self.yi, weights=np.where(self.age_index >= 1, self.prev, 0), minlength=self.T)
        self.prev_all = np.bincount(self.yi, weights=self.prev, minlength=self.T)

    # ------------------------------------------------------------------ labour
    def hbar(self, rho_mort=1.0, rho_morb=1.0, p=C.CENTRAL["p"], xi_mult=1.0):
        """Counterfactual effective labour per year. p may be an array of draws (D,).

        xi_mult scales the YLD/YLL ratio in equation (5) (sensitivity of the disability-participation link).
        """
        p = np.atleast_1d(np.asarray(p, float))
        sig = self.sigma[self.J] * self.mask                      # (n, k)
        sx = self.sigma[self.J] * (xi_mult * self.xi[self.J]) * self.mask     # (n, k)
        pn = np.prod(1 - rho_mort * sig, axis=1)                  # (n,)
        n_bar = self.N / pn
        if rho_morb > 0:
            powk = p[:, None, None] ** (self.Kk[None] - 1)        # (D, n, k)
            pl = np.prod(1 - rho_morb * powk * sx[None], axis=2)  # (D, n)
            ell_bar = np.minimum(self.ell[None] / pl, C.ELL_CAP)
        else:
            ell_bar = np.broadcast_to(self.ell, (len(p), len(self.ell)))
        contrib = self.h[None] * n_bar[None] * ell_bar             # (D, n)
        out = np.zeros((len(p), self.T))
        for t in range(self.T):
            out[:, t] = contrib[:, self.yi == t].sum(axis=1)
        return out if len(p) > 1 else out[0]

    def extra_population(self, year=C.END):
        pn = np.prod(1 - self.sigma[self.J] * self.mask, axis=1)
        sel = self.yi == (year - C.START)
        return float((self.N[sel] / pn[sel] - self.N[sel]).sum())

    # --------------------------------------------------------- treatment costs
    def treatment_cost(self, method=C.CENTRAL["cost_method"], R=C.CENTRAL["R"]):
        """Annual diabetes treatment cost, million 2021 PPP dollars. R may be an array (D,)."""
        inp = self.inp
        if method == "R":
            R = np.asarray(R, float)[..., None] if np.ndim(R) else float(R)
            pi = self.prev_all / inp.population
            share = (R - 1) * pi / (1 + (R - 1) * pi)
            return inp.che_share * inp.gdp * share
        if method == "diagnosed":
            return inp.cost_per_case * self.prev15 * (1 - C.UNDIAGNOSED_SHARE) / 1e6
        if method == "idf_counts":
            g = (251.6 / 146.5) ** (1 / 13)
            counts = np.array([146.5e3 * g ** (y - 2011) for y in C.YEARS])
            return inp.cost_per_case * counts / 1e6
        if method == "per_case":   # original working-paper specification
            return inp.cost_per_case * self.prev15 / 1e6
        raise ValueError(method)

    def chi_series(self, chi=C.CENTRAL["chi"]):
        if isinstance(chi, str) and chi == "savings":
            return self.inp.savings.copy()
        return np.full(self.T, float(chi))

    # --------------------------------------------------------------- simulate
    def simulate(self, alpha, delta, chi, tc, hbar, r=C.CENTRAL["r"], annual=False):
        """Discounted cumulative output gap B = sum_t (Ybar_t - Y_t)/(1+r)^(t-2010).

        alpha, delta: scalars or (D,); chi, tc: (T,) or (D,T) [chi already multiplied by rho];
        hbar: (T,) or (D,T).
        """
        Y, K = self.inp.gdp, self.inp.capital
        alpha = np.atleast_1d(np.asarray(alpha, float))
        delta = np.atleast_1d(np.asarray(delta, float))
        D = max(len(alpha), len(delta), np.atleast_2d(hbar).shape[0], np.atleast_2d(tc).shape[0], np.atleast_2d(chi).shape[0])
        alpha = np.broadcast_to(alpha, (D,))
        delta = np.broadcast_to(delta, (D,))
        hbar = np.broadcast_to(np.atleast_2d(hbar), (D, self.T))
        inflow = np.broadcast_to(np.atleast_2d(chi) * np.atleast_2d(tc), (D, self.T))
        A = Y[None] / (K[None] ** alpha[:, None] * self.H_obs[None] ** (1 - alpha[:, None]))
        gamma = (K[None, 1:] - (1 - delta[:, None]) * K[None, :-1]) / Y[None, :-1]
        Kc = np.empty((D, self.T)); Yc = np.empty((D, self.T)); Kc[:, 0] = K[0]
        for t in range(self.T):
            Yc[:, t] = A[:, t] * Kc[:, t] ** alpha * hbar[:, t] ** (1 - alpha)
            if t < self.T - 1:
                Kc[:, t + 1] = (1 - delta) * Kc[:, t] + gamma[:, t] * Yc[:, t] + inflow[:, t]
        gap = Yc - Y[None]
        disc = (1 + r) ** -np.arange(self.T)
        B = gap @ disc
        if annual:
            return (B, gap, Yc, Kc) if D > 1 else (B[0], gap[0], Yc[0], Kc[0])
        return B if D > 1 else float(B[0])

    # ------------------------------------------------------------------ helpers
    def run(self, alpha=C.CENTRAL["alpha"], delta=C.CENTRAL["delta"], p=C.CENTRAL["p"], r=C.CENTRAL["r"],
            rho=1.0, chi=C.CENTRAL["chi"], cost_method=C.CENTRAL["cost_method"], R=C.CENTRAL["R"],
            channels=CHANNELS, annual=False, xi_mult=1.0):
        hb = self.hbar(rho if "mortality" in channels else 0.0, rho if "morbidity" in channels else 0.0, p, xi_mult)
        tc = self.treatment_cost(cost_method, R)
        ch = self.chi_series(chi) * (rho if "treatment" in channels else 0.0)
        return self.simulate(alpha, delta, ch, tc, hb, r, annual)

    def shapley(self, **kw):
        vals = {}
        for k in range(4):
            for S in combinations(CHANNELS, k):
                vals[frozenset(S)] = self.run(channels=S, **kw)
        total = vals[frozenset(CHANNELS)]
        phi = {}
        for c in CHANNELS:
            others = [o for o in CHANNELS if o != c]
            phi[c] = sum(factorial(len(S)) * factorial(2 - len(S)) / 6 * (vals[frozenset(S) | {c}] - vals[frozenset(S)])
                         for k in range(3) for S in combinations(others, k))
        assert abs(vals[frozenset()]) < 1e-6 and abs(sum(phi.values()) - total) < 1e-6
        return total, phi
