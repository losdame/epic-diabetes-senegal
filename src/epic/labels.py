"""Bilingual labels (fr / en) for figures and tables."""

L = {
    "fr": {
        "mortality": "Mortalité prématurée", "morbidity": "Morbidité", "treatment": "Traitement-capital",
        "low": "Bas", "central": "Central", "high": "Haut",
        "year": "Année",
        "unit_m": "millions de dollars internationaux (PPA) de 2021",
        "unit_m_short": "M$ PPA 2021",
        "f1_title": "Perte annuelle de production par canal, 2010–2023",
        "f1_y": "Perte de production (M$ PPA 2021, non actualisée)",
        "f1_note": "Scénario épidémiologique central ; décomposition de Shapley année par année.",
        "f2_title": "Décomposition de Shapley du fardeau selon le scénario épidémiologique",
        "f2_x": "Part du fardeau cumulé actualisé (%)",
        "f2_total": "Total",
        "f3_title": "Coût annuel de traitement du diabète selon la méthode de calcul",
        "f3_y": "Coût de traitement (M$ PPA 2021)",
        "tc_R2": "R = 2 (spécification centrale)", "tc_R3": "R = 3", "tc_diagnosed": "Cas diagnostiqués seulement",
        "tc_idf_counts": "Effectifs IDF", "tc_per_case_original": "Coût par cas × cas GBD (15 ans et +)",
        "idf_point": "IDF 2024 (159,5 M ID)",
        "f4_title": "Distribution simulée du fardeau (Monte-Carlo, 100 000 tirages)",
        "f4_x": "Fardeau cumulé actualisé (M$ PPA 2021)",
        "f4_legend_med": "Médiane", "f4_legend_50": "Intervalle 50 %", "f4_legend_95": "Intervalle 95 %",
        "f4_legend_det": "Estimation déterministe",
        "f5_title": "Indices de sensibilité de Sobol",
        "f5_x": "Indice de sensibilité", "S1": "Premier ordre (S1)", "ST": "Total (ST)",
        "alpha": "α (élasticité du capital)", "delta": "δ (dépréciation)", "p": "p (persistance de la morbidité)",
        "R": "R (ratio de coût du diabète)",
        "f6_title": "Analyses de sensibilité (scénario central)",
        "f6_a": "a. Fardeau actualisé (M$ PPA 2021)", "f6_b": "b. Répartition entre canaux (%)",
        "fs1_title": "Fardeau selon le degré de neutralisation ρ",
        "fs1_x": "Degré de neutralisation ρ", "fs1_y": "Fardeau cumulé actualisé (M$ PPA 2021)",
        "source": "Source : calculs des auteurs (modèle EPIC-H rétrospectif).",
        "dec": ",",
        "specs": {
            "central": "Spécification centrale", "chi_mane": "χ = 0,10 (Mané et al., 2019)", "R3": "R = 3",
            "cost_diagnosed": "Coûts : cas diagnostiqués", "cost_idf_counts": "Coûts : effectifs IDF",
            "cost_per_case": "Coût par cas × cas GBD (15 ans et +)", "alpha_030": "α = 0,30", "alpha_040": "α = 0,40",
            "alpha_pwt": "α = 0,50 (PWT)", "delta_003": "δ = 0,03", "delta_008": "δ = 0,08",
            "p_085": "p = 0,85", "p_099": "p = 0,99",
            "xi_050": "Multiplicateur YLD/YLL : 0,5", "xi_150": "Multiplicateur YLD/YLL : 1,5", "r_0": "r = 0 %", "r_3": "r = 3 %",
            "h65_equal_h6064": "h(65+) = h(60–64)",
        },
    },
    "en": {
        "mortality": "Premature mortality", "morbidity": "Morbidity", "treatment": "Treatment–capital",
        "low": "Low", "central": "Central", "high": "High",
        "year": "Year",
        "unit_m": "millions of 2021 international (PPP) dollars",
        "unit_m_short": "2021 PPP $ million",
        "f1_title": "Annual output loss by channel, 2010–2023",
        "f1_y": "Output loss (2021 PPP $ million, undiscounted)",
        "f1_note": "Central epidemiological scenario; year-by-year Shapley decomposition.",
        "f2_title": "Shapley decomposition of the burden by epidemiological scenario",
        "f2_x": "Share of cumulative discounted burden (%)",
        "f2_total": "Total",
        "f3_title": "Annual diabetes treatment cost by costing method",
        "f3_y": "Treatment cost (2021 PPP $ million)",
        "tc_R2": "R = 2 (central specification)", "tc_R3": "R = 3", "tc_diagnosed": "Diagnosed cases only",
        "tc_idf_counts": "IDF case counts", "tc_per_case_original": "Cost per case × GBD cases (15+)",
        "idf_point": "IDF 2024 (ID 159.5 million)",
        "f4_title": "Simulated distribution of the burden (Monte Carlo, 100,000 draws)",
        "f4_x": "Cumulative discounted burden (2021 PPP $ million)",
        "f4_legend_med": "Median", "f4_legend_50": "50% interval", "f4_legend_95": "95% interval",
        "f4_legend_det": "Deterministic estimate",
        "f5_title": "Sobol sensitivity indices",
        "f5_x": "Sensitivity index", "S1": "First order (S1)", "ST": "Total (ST)",
        "alpha": "α (capital elasticity)", "delta": "δ (depreciation)", "p": "p (morbidity persistence)",
        "R": "R (diabetes cost ratio)",
        "f6_title": "Sensitivity analyses (central scenario)",
        "f6_a": "a. Discounted burden (2021 PPP $ million)", "f6_b": "b. Channel shares (%)",
        "fs1_title": "Burden by degree of neutralization ρ",
        "fs1_x": "Degree of neutralization ρ", "fs1_y": "Cumulative discounted burden (2021 PPP $ million)",
        "source": "Source: authors' calculations (retrospective EPIC-H model).",
        "dec": ".",
        "specs": {
            "central": "Central specification", "chi_mane": "χ = 0.10 (Mané et al., 2019)", "R3": "R = 3",
            "cost_diagnosed": "Costs: diagnosed cases", "cost_idf_counts": "Costs: IDF case counts",
            "cost_per_case": "Cost per case × GBD cases (15+)", "alpha_030": "α = 0.30", "alpha_040": "α = 0.40",
            "alpha_pwt": "α = 0.50 (PWT)", "delta_003": "δ = 0.03", "delta_008": "δ = 0.08",
            "p_085": "p = 0.85", "p_099": "p = 0.99",
            "xi_050": "YLD/YLL multiplier: 0.5", "xi_150": "YLD/YLL multiplier: 1.5", "r_0": "r = 0%", "r_3": "r = 3%",
            "h65_equal_h6064": "h(65+) = h(60–64)",
        },
    },
}


def spec_label(lang, spec, chi=None):
    """Label of a sensitivity specification; EHCVM chi labels carry their estimated value."""
    lab = L[lang]["specs"][spec]
    return lab.format(v=num(chi, 2, lang)) if "{v}" in lab else lab


def num(x, nd=1, lang="en"):
    s = f"{x:,.{nd}f}"
    if lang == "fr":
        s = s.replace(",", "\u202f").replace(".", ",")
    return s
