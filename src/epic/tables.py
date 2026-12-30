"""Publication tables (CSV, LaTeX booktabs, Markdown), French and English."""
import pandas as pd

from .labels import L, num, spec_label
from . import config as C

PCT = {"fr": "\u202f%", "en": "%"}


def _pct(x, nd, lang):
    return num(x, nd, lang) + PCT[lang]


def t1_parameters(lang):
    fr = lang == "fr"
    rows = [
        ("α", "Élasticité de la production au capital" if fr else "Output elasticity of capital", "0.35", "0.30–0.40",
         "Grossmann et al. (2013); Mané et al. (2019)"),
        ("δ", "Taux de dépréciation" if fr else "Depreciation rate", "0.05", "0.03–0.08", "PWT 11.0 (Sénégal : 0,048 en moyenne, 2010–2023) ; Cuddington (1993)" if fr else "PWT 11.0 (Senegal: 0.048 on average, 2010–2023); Cuddington (1993)"),
        ("η₁, η₂, η₃", "Coefficients de Mincer" if fr else "Mincer coefficients", "0.091; 0.1301; −0.0023", "—",
         "Psacharopoulos & Patrinos (2018); Heckman et al. (2006)"),
        ("p", "Persistance de la morbidité" if fr else "Morbidity persistence", "0.95", "0.85–0.99",
         "GBD 2023: prevalence/incidence" if not fr else "GBD 2023 : prévalence/incidence"),
        ("χₜ", "Part des dépenses évitées réinvestie" if fr else "Share of avoided spending invested",
         "Taux d'épargne brute (14,4–22,3 %)" if fr else "Gross savings rate (14.4–22.3%)",
         "—", "World Bank WDI (NY.GNS.ICTR.ZS); Chen et al. (2026)"),
        ("R", "Ratio de coût du diabète" if fr else "Diabetes cost ratio", "2", "1.5–3 (mode 2 pour le Monte-Carlo)" if fr else "1.5–3 (mode 2 in the Monte Carlo)", "Williams et al. (2020); IDF (2025)"),
        ("r", "Taux d'actualisation" if fr else "Discount rate", "0.02", "0; 0.03 (séparément)" if fr else "0; 0.03 (separately)",
         "Chen et al. (2023, 2026)"),
        ("ρ", "Degré de neutralisation" if fr else "Degree of neutralization", "1", "0–1", "—"),
    ]
    cols = (["Symbole", "Paramètre", "Valeur centrale", "Plage d'incertitude", "Source"] if fr
            else ["Symbol", "Parameter", "Central value", "Uncertainty range", "Source"])
    df = pd.DataFrame(rows, columns=cols)
    if fr:
        df.iloc[:, 2] = df.iloc[:, 2].str.replace(".", ",", regex=False).str.replace(";", " ;", regex=False)
        df.iloc[:, 3] = df.iloc[:, 3].str.replace(".", ",", regex=False)
    return df


def t2_costs(tc, lang):
    fr = lang == "fr"
    sel = tc[tc.year.isin([2010, 2013, 2016, 2019, 2021, 2023])]
    df = pd.DataFrame({
        "Année" if fr else "Year": sel.year.astype(str),
        ("Dépense de santé (M$)" if fr else "Health expenditure ($m)"): [num(v, 0, lang) for v in sel.health_expenditure],
        ("Prévalence π (%)" if fr else "Prevalence π (%)"): [num(v, 2, lang) for v in sel.prevalence_pct_population],
        ("Part du diabète (%)" if fr else "Diabetes share (%)"): [num(v, 2, lang) for v in sel.tc_R2_pct_health_exp],
        ("Coût de traitement, R = 2 (M$)" if fr else "Treatment cost, R = 2 ($m)"): [num(v, 1, lang) for v in sel.tc_R2],
        ("Coût par cas ($)" if fr else "Cost per case ($)"): [num(v, 0, lang) for v in sel.tc_R2_per_case],
        ("Taux d'épargne χ (%)" if fr else "Savings rate χ (%)"): [num(100 * v, 1, lang) for v in sel.savings_rate],
    })
    return df


