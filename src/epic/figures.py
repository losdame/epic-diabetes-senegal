"""Publication figures (vector PDF + 600-dpi PNG), French and English versions.

Design rules: one y-axis per panel, fixed colour per channel across all figures,
sequential single-hue shades for the ordered epidemiological scenarios,
recessive grid, no in-figure titles (captions belong to the manuscript).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from .labels import L, num, spec_label
from . import config as C

MM = 1 / 25.4
W2 = 174 * MM          # double-column width
CH_COLORS = {"morbidity": "#257de0", "mortality": "#f47230", "treatment": "#00b894"}
CH_ORDER = ("morbidity", "mortality", "treatment")
SC_COLORS = {"low": "#9cc3ef", "central": "#257de0", "high": "#143f73"}
GREY, INK, INK2 = "#8c8c8c", "#191919", "#555555"

plt.rcParams.update({
    "font.family": "Liberation Sans", "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5, "legend.fontsize": 7.5, "axes.edgecolor": "#bdbdbd", "axes.linewidth": 0.6,
    "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": False, "grid.color": "#e6e6e6", "grid.linewidth": 0.6,
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600, "legend.frameon": False,
})


def _fmt_axis(ax, lang, axis="y", nd=0):
    f = matplotlib.ticker.FuncFormatter(lambda v, _: num(v, nd, lang))
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(f)


def _save(fig, outdir, name):
    outdir.mkdir(parents=True, exist_ok=True)
    fig.savefig(outdir / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(outdir / f"{name}.png", bbox_inches="tight")
    plt.close(fig)


def fig1_annual(ann, lang, outdir):
    t = L[lang]
    fig, ax = plt.subplots(figsize=(W2, 70 * MM))
    years = sorted(ann.year.unique())
    bottom = np.zeros(len(years))
    for c in CH_ORDER:
        v = ann[ann.channel == c].sort_values("year").value.to_numpy()
        ax.bar(years, v, bottom=bottom, width=0.72, color=CH_COLORS[c], edgecolor="white", linewidth=0.8, label=t[c])
        bottom += v
    ax.grid(axis="y"); ax.set_axisbelow(True)
    ax.set_ylabel(t["f1_y"]); ax.set_xticks(years); ax.set_xticklabels([str(y) for y in years], rotation=0)
    _fmt_axis(ax, lang)
    ax.annotate(num(bottom[-1], 1, lang), (years[-1], bottom[-1]), xytext=(0, 3), textcoords="offset points",
                ha="center", va="bottom", fontsize=7, color=INK)
    ax.legend(ncol=3, loc="upper left", bbox_to_anchor=(0, 1.12))
    _save(fig, outdir, "Figure1_annual_loss_by_channel")


def fig2_shapley(sh, lang, outdir):
    t = L[lang]
    fig, ax = plt.subplots(figsize=(W2, 45 * MM))
    scen = list(C.SCENARIOS)[::-1]
    for i, s in enumerate(scen):
        left = 0
        d = sh[sh.scenario == s].set_index("channel")
        for c in CH_ORDER:
            w = d.loc[c, "share_pct"]
            ax.barh(i, w, left=left, height=0.62, color=CH_COLORS[c], edgecolor="white", linewidth=1.2)
            ax.text(left + w / 2, i, num(w, 1, lang) + ("\u202f%" if lang == "fr" else "%"), ha="center", va="center",
                    fontsize=7, color="white" if c == "morbidity" else INK)
            left += w
        ax.text(101.5, i, f"{t['f2_total']} : {num(d.total.iloc[0], 1, lang)}" if lang == "fr"
                else f"{t['f2_total']}: {num(d.total.iloc[0], 1, lang)}", va="center", fontsize=7, color=INK)
    ax.set_yticks(range(len(scen))); ax.set_yticklabels([t[s] for s in scen])
    ax.set_xlim(0, 100); ax.set_xlabel(t["f2_x"])
    ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
    ax.legend(handles=[Patch(color=CH_COLORS[c], label=t[c]) for c in CH_ORDER], ncol=3,
              loc="upper left", bbox_to_anchor=(0, 1.22))
    _save(fig, outdir, "Figure2_shapley_by_scenario")


def fig3_costs(tc, lang, outdir):
    t = L[lang]
    fig, ax = plt.subplots(figsize=(W2, 75 * MM))
    styles = {"tc_per_case_original": ("#b3b3b3", (0, (1, 1.5)), 1.2),
              "tc_R3": ("#8c8c8c", (0, (4, 2)), 1.2),
              "tc_idf_counts": ("#5f5f5f", (0, (6, 2, 1, 2)), 1.2),
              "tc_diagnosed": ("#3a3a3a", (0, (2, 2)), 1.2),
              "tc_R2": (CH_COLORS["treatment"], "solid", 2.2)}
    for k, (col, ls, lw) in styles.items():
        ax.plot(tc.year, tc[k], color=col, linestyle=ls, linewidth=lw, label=t[k], zorder=3 if k == "tc_R2" else 2)
    ax.scatter([2024], [C.IDF_TOTAL_2024_ID_MILLION], marker="D", s=22, color=INK, zorder=4, label=t["idf_point"])
    ax.grid(axis="y"); ax.set_axisbelow(True)
    ax.set_ylabel(t["f3_y"]); ax.set_xticks(list(range(2010, 2025, 2)))
    ax.set_ylim(0, None); _fmt_axis(ax, lang)
    ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.12))
    _save(fig, outdir, "Figure3_treatment_cost_methods")


def fig4_mc(draws, sh, lang, outdir):
    t = L[lang]
    fig, ax = plt.subplots(figsize=(W2, 50 * MM))
    scen = list(C.SCENARIOS)[::-1]
    for i, s in enumerate(scen):
        y = draws[s].to_numpy()
        q = np.quantile(y, [.025, .25, .5, .75, .975])
        ax.plot([q[0], q[4]], [i, i], color=SC_COLORS[s], linewidth=1.2, solid_capstyle="butt")
        ax.plot([q[1], q[3]], [i, i], color=SC_COLORS[s], linewidth=5, solid_capstyle="butt")
        ax.plot(q[2], i, "o", markersize=6, markerfacecolor="white", markeredgecolor=SC_COLORS[s], markeredgewidth=1.4)
        det = sh[sh.scenario == s].total.iloc[0]
        ax.plot(det, i - 0.28, marker="^", markersize=5, color=INK, linestyle="none")
        ax.text(q[4] + 12, i, f"{num(q[2], 0, lang)} [{num(q[0], 0, lang)} ; {num(q[4], 0, lang)}]" if lang == "fr"
                else f"{num(q[2], 0, lang)} [{num(q[0], 0, lang)}; {num(q[4], 0, lang)}]", va="center", fontsize=7)
    ax.set_yticks(range(len(scen))); ax.set_yticklabels([t[s] for s in scen])
    ax.set_xlabel(t["f4_x"]); ax.grid(axis="x"); ax.set_axisbelow(True); _fmt_axis(ax, lang, "x")
    ax.set_ylim(-0.6, len(scen) - 0.4); ax.set_xlim(200, 930)
    ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
    h = [Line2D([], [], color=GREY, lw=1.2, label=t["f4_legend_95"]),
         Line2D([], [], color=GREY, lw=5, label=t["f4_legend_50"]),
         Line2D([], [], marker="o", color=GREY, markerfacecolor="white", lw=0, label=t["f4_legend_med"]),
         Line2D([], [], marker="^", color=INK, lw=0, label=t["f4_legend_det"])]
    ax.legend(handles=h, ncol=4, loc="upper left", bbox_to_anchor=(0, 1.2))
    _save(fig, outdir, "Figure4_monte_carlo")


def fig5_sobol(sb, lang, outdir):
    t = L[lang]
    d = sb.sort_values("ST")
    fig, ax = plt.subplots(figsize=(W2, 55 * MM))
    y = np.arange(len(d)); hgt = 0.36
    ax.barh(y + hgt / 2, d.S1, height=hgt, color="#9cc3ef", xerr=d.S1_ci95_halfwidth, error_kw=dict(lw=0.7, capsize=2), label=t["S1"])
    ax.barh(y - hgt / 2, d.ST, height=hgt, color="#143f73", xerr=d.ST_ci95_halfwidth, error_kw=dict(lw=0.7, capsize=2), label=t["ST"])
    for yi, v, e in zip(y, d.ST, d.ST_ci95_halfwidth):
        ax.text(v + e + 0.02, yi - hgt / 2, num(v, 3, lang), va="center", fontsize=7)
    ax.set_yticks(y); ax.set_yticklabels([t[k] for k in d.parameter])
    ax.set_xlim(0, 1); ax.set_xlabel(t["f5_x"]); ax.grid(axis="x"); ax.set_axisbelow(True); _fmt_axis(ax, lang, "x", 1)
    ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower right")
    _save(fig, outdir, "Figure5_sobol")


def fig6_sensitivity(sens, lang, outdir):
    t = L[lang]
    d = sens.iloc[::-1].reset_index(drop=True)
    fig, (a, b) = plt.subplots(1, 2, figsize=(W2, 105 * MM), sharey=True, gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.08))
    y = np.arange(len(d))
    central = sens.loc[sens.spec == "central", "total"].iloc[0]
    a.axvline(central, color="#cfcfcf", lw=0.8, zorder=0)
    a.hlines(y, central, d.total, color="#cfcfcf", lw=0.8)
    a.plot(d.total, y, "o", color=CH_COLORS["morbidity"], markersize=4.5)
    for yi, v in zip(y, d.total):
        a.text(v + 8, yi, num(v, 0, lang), va="center", fontsize=6.8)
    a.set_yticks(y); a.set_yticklabels([spec_label(lang, s, c) for s, c in zip(d.spec, d["chi"] if "chi" in d else [None] * len(d))])
    a.set_xlim(380, 720); a.set_title(t["f6_a"], fontsize=8, loc="left"); a.grid(axis="x"); a.set_axisbelow(True)
    _fmt_axis(a, lang, "x"); a.tick_params(axis="y", length=0); a.spines["left"].set_visible(False)
    for i, row in d.iterrows():
        left = 0
        for c in CH_ORDER:
            w = row[f"{c}_pct"]
            b.barh(i, w, left=left, height=0.66, color=CH_COLORS[c], edgecolor="white", linewidth=0.8)
            b.text(left + w / 2, i, num(w, 0, lang), ha="center", va="center", fontsize=6.3,
                   color="white" if c == "morbidity" else INK)
            left += w
    b.set_xlim(0, 100); b.set_title(t["f6_b"], fontsize=8, loc="left"); b.tick_params(axis="y", length=0)
    b.spines["left"].set_visible(False)
    b.legend(handles=[Patch(color=CH_COLORS[c], label=t[c]) for c in CH_ORDER], ncol=3, loc="upper center",
             bbox_to_anchor=(0.45, -0.06))
    _save(fig, outdir, "Figure6_sensitivity")


def figS1_rho(rp, lang, outdir):
    t = L[lang]
    fig, ax = plt.subplots(figsize=(120 * MM, 75 * MM))
    for s in C.SCENARIOS:
        d = rp[rp.scenario == s]
        ax.plot(d.rho, d.burden, color=SC_COLORS[s], lw=2, marker="o", markersize=3.5)
        ax.text(1.02, d.burden.iloc[-1], t[s], va="center", fontsize=7.5, color=INK)
    ax.set_xlabel(t["fs1_x"]); ax.set_ylabel(t["fs1_y"]); ax.set_xlim(0, 1.12); ax.grid(axis="y"); ax.set_axisbelow(True)
    _fmt_axis(ax, lang); _fmt_axis(ax, lang, "x", 1)
    _save(fig, outdir, "FigureS1_rho_profile")


def fig0_design(lang, outdir):
    """Research-design schematic (vector)."""
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
    fr = lang == "fr"
    fig, ax = plt.subplots(figsize=(W2, 78 * MM))
    ax.set_xlim(0, 100); ax.set_ylim(8.5, 59); ax.axis("off")

    def box(x, y, w, h, title, lines, edge):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.0", lw=1.0,
                                    edgecolor=edge, facecolor="white"))
        ax.text(x + w / 2, y + h - 1.6, title, ha="center", va="top", fontsize=7.2, fontweight="bold", color=INK)
        ax.text(x + w / 2, y + h - 5.6, "\n".join(lines), ha="center", va="top", fontsize=6.2, color=INK2, linespacing=1.4)

    def arrow(x0, y0, x1, y1):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=7, lw=0.8, color="#8a8a8a",
                                     shrinkA=0, shrinkB=0))

    box(1, 13, 21.5, 38, "Données 2010–2023" if fr else "Data 2010–2023",
        (["GBD 2023 (édition IHME) :", "décès, YLD, YLL,", "prévalence 2010–2023", "(336 cellules)", "",
          "PWT 11.0 : PIB,", "capital, population", "",
          "WPP, Barro–Lee, ILOSTAT", "", "Banque mondiale :", "dépense de santé,", "épargne brute"] if fr else
         ["GBD 2023 (IHME release):", "deaths, YLD, YLL,", "prevalence 2010–2023", "(336 cells)", "",
          "PWT 11.0: GDP,", "capital, population", "",
          "WPP, Barro–Lee, ILOSTAT", "", "World Bank: health", "expenditure, gross", "savings"]), "#bdbdbd")
    ch = [("mortality", "Mortalité" if fr else "Mortality", ["Survie des cohortes" if fr else "Cohort survival", r"$\bar{N}_t(a,s)$"]),
          ("morbidity", "Morbidité" if fr else "Morbidity",
           (["Baisse simulée de la", "participation (YLD/YLL, p)"] if fr else
            ["Simulated drop in labor", "participation (YLD/YLL, p)"]) + [r"$\bar{\ell}_t(a,s)$"]),
          ("treatment", "Traitement-capital" if fr else "Treatment–capital",
           [(r"$TC_t = DS_t\,\dfrac{(R-1)\,\pi_t}{1+(R-1)\,\pi_t}$" if fr else
             r"$TC_t = HE_t\,\dfrac{(R-1)\,\pi_t}{1+(R-1)\,\pi_t}$"), "",
            r"$R = 2$ ; part investie : $\chi_t\,TC_t$" if fr else r"$R = 2$; share invested: $\chi_t\,TC_t$",
            r"($\chi_t$ : taux d'épargne brute)" if fr else r"($\chi_t$: gross savings rate)"])]
    for i, (k, t_, l_) in enumerate(ch):
        y = 42.5 - i * 16.0
        box(26.5, y, 25, 15, t_, l_, CH_COLORS[k])
        arrow(23.1, 32, 26.1, y + 7.5)
        arrow(51.9, y + 7.5, 55.9, 32)
    box(56.3, 17, 22.7, 30, "Modèle EPIC-H" if fr else "EPIC-H model",
        ([r"$Y_t = A_t K_t^{\alpha} H_t^{1-\alpha}$", "", r"$A_t$ : résidu qui reproduit", "le PIB observé", "",
          r"$\gamma^{\mathrm{eff}}_t$ : déduit de la", "trajectoire observée du capital", "",
          "Contrefactuel : canaux", "neutralisés dès 2010"] if fr else
         [r"$Y_t = A_t K_t^{\alpha} H_t^{1-\alpha}$", "", r"$A_t$: residual that matches", "observed GDP", "",
          r"$\gamma^{\mathrm{eff}}_t$: inferred from the", "observed capital path", "",
          "Counterfactual: channels", "removed from 2010"]), "#5f5f5f")
    arrow(79.4, 32, 83.6, 32)
    box(84, 15, 15, 34, "Résultats" if fr else "Outputs",
        (["Fardeau actualisé", "Shapley par canal", "Sensibilité au degré", "de neutralisation ρ", "Scénarios GBD",
          "Monte-Carlo", "Sobol", "Sensibilités"] if fr else
         ["Discounted burden", "Shapley by channel", "Sensitivity to", "neutralization", "degree ρ", "GBD scenarios",
          "Monte Carlo", "Sobol", "Sensitivity"]), "#bdbdbd")
    _save(fig, outdir, "Figure0_research_design")


def all_figures(res, lang, outdir):
    fig0_design(lang, outdir)
    fig1_annual(res["annual_shapley"], lang, outdir)
    fig2_shapley(res["shapley"], lang, outdir)
    fig3_costs(res["treatment_costs"], lang, outdir)
    fig4_mc(res["mc_draws"], res["shapley"], lang, outdir)
    fig5_sobol(res["sobol"], lang, outdir)
    fig6_sensitivity(res["sensitivity"], lang, outdir)
    figS1_rho(res["rho"], lang, outdir)