def t3_headline(hd, lang):
    fr = lang == "fr"
    v = dict(zip(hd.indicator, hd.value))
    rows = [
        ("Fardeau cumulé actualisé (M$ PPA 2021)" if fr else "Cumulative discounted burden (2021 PPP $m)", num(v["burden_ppp2021_million"], 1, lang)),
        ("Équivalent en milliards de FCFA de 2021" if fr else "Equivalent, 2021 CFA franc billion", num(v["burden_fcfa_billion"], 1, lang)),
        ("Équivalent en M$ US au taux de change de marché" if fr else "Equivalent, US$ million at market exchange rate", num(v["burden_usd_market_million"], 1, lang)),
        ("Part du PIB cumulé actualisé" if fr else "Share of cumulative discounted GDP", _pct(v["share_cum_disc_gdp_pct"], 3, lang)),
        ("Fardeau non actualisé (M$)" if fr else "Undiscounted burden ($m)", num(v["undiscounted_burden_million"], 1, lang)),
        ("Perte annuelle moyenne non actualisée (M$)" if fr else "Mean annual undiscounted loss ($m)", num(v["mean_annual_loss_undiscounted"], 1, lang)),
        ("Perte de production en 2023 (M$)" if fr else "Output loss in 2023 ($m)", num(v["loss_2023_million"], 1, lang)),
        ("Perte en 2023, part du PIB de 2023" if fr else "2023 loss, share of 2023 GDP", _pct(v["loss_2023_pct_gdp"], 3, lang)),
        ("Écart de stock de capital en 2023 (M$)" if fr else "Capital-stock gap in 2023 ($m)", num(v["capital_gap_2023_million"], 1, lang)),
        ("Population supplémentaire en 2023 (personnes)" if fr else "Additional population in 2023 (persons)", num(v["extra_population_2023"], 0, lang)),
    ]
    return pd.DataFrame(rows, columns=["Indicateur" if fr else "Indicator", "Valeur" if fr else "Value"])


def t4_shapley(sh, lang):
    t = L[lang]; fr = lang == "fr"
    rows = []
    for c in ("mortality", "morbidity", "treatment"):
        r = [t[c]]
        for s in C.SCENARIOS:
            d = sh[(sh.scenario == s) & (sh.channel == c)].iloc[0]
            r += [num(d.value, 1, lang), _pct(d.share_pct, 1, lang)]
        rows.append(r)
    tot = [t["f2_total"]]
    for s in C.SCENARIOS:
        d = sh[sh.scenario == s].iloc[0]
        tot += [num(d.total, 1, lang), _pct(100, 1, lang)]
    rows.append(tot)
    cols = ["Canal" if fr else "Channel"]
    for s in C.SCENARIOS:
        cols += [f"{t[s]} – M$", f"{t[s]} – %"]
    return pd.DataFrame(rows, columns=cols)


def t5_uncertainty(mc, sh, lang):
    t = L[lang]; fr = lang == "fr"
    rows = []
    for s in C.SCENARIOS:
        d = mc[mc.scenario == s].iloc[0]
        det = sh[sh.scenario == s].total.iloc[0]
        rows.append([t[s], num(det, 1, lang), num(d["median"], 1, lang), num(d["mean"], 1, lang), num(d.sd, 1, lang),
                     f"{num(d.q025, 1, lang)} – {num(d.q975, 1, lang)}",
                     f"{num(d.q025_pct, 3, lang)} – {num(d.q975_pct, 3, lang)}"])
    cols = (["Scénario", "Déterministe", "Médiane", "Moyenne", "Écart-type", "Intervalle 95 % (M$)", "Intervalle 95 % (% PIB)"] if fr
            else ["Scenario", "Deterministic", "Median", "Mean", "SD", "95% interval ($m)", "95% interval (% GDP)"])
    return pd.DataFrame(rows, columns=cols)


def t6_sobol(sb, lang):
    t = L[lang]; fr = lang == "fr"
    d = sb.sort_values("ST", ascending=False)
    return pd.DataFrame({
        "Paramètre" if fr else "Parameter": [t[k] for k in d.parameter],
        "S1": [f"{num(a, 3, lang)} (± {num(b, 3, lang)})" for a, b in zip(d.S1, d.S1_ci95_halfwidth)],
        "ST": [f"{num(a, 3, lang)} (± {num(b, 3, lang)})" for a, b in zip(d.ST, d.ST_ci95_halfwidth)],
    })


def t7_sensitivity(sens, lang):
    t = L[lang]; fr = lang == "fr"
    rows = []
    for _, r in sens.iterrows():
        rows.append([spec_label(lang, r.spec, r.get("chi")), num(r.total, 1, lang), num(r.pct_cum_gdp, 3, lang),
                     num(r.mortality_pct, 1, lang), num(r.morbidity_pct, 1, lang), num(r.treatment_pct, 1, lang)])
    cols = (["Spécification", "Fardeau (M$)", "% PIB cumulé", "Mortalité (%)", "Morbidité (%)", "Traitement (%)"] if fr
            else ["Specification", "Burden ($m)", "% cumulative GDP", "Mortality (%)", "Morbidity (%)", "Treatment (%)"])
    return pd.DataFrame(rows, columns=cols)


def ta1_ehcvm(ev, lang):
    """Appendix table: out-of-pocket spending and the implied cost ratio (EHCVM 2021/22)."""
    fr = lang == "fr"
    v = {r.indicator: r for r in ev.itertuples()}
    ci = lambda k: f"{num(v[k].ci95_low, 2, lang)}–{num(v[k].ci95_high, 2, lang)}"
    rows = [
        ("Dépense directe annuelle, diabète déclaré (FCFA)" if fr else "Annual out-of-pocket spending, reported diabetes (CFA francs)",
         num(v["oop_annual_diabetes_fcfa"].value, 0, lang), "—"),
        ("Dépense directe annuelle, 50–70 ans ne déclarant pas le diabète (FCFA)" if fr else "Annual out-of-pocket spending, aged 50–70 not reporting diabetes (CFA francs)",
         num(v["oop_annual_ref_50_70_fcfa"].value, 0, lang), "—"),
        ("Ratio de dépense" if fr else "Spending ratio",
         num(v["ratio_diabetes_vs_ref"].value, 2, lang), ci("ratio_diabetes_vs_ref")),
        ("Ratio de coût implicite R" if fr else "Implied cost ratio R",
         num(v["R_implied"].value, 2, lang), ci("R_implied")),
    ]
    cols = ["Indicateur", "Valeur", "IC à 95 %"] if fr else ["Indicator", "Value", "95% CI"]
    return pd.DataFrame(rows, columns=cols)


def to_latex(df, caption, label):
    cols = "l" + "r" * (df.shape[1] - 1)
    body = " \\\\\n".join(" & ".join(str(x).replace("%", "\\%").replace("&", "\\&") for x in row) for row in df.values)
    head = " & ".join(str(c).replace("%", "\\%") for c in df.columns)
    return (f"\\begin{{table}}[htbp]\n\\centering\n\\caption{{{caption}}}\n\\label{{{label}}}\n\\small\n"
            f"\\begin{{tabular}}{{{cols}}}\n\\toprule\n{head} \\\\\n\\midrule\n{body} \\\\\n\\bottomrule\n\\end{{tabular}}\n\\end{{table}}\n")


CAPTIONS = {
    "fr": {
        "Table1_parameters": "Paramètres de la spécification centrale et plages d'incertitude",
        "Table2_treatment_costs": "Calibration du coût de traitement du diabète (méthode R = 2), années choisies",
        "Table3_headline": "Fardeau macroéconomique du diabète, scénario central, 2010–2023",
        "Table4_shapley": "Décomposition de Shapley du fardeau selon le scénario épidémiologique (M$ PPA 2021)",
        "Table5_uncertainty": "Distribution simulée du fardeau (Monte-Carlo, 100 000 tirages)",
        "Table6_sobol": "Indices de sensibilité de Sobol (scénario central)",
        "Table7_sensitivity": "Analyses de sensibilité déterministes (scénario central)",
        "TableA1_ehcvm_cost_ratio": "Dépenses de santé et ratio de coût implicite (EHCVM 2021/22)",
    },
    "en": {
        "Table1_parameters": "Central-specification parameters and uncertainty ranges",
        "Table2_treatment_costs": "Calibration of diabetes treatment costs (R = 2 method), selected years",
        "Table3_headline": "Macroeconomic burden of diabetes, central scenario, 2010–2023",
        "Table4_shapley": "Shapley decomposition of the burden by epidemiological scenario (2021 PPP $ million)",
        "Table5_uncertainty": "Simulated distribution of the burden (Monte Carlo, 100,000 draws)",
        "Table6_sobol": "Sobol sensitivity indices (central scenario)",
        "Table7_sensitivity": "Deterministic sensitivity analyses (central scenario)",
        "TableA1_ehcvm_cost_ratio": "Health spending and implied cost ratio (EHCVM 2021/22)",
    },
}


def all_tables(res, lang, outdir):
    outdir.mkdir(parents=True, exist_ok=True)
    tabs = {
        "Table1_parameters": t1_parameters(lang),
        "Table2_treatment_costs": t2_costs(res["treatment_costs"], lang),
        "Table3_headline": t3_headline(res["headline"], lang),
        "Table4_shapley": t4_shapley(res["shapley"], lang),
        "Table5_uncertainty": t5_uncertainty(res["mc_summary"], res["shapley"], lang),
        "Table6_sobol": t6_sobol(res["sobol"], lang),
        "Table7_sensitivity": t7_sensitivity(res["sensitivity"], lang),
    }
    if "ehcvm_validation" in res:
        tabs["TableA1_ehcvm_cost_ratio"] = ta1_ehcvm(res["ehcvm_validation"], lang)
    tex = []
    for name, df in tabs.items():
        df.to_csv(outdir / f"{name}.csv", index=False, encoding="utf-8-sig")
        (outdir / f"{name}.md").write_text(df.to_markdown(index=False), encoding="utf-8")
        tex.append(to_latex(df, CAPTIONS[lang][name], f"tab:{name}"))
    (outdir / "all_tables.tex").write_text("\n".join(tex), encoding="utf-8")
    return tabs
