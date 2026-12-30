%TITLE The Macroeconomic Footprint of Diabetes in Senegal (2010–2023): A Retrospective Assessment and Decomposition of Output Losses
%SUBTITLE L’empreinte macroéconomique du diabète au Sénégal (2010–2023) : estimation rétrospective et décomposition des pertes de production
%AUTHOR LO Serigne Dame
%AFFIL EDJPEG, Cheikh Anta Diop University of Dakar (UCAD), Dakar, Senegal
%EMAIL serignedame2.lo@ucad.edu.sn

# Abstract

The macroeconomic footprint of diabetes remains poorly documented in Senegal. This study estimates diabetes-related output losses from 2010 to 2023 and decomposes them into three channels: premature mortality, morbidity, and the effect of treatment expenditure on capital accumulation. We adapt the EPIC-H model for retrospective analysis by comparing a baseline calibrated to observed GDP and capital stock with a counterfactual that removes the modeled effects of diabetes. We discount cumulative losses at 2% and allocate them across the three channels using the Shapley method. The analysis combines three epidemiological scenarios, 100,000 Monte Carlo draws, a Sobol sensitivity analysis, and deterministic sensitivity tests.

In the central specification, cumulative losses amount to 492.8 million international dollars at 2021 purchasing power parity, equivalent to 0.073% of cumulative GDP discounted at the same rate. Morbidity accounts for 47.0% of simulated losses, followed by premature mortality (30.4%) and the treatment–capital channel (22.6%). In the central epidemiological scenario, the Monte Carlo simulation yields a median of 491.8 million international dollars at 2021 purchasing power parity and a 95% parametric interval of 419.6 to 576.1 million; the Sobol analysis attributes most of the simulated variance to the diabetes cost ratio. Under the baseline conversion assumption, morbidity accounts for the largest share of losses in all three epidemiological scenarios. In the central epidemiological scenario, however, it falls behind premature mortality when the ratio of years lived with disability to years of life lost (YLD/YLL), used to model the link between disability and labor force participation, is multiplied by 0.5. This finding highlights the value of better documenting the relationship between diabetes-related functional limitations and labor force participation in Senegal.

**Keywords:** diabetes; output losses; human capital; EPIC-H; morbidity; premature mortality; Senegal.

**JEL classification:** I15; I18; J24; O55.

# Résumé

L’empreinte macroéconomique du diabète reste peu documentée au Sénégal. Cette étude estime les pertes de production liées à la maladie entre 2010 et 2023 et les répartit entre trois canaux : la mortalité prématurée, la morbidité et l’effet des dépenses de traitement sur l’accumulation du capital. Nous adaptons le modèle EPIC-H à une analyse rétrospective en comparant une trajectoire de référence, calibrée sur le PIB et le stock de capital observés, à un scénario contrefactuel qui neutralise les effets du diabète dans le modèle. Les pertes cumulées sont actualisées à 2 % et réparties entre les trois canaux selon la méthode de Shapley. L’analyse combine trois scénarios épidémiologiques, 100 000 tirages de Monte-Carlo, une analyse de Sobol et des tests de sensibilité déterministes.

Dans la spécification centrale, les pertes cumulées atteignent 492,8 millions de dollars internationaux de 2021, soit 0,073 % du PIB cumulé actualisé au même taux. La morbidité représente 47,0 % des pertes simulées, devant la mortalité prématurée (30,4 %) et le canal traitement-capital (22,6 %). Pour le scénario épidémiologique central, la simulation de Monte-Carlo donne une médiane de 491,8 millions de dollars internationaux de 2021 et un intervalle paramétrique à 95 % de 419,6 à 576,1 millions ; l’analyse de Sobol attribue l’essentiel de la variance simulée au ratio de coût du diabète. Sous l’hypothèse centrale de conversion, la morbidité reste le premier canal dans les trois scénarios épidémiologiques. Dans le scénario épidémiologique central, elle passe toutefois derrière la mortalité prématurée lorsque le rapport entre les années vécues avec incapacité et les années de vie perdues (YLD/YLL), utilisé pour modéliser le lien entre incapacité et participation au marché du travail, est multiplié par 0,5. Ce résultat souligne l’intérêt de mieux documenter, au Sénégal, le lien entre les limitations fonctionnelles associées au diabète et la participation au marché du travail.

**Mots-clés :** diabète ; pertes de production ; capital humain ; EPIC-H ; morbidité ; mortalité prématurée ; Sénégal.

**Classification JEL :** I15 ; I18 ; J24 ; O55.

# 1. Introduction

In Senegal, the 2024 national STEPS survey estimates that 4.2% of adults aged 18–69 years have diabetes (MSAS, 2025). The economic consequences of the disease are not limited to health spending: complications can reduce work capacity, while premature deaths reduce the number of people able to participate in the labor market. The financing of care also raises an investment issue, in a context where out-of-pocket payments remain common and coverage of treatment for chronic diseases remains limited (MSAS and JICA, 2021).

Cost-of-illness studies provide information on medical spending and individual losses, but they do not always show how these effects accumulate at the level of the economy. Dynamic macroeconomic models link changes in effective labor and capital accumulation to aggregate output (Cuddington, 1993; Abegunde and Stanciole, 2006; Bloom et al., 2020). Recent applications to diabetes concern multi-country projections (Chen et al., 2026; Li et al., 2026). In Senegal, the study by Mané et al. (2019) covers six noncommunicable diseases but does not include diabetes. The magnitude of the output losses specifically associated with diabetes in the Senegalese context, and the respective contributions of demographic, health and capital-accumulation mechanisms to these losses, therefore remain to be documented.

In this study, we seek to estimate the output losses that diabetes may have caused in Senegal between 2010 and 2023 and to identify the mechanisms that contributed most to them. To do so, we adapt the EPIC-H model to a retrospective analysis. Rather than projecting a baseline path, we recalibrate it each year to observed GDP and capital stock. We then compare it with a counterfactual scenario that, from 2010 onward, jointly neutralizes the effects of diabetes on mortality, labor market participation and capital accumulation, as represented in the model. This approach makes it possible to examine simulated losses over a historical period, taking the observed economic path as the reference, without claiming to identify an observed causal effect directly.

The simulated losses are allocated among premature mortality, morbidity and the effect of treatment expenditure on capital accumulation in the counterfactual scenario using the Shapley decomposition, so that the result does not depend on the order in which these channels are introduced. In the central specification, we estimate the treatment expenditure attributable to diabetes from current health expenditure in Senegal, the prevalence estimated by the Global Burden of Disease, and the ratio of health spending between people with and without diabetes used by the IDF as a reference value, without transposing foreign unit costs. Finally, we distinguish differences between epidemiological scenarios from uncertainty in the model parameters, in order to establish which assumptions most influence the estimate.

Section 2 situates the study in the literature. Section 3 presents the method, and Section 4 presents the data and calibration. Section 5 presents the results, Section 6 discusses them in light of the literature and the limitations of the analysis, Section 7 examines the policy implications, and Section 8 concludes.

[[FIGURE:Figure0_research_design|Figure 1 – Study design: data, transmission channels and analyses|In the counterfactual path, the three channels are neutralized from 2010 onward; the baseline path exactly reproduces observed GDP and capital.]]

# 2. Theoretical framework and literature review

The economic evaluation of a disease depends on what one seeks to measure. Cost-of-illness studies record medical spending and some indirect losses, while approaches based on the value of a statistical life assign a monetary value to welfare losses. The review by Seuring et al. (2015) shows that cost studies dominate the literature on type 2 diabetes, whereas labor market studies focus almost exclusively on high-income countries. This work informs on spending and individual losses but does not always show how their effects accumulate at the level of the economy. The macroeconomic approach complements it by estimating aggregate output losses, without seeking to measure the total cost of the disease to society.

In the Solow (1956) model, output depends on labor and physical capital, whose accumulation is financed by the share of output that is saved. A disease can therefore weigh on output by reducing the available labor or the resources devoted to investment. Its effect also depends on whom it affects. Mincer (1974) links individual earnings to schooling and experience, while Lucas (1988) introduces human capital into the analysis of growth. A fall in the number of workers can thus have different effects depending on age group and level of human capital. In Senegal, Échevin and Murtin (2009) show that differences in factors of production and in their returns explain about two-thirds of the output gap between the formal and informal sectors, in a dual labor market.

The EPIC framework estimates output losses by comparing a baseline path with a counterfactual path in which the modeled effects of the disease are neutralized. Abegunde and Stanciole (2006) represent mortality and medical spending in this framework, assuming that 10% of this spending is financed from savings in the central scenario, but they take into account neither morbidity nor differences in human capital. In an earlier application to HIV/AIDS, Cuddington (1993) already accounted for the decline in labor efficiency due to morbidity, differences in experience among workers, and the share of medical spending financed from savings. The EPIC-H framework of Bloom et al. (2020) distinguishes the effects of mortality and morbidity on effective labor, adjusting them for human capital. It also assumes that a fraction of avoided treatment expenditure is reinvested. Chen et al. (2018, 2023) set this fraction equal to the savings rate. The contribution of the treatment–capital channel thus depends both on the estimated treatment cost and on the share of avoided spending that the model reallocates to investment.

In Senegal, Mané et al. (2019) study the effects of six noncommunicable diseases over 2015–2035 using an open-economy Solow model. They adopt the ratio of net capital inflows to GDP introduced into the Solow model by Ndiaye et al. (2017) and make it depend on the gap between the net return on capital and the international interest rate. Diseases thus influence this ratio by changing output and the capital stock. Our study does not model the response of capital flows separately: it represents historical capital accumulation through an effective investment rate calibrated to the observed stocks.

For diabetes, Chen et al. (2026) show that accounting for informal care substantially increases the estimated burden. Li et al. (2026) show that disability contributes more to projected output losses than premature mortality. The authors note, however, that the assumed proportional relationship between years lived with disability (YLD) and years of life lost (YLL) may oversimplify the representation of the economic effects of non-fatal complications. Both studies transfer treatment costs observed in the United States (Dieleman et al., 2020) to other countries according to health spending per capita. Li et al. (2026) point out that this method may overestimate costs in health systems where spending is low.

Our study applies the EPIC-H framework to the period 2010–2023 to estimate the output losses associated with diabetes in Senegal. Whereas recent international applications of EPIC-H focus mainly on long-term projections, including for Senegal (Chen et al., 2026), we propose a retrospective estimate based on observed GDP and capital stock. We examine three transmission channels: premature mortality, morbidity and the effect of treatment expenditure on capital accumulation. In the central specification, the treatment costs attributable to diabetes are estimated from current health expenditure in Senegal, the prevalence of diabetes from the Global Burden of Disease, and the health spending ratio used by the IDF as a reference value, without directly transposing foreign unit costs.

# 3. Methodology

## 3.1 Model architecture and counterfactual logic

The study adapts the framework of Bloom et al. (2020), taken up by Chen et al. (2023, 2026), to diabetes. Rather than projecting the baseline path, it calibrates it each year to the GDP and capital stock observed between 2010 and 2023, then simulates the output gaps associated with neutralizing the effects of diabetes represented in the model. Both paths start from the demographic and capital stocks observed in 2010: the model therefore measures the losses that accumulate from that date, as in prospective applications in which the disease is removed at the beginning of the period (Chen et al., 2026).

The parameter ρ ∈ [0, 1] measures the degree of neutralization. The value ρ = 1, used in the central specification, corresponds to full neutralization of the modeled effects. In the analysis of the degree of neutralization, the same value of ρ is applied to all three channels. Intermediate values represent partial neutralization, not an observed fall in prevalence or the effect of an intervention.

## 3.2 Aggregate output and human capital

Output is represented by a constant-returns Cobb-Douglas production function augmented with human capital:

$$ Y_{t} = A_{t} K_{t}^{α} H_{t}^{1−α} (1)

where Y_{t} is real GDP, K_{t} the physical capital stock, H_{t} aggregate effective labor and A_{t} total factor productivity (TFP). The elasticity α = 0.35 is close to the value of 0.33 used by Grossmann et al. (2013) and to the value of 1/3 used by Mané et al. (2019). Chen et al. (2023, 2026) instead use the country-specific capital share from the Penn World Table; for Senegal, it is about 0.50 over 2010–2023. This value is examined in the sensitivity analyses (Table 7): it leaves the total burden almost unchanged but increases the share of the treatment–capital channel. The average human capital of each age and sex group follows a Mincerian function (Chen et al., 2023, equation 5):

$$ h_{t}(a,s) = exp[η_{1} ys_{t}(a,s) + η_{2} X_{t}(a,s) + η_{3} X_{t}(a,s)^{2}] (2)

where ys_{t}(a,s) is mean years of schooling and X_{t}(a,s) = max{age − ys − 5; 0} potential experience. The coefficients η_{1} = 0.091, η_{2} = 0.1301 and η_{3} = −0.0023 are those of Chen et al. (2023), who take them from Psacharopoulos and Patrinos (2018) and Heckman et al. (2006). Observed effective labor aggregates the contributions of each cell:

$$ H_{t} = Σ_{a,s} h_{t}(a,s) · ℓ_{t}(a,s) · N_{t}(a,s) (3)

where N_{t}(a,s) is the population and ℓ_{t}(a,s) the labor force participation rate.

## 3.3 The three transmission channels

### 3.3.1 Premature mortality

The counterfactual population corrects the observed population for mortality attributable to diabetes (Chen et al., 2023, equation 9), with cohort tracking adapted to five-year age classes. For each class, the representative age x_{a} is the midpoint of the class, set at 70 years for the open-ended class aged 65 and over. For each year back k, the function G maps the reconstructed age x_{a} − k to its class:

$$ N̄_{t}(a,s) = N_{t}(a,s) / Π_{k∈K_{t,a}} [1 − ρ σ^{r}_{t−k}(G(x_{a} − k), s)] (4)

where σ^{r} is the mortality rate attributable to diabetes and K_{t,a} = {k ∈ {1, …, t − 2010}: x_{a} − k ≥ 10}. In 2010, this set is empty and the counterfactual population equals the observed population.

### 3.3.2 Morbidity

In the absence of a direct measure of labor losses due to morbidity, the model uses the ratio ξ = YLD/YLL of years lived with disability to years of life lost (Chen et al., 2023, equations 10–12). This ratio measures a health burden, not a productivity loss. Following Chen et al. (2023, 2026) and Li et al. (2026), it serves as an indicator of the intensity of disability relative to mortality. Deaths reduce the size of the population (equation 4); in equation (5), the rate of exit from the labor force due to disability is assumed to equal the attributable mortality rate multiplied by ξ, and this rate is used to adjust labor market participation. This specification measures neither absenteeism nor productivity losses among people who remain employed. The cumulative effect is weighted by the persistence p ∈ (0, 1), related to the mean duration of the disease D by p = 1 − 1/D:

$$ ℓ̄_{t}(a,s) = ℓ_{t}(a,s) / Π_{k∈K_{t,a}} [1 − ρ p^{k−1} σ^{r}_{t−k}(·) ξ_{t−k}(·)] (5)

Counterfactual effective labor is:

$$ H̄_{t} = Σ_{a,s} h_{t}(a,s) · ℓ̄_{t}(a,s) · N̄_{t}(a,s).

The counterfactual participation rate is capped at 0.95, a constraint that is never binding in the central specification.

### 3.3.3 Treatment costs and capital accumulation

The annual treatment cost TC_{t} is obtained by a top-down approach anchored on observed current health expenditure DS_{t}. Following the method of the IDF Diabetes Atlas (Williams et al., 2020; IDF, 2025), a person with diabetes is assumed to incur on average R times the health spending of a person without diabetes. If π_{t} denotes the prevalence of diabetes in the population, total spending is DS_{t} = N c [1 + (R − 1) π_{t}], where c is the spending of a person without diabetes, and the excess cost attributable to diabetes is the share:

$$ TC_{t} = DS_{t} × (R − 1) π_{t} / [1 + (R − 1) π_{t}] (6)

The central specification uses R = 2, the IDF reference value. Prevalence π_{t} is the number of GBD cases divided by the total population: epidemiology thus comes from a single source throughout the model, and no foreign unit cost is transposed. In each epidemiological scenario, TC_{t} is recalculated according to the prevalence of that scenario.

In the counterfactual scenario, a fraction χ_{t} of avoided spending is reallocated to investment (Bloom et al., 2020; Chen et al., 2023, equation 19). Following Chen et al. (2026), χ_{t} equals the gross savings rate in year t (World Bank, NY.GNS.ICTR.ZS). This rate is a macroeconomic approximation of the fraction of freed resources likely to be reallocated to investment, not a direct measure of the share of avoided medical spending actually invested. The amount reinvested is ρ χ_{t} TC_{t}.

## 3.4 Empirical anchoring and calibration

TFP is computed each year as the residual of the production function, which ensures that the path without neutralization exactly reproduces observed GDP, whatever the value of α. Because TFP is recalibrated for each value of α, this parameter does not change the baseline path, but it affects the response of output to counterfactual changes in capital and effective labor:

$$ A_{t} = Y^{obs}_{t} / [(K^{obs}_{t})^{α} (H^{obs}_{t})^{1−α}] (7)

With a depreciation rate δ = 0.05, the effective investment rate is derived from the capital accumulation equation; it does not distinguish between the sources of investment financing. It is computed for t = 2010, …, 2022, so that the observed capital stock in t + 1 is available:

$$ γ^{eff}_{t} = [K^{obs}_{t+1} − (1 − δ) K^{obs}_{t}] / Y^{obs}_{t} (8)

Counterfactual capital starts from its observed 2010 level and evolves according to:

$$ K̄_{t+1} = (1 − δ) K̄_{t} + γ^{eff}_{t} Ȳ_{t} + ρ χ_{t} TC_{t}, with Ȳ_{t} = A_{t} K̄_{t}^{α} H̄_{t}^{1−α} (9)

## 3.5 Burden, decomposition and uncertainty

### 3.5.1 Cumulative discounted burden

$$ B = Σ_{t=2010}^{2023} (Ȳ_{t} − Y^{obs}_{t}) / (1 + r)^{t−2010} (10)

where r = 0.02 is the social discount rate, as in Chen et al. (2023, 2026). The burden is expressed relative to cumulative discounted GDP over the same period.

### 3.5.2 Shapley decomposition

To attribute the burden to the three channels — mortality (M), morbidity (D) and treatment (T) — independently of the order of evaluation, the study uses the Shapley value (Shapley, 1953). For each channel j:

$$ φ_{j} = Σ_{S⊆{M,D,T}∖{j}} [|S|! (2 − |S|)! / 3!] [v(S ∪ {j}) − v(S)] (11)

where v(S) is the burden when only the channels in S are neutralized. Since v(∅) = 0, the contributions sum to the total burden. The same decomposition, applied year by year to undiscounted gaps, gives the annual allocation of losses.

### 3.5.3 Uncertainty and sensitivity protocol

Uncertainty is examined in four steps.

(i) **Epidemiological scenarios.** Three scenarios — low, central and high — use the lower bounds, central estimates and upper bounds of the GBD 95% uncertainty intervals for mortality, YLD, YLL and prevalence. In the absence of joint GBD draws, these bounds are interpreted as scenarios rather than as quantiles of a joint distribution.

(ii) **Monte Carlo simulation.** A simulation of 100,000 draws, common to the three epidemiological scenarios, jointly varies four parameters: α ~ U[0.30; 0.40], δ ~ U[0.03; 0.08], p ~ U[0.85; 0.99] and the cost ratio R ~ Triangular(1.5; 2; 3). The gross savings rate χ_{t} keeps its observed annual series and is not subject to random variation.

(iii) **Global sensitivity analysis.** A Sobol (2001) sensitivity analysis, estimated with the SALib library (Herman and Usher, 2017) using the design of Saltelli et al. (2010), is carried out on the central epidemiological scenario. It uses 16,384 base points and four parameters: α ~ U[0.30; 0.40], δ ~ U[0.03; 0.08], p ~ U[0.85; 0.99] and R ~ U[1.5; 3]. The design without estimation of second-order interactions requires 98,304 model evaluations. It measures the contribution of each of these parameters to the variance of the burden. These indices decompose the variance obtained under these uniform distributions, not that of the Monte Carlo distribution, in which R follows a triangular distribution. The discount rate, a normative choice rather than a source of parametric uncertainty, is excluded from both analyses and is examined separately at rates of 0% and 3%.

TFP and the effective investment rate are recalibrated at each draw, so that gaps are always measured against the same historical path.

(iv) **Additional deterministic analyses.** These examine several specification choices: χ = 0.10, corresponding to the savings rate used by Mané et al. (2019); R = 3; three other methods of computing treatment cost; a value of α from the Penn World Table; the bounds of δ and p; and the human capital assigned to the class aged 65 and over.

Finally, to test the sensitivity of the results to the assumed link between disability and labor market participation, a multiplier of 0.5 or 1.5 is applied to the YLD/YLL ratio in equation (5). All other parameters remain at their central values. For each value, the total burden and the Shapley contributions are recalculated. A multiplier of 1 reproduces the central specification.

# 4. Data and calibration

The panel covers Senegal from 2010 to 2023 and comprises 336 cells, across 12 age classes and both sexes. Population counts come from the World Population Prospects 2024 (United Nations, 2024). The Global Burden of Disease Study 2023 provides data on mortality attributable to diabetes, prevalence, incidence, years lived with disability (YLD) and years of life lost (YLL) (Global Burden of Disease Collaborative Network, 2024). To construct the class aged 65 and over, we add the deaths, YLD and YLL of the 65–69 and 70-and-over groups, then recompute the mortality rate from the deaths and population of the aggregated class.

The series of mean years of schooling by age and sex builds on the values of Barro and Lee (2013) for 2010. For those aged 65 and over, the starting value is the mean of the 65–69, 70–74 and 75-and-over classes, weighted by their population. At subsequent five-year benchmarks, each class takes the schooling of the next-younger class five years earlier, with two exceptions: those aged 15–19 keep their 2010 level, and the class aged 65 and over combines the values of the 60–64 and 65-and-over classes of the previous period, weighted by their population. Schooling of those aged 10–14 is set at five years. Annual values are obtained by linear interpolation; 2025 serves as a computational benchmark for interpolating up to 2023. This construction does not account for differences in mortality or migration by level of education, or for the years of schooling that young people may acquire between the 15–19 and 20–24 classes.

Labor force participation rates by sex and age class come from the National Employment Surveys (Enquêtes nationales sur l’emploi, ENES) published by ILOSTAT for 2015, 2016, 2017, 2019, 2022 and 2023 (International Labour Organization, 2026). The available age classes correspond to those of the model. We interpolate the rates linearly between survey years and apply the 2015 values to 2010–2014. The participation rate of those aged 10–14 is set to zero.

Real GDP (rgdpna), the capital stock (rnna) and total population come from the Penn World Table 11.0 (Feenstra et al., 2015, 2024). Current health expenditure as a percentage of GDP (SH.XPD.CHEX.GD.ZS) and the gross savings rate (NY.GNS.ICTR.ZS) come from the World Bank’s World Development Indicators (World Bank, 2026). Unless otherwise stated, amounts are expressed in millions of constant 2021 international dollars. CFA franc equivalents use the 2021 PPP conversion factor (222.74 CFA francs per international dollar); US dollar equivalents use the market exchange rate of the same year (554.53 CFA francs per dollar).

Table 1 presents the parameters of the central specification and their uncertainty ranges. Morbidity persistence, set at 0.95, corresponds to a mean disease duration of about 20 years, derived from the ratio of prevalence to incidence.

[[TABLE:Table1_parameters|Table 1 – Central specification parameters and uncertainty ranges|The ranges of α, δ, p and R are those of the Monte Carlo and Sobol analyses; R follows a triangular distribution in the Monte Carlo and a uniform distribution in the Sobol analysis. r is examined separately.]]

Table 2 presents the calibration of treatment cost. With a health spending ratio of 2, diabetes accounts for between 3.9% and 4.5% of current health expenditure, depending on the year. The estimated cost rises from 64.0 million in 2010 to 144.0 million in 2023. The implied cost per case ranges from 126 to 189 2021 international dollars over the period. In the model, spending avoided in a given year changes the capital stock only in the following year (equation 9). Treatment expenditure in 2023 therefore does not affect the output losses estimated up to 2023.

[[TABLE:Table2_treatment_costs|Table 2 – Calibration of diabetes treatment cost (R = 2 method), selected years|Amounts in millions of 2021 PPP international dollars, except cost per case, in 2021 PPP international dollars. π: GBD cases divided by total population. The full series is provided in the replication package.]]

For comparison, the IDF estimates diabetes-related spending in Senegal at 159.5 million international dollars in 2024 (IDF, 2025; diamond in Figure 2). The closeness of these amounts gives an order of magnitude but does not validate the estimated cost: the IDF also uses a method based on a spending ratio.

Out-of-pocket payments observed in the 2021/22 Harmonized Survey on Household Living Conditions (EHCVM; ANSD, 2024) provide another point of comparison. The 152 people who reported diabetes as their main health problem in the past month have average out-of-pocket spending 5.64 times that of people aged 50 to 70 who do not report diabetes (95% confidence interval from a cluster bootstrap: 3.79–8.36). If undiagnosed people, estimated by the IDF at 78.7% of cases, spend as much as the comparison group, the implied ratio is 1.99 (1.59–2.57; Table A1). This result is consistent with a ratio of 2 without confirming it. It relies solely on out-of-pocket payments, a small sample and a comparison not standardized by age and sex. The comparison group may also include people whose diabetes was not reported.

[[FIGURE:Figure3_treatment_cost_methods|Figure 2 – Annual diabetes treatment cost by calculation method|Millions of 2021 PPP dollars. The diamond shows the national diabetes-related expenditure published by the IDF for 2024 (international dollars).]]

# 5. Results

## 5.1 Cumulative macroeconomic burden

In the central specification, cumulative output losses between 2010 and 2023 amount to 492.8 million 2021 international dollars after discounting at 2%, or 0.073% of cumulative discounted GDP. Without discounting, they amount to 590.4 million (Table 3).

By construction, the output gap is zero in 2010. It then widens steadily, reaching 90.2 million in 2023, or 0.121% of that year’s GDP (Figure 3). In 2023, the counterfactual population exceeds the observed population by about 16,391 people, and the counterfactual capital stock exceeds the observed stock by 380.6 million.

[[TABLE:Table3_headline|Table 3 – Macroeconomic burden of diabetes, central scenario, 2010–2023|Amounts in millions of 2021 PPP dollars, discounted at 2% unless otherwise stated.]]

[[FIGURE:Figure1_annual_loss_by_channel|Figure 3 – Annual output loss by channel, 2010–2023|Central epidemiological scenario; Shapley decomposition applied to each year’s gap (undiscounted). Amounts in millions of 2021 PPP dollars.]]

## 5.2 Transmission channels

The Shapley decomposition attributes 47.0% of the central burden to morbidity (231.5 million), 30.4% to premature mortality (150.0 million) and 22.6% to the treatment–capital channel (111.3 million) (Table 4). Morbidity is the leading channel in all three epidemiological scenarios; its share rises from 44.4% in the low scenario to 48.4% in the high scenario (Figure 4). The ratio of the morbidity contribution to the mortality contribution ranges from 1.48 to 1.62 depending on the scenario. Between the low and high scenarios, the contribution of the treatment–capital channel rises from 95.1 to 129.2 million 2021 international dollars. It increases less, however, than those of mortality and morbidity, so that its share of the total burden falls from 28.2% to 18.9%. The annual contribution of each of the three channels increases over the period (Figure 3).

[[TABLE:Table4_shapley|Table 4 – Shapley decomposition of the burden by epidemiological scenario|Amounts in millions of 2021 PPP dollars, discounted at 2%. Contributions sum before rounding.]]

[[FIGURE:Figure2_shapley_by_scenario|Figure 4 – Shapley decomposition of the burden by epidemiological scenario|Shares of the cumulative discounted burden; totals in millions of 2021 PPP dollars.]]

When the three channels are neutralized simultaneously to an increasing degree ρ, the burden increases almost proportionally to ρ (Figure S1): half neutralization corresponds to 246.2 million in the central scenario, or 50.0% of the burden under full neutralization. Bloom et al. (2020) show that a first-order approximation makes the labor supply gap almost proportional to the intensity of the shock when mortality and morbidity rates are low; in our model, this near-proportionality is a simulation result that holds despite the capital feedback.

## 5.3 Uncertainty

With central economic parameters, the burden ranges from 337.2 million in the low epidemiological scenario to 683.2 million in the high epidemiological scenario, or 0.050% to 0.101% of cumulative discounted GDP. This range reflects variation across scenarios and is not a probabilistic interval.

The Monte Carlo simulation describes the dispersion of the burden for a given epidemiological scenario (Table 5, Figure 5). In the central scenario, the 100,000 draws yield a median of 491.8 million, a mean of 493.4 million and a 95% parametric interval of 419.6 to 576.1 million (0.062% to 0.085% of cumulative discounted GDP). The median remains very close to the deterministic estimate.

[[TABLE:Table5_uncertainty|Table 5 – Simulated distribution of the burden (Monte Carlo, 100,000 draws)|Amounts in millions of 2021 PPP dollars. Each interval depends on the epidemiological scenario and on the distributions assumed for the parameters.]]

[[FIGURE:Figure4_monte_carlo|Figure 5 – Simulated distribution of the burden by epidemiological scenario|Median, 50% and 95% intervals; the triangle shows the deterministic estimate. Amounts in millions of 2021 PPP dollars.]]

In the Sobol setting, where the four parameters follow uniform distributions (R on [1.5; 3]), most of the variance of the burden is attributable to the cost ratio R (first-order index S1 = 0.767; total index ST = 0.775), followed by morbidity persistence p (S1 = 0.224) (Table 6, Figure 6). The capital elasticity and depreciation contribute very little, because TFP and the investment rate are recalibrated at each draw. The first-order indices sum to 99.2%: interactions account for only about 0.8% of the variance in the parameter space studied.

[[TABLE:Table6_sobol|Table 6 – Sobol sensitivity indices (central scenario)|In parentheses: half-width of the 95% confidence interval (bootstrap). Saltelli design, base 2^{14} = 16,384 points, uniform distributions (R on [1.5; 3]), fixed seed.]]

[[FIGURE:Figure5_sobol|Figure 6 – First-order and total Sobol sensitivity indices|Central epidemiological scenario; error bars: 95% confidence intervals.]]

## 5.4 Sensitivity analyses

The treatment-cost variants substantially change the estimated burden (Table 7 and Figure 7). The treatment–capital channel exceeds morbidity in only one variant: when the cost per case is applied to the number of GBD cases aged 15 and over. The discount rate changes the size of the burden (590.4 million at 0%; 451.5 million at 3%) without substantially changing its allocation. Assigning the human capital of those aged 60–64 to those aged 65 and over raises the burden to 553.3 million and the mortality share to 34.3%.

The total amount and the ranking of the channels also depend on the assumed link between disability and labor market participation. With a multiplier of 0.5 applied to the YLD/YLL ratio, the burden falls to 377.0 million 2021 international dollars. Morbidity then accounts for 30.7% of losses, behind premature mortality (39.8%) but ahead of the treatment–capital channel (29.5%). With a multiplier of 1.5, the burden reaches 608.8 million and the morbidity share rises to 57.1%. This test highlights the sensitivity of the results to the conversion assumption, without validating it empirically.

[[TABLE:Table7_sensitivity|Table 7 – Deterministic sensitivity analyses (central scenario)|Burden in millions of 2021 PPP dollars; % cumulative GDP: share of cumulative GDP discounted at the specification’s rate.]]

[[FIGURE:Figure6_sensitivity|Figure 7 – Deterministic sensitivity analyses (central scenario)|a. Cumulative discounted burden; the vertical line shows the central specification. b. Shapley allocation across channels.]]

# 6. Discussion

## 6.1 Interpretation of the channels

In the central specification, morbidity is the leading channel of output losses, ahead of premature mortality and the simulated treatment–capital channel. It remains in first place in all three epidemiological scenarios when the assumption converting disability into reduced participation is unchanged, but the ranking of the other two channels varies. It does not, however, withstand a weaker conversion: with a multiplier of 0.5 applied to the YLD/YLL ratio, morbidity falls behind premature mortality (Section 5.4). The ranking of the channels therefore depends on an assumption that cannot yet be verified directly with Senegalese data.

The YLD/YLL ratio exceeds 2 between ages 20 and 44 for both sexes in the data used. Participation rates from the ENES nevertheless vary considerably by age and sex, including in this age range. A high YLD/YLL ratio reflects a substantial health burden but does not directly determine the proportion of people who stop working or seeking work. The model translates this burden into an adjustment of the labor force participation rate. It measures neither absenteeism nor productivity losses among people who remain employed. The contribution attributed to morbidity should therefore be interpreted as the result of a modeling assumption about participation, not as a direct measure of the productivity losses associated with functional limitations.

The simulated treatment–capital channel accounts for slightly more than one-fifth of losses in the central specification. Its weight depends on the excess cost of care attributed to diabetes and on the fraction of avoided spending that the model assumes is reinvested. The gross savings rate is used to set this fraction but provides no information on how households or other payers would actually use the freed resources. This assumption is thus a simulated mechanism transmitting health spending to capital accumulation, not a direct measure of the investment crowded out by diabetes. In the Sobol analysis, the cost ratio (R) explains 76.7% of the simulated variance at first order, making it the dominant parameter among the four studied. The multiplier applied to the YLD/YLL ratio is the subject of a separate sensitivity analysis and is not part of this comparison.

The share attributed to premature mortality rises from 30.4% to 34.3% when the model assigns people aged 65 and over the same human capital as people aged 60 to 64. This variation shows that the contribution of mortality also depends on the human capital and effective labor attributed to the people who would have survived in the counterfactual scenario.

## 6.2 Comparison with the literature

In the central specification, the larger contribution of morbidity than of premature mortality is consistent with the finding of Li et al. (2026). The sensitivity analysis nevertheless qualifies the scope of this comparison: this ranking depends on the intensity attributed to the link between disability and labor market participation and is reversed when this conversion is strongly reduced.

The comparison with Chen et al. (2026) also depends on the scope of the health expenditure considered. The share of the treatment–capital channel is 13.3% when only diagnosed cases are included in the cost calculation, compared with 14.0% in their estimate for lower-middle-income countries. It reaches 22.6% in our central specification, which also includes undiagnosed cases. This difference suggests that the scope of the costs attributed to diabetes can substantially change the decomposition of losses. It cannot, however, be interpreted directly as a measure of differences in access to treatment, given possible differences in the definition, coverage and estimation methods of expenditure.

The study extends the work of Mané et al. (2019) on Senegal by examining diabetes specifically over the historical period 2010–2023 and by distinguishing three channels of output losses: premature mortality, morbidity and treatment–capital. The calibration reproduces the observed path of capital but cannot isolate the response of net capital flows in the counterfactual scenario. The results should therefore be interpreted as a retrospective estimate conditional on the model’s assumptions, not as a causal measure of the output that would actually have been produced in the absence of diabetes.

## 6.3 Limitations and avenues for research

Two avenues for empirical improvement emerge from this analysis. The first would be to document, using Senegalese individual-level data, the link between diabetes, functional limitations and labor market participation, distinguishing effects by age and sex. The second would be to better measure diabetes-related health spending by age and diagnostic status, including, where possible, household out-of-pocket payments and spending covered by other payers. The implied ratio of 1.99 from the EHCVM provides a local empirical benchmark but relies solely on household out-of-pocket payments and on an assumption about undiagnosed cases. It therefore cannot directly validate the ratio of 2 used for total health expenditure.

The epidemiological scenarios do not jointly propagate the uncertainty associated with the GBD estimates. In addition, the counterfactual paths start from the stocks observed in 2010. The estimate therefore does not reconstruct the economic effects accumulated before that date and remains conditional on the initial levels used.

Finally, the study estimates output losses, not all the economic costs of diabetes. In particular, it excludes informal care, whose importance in sub-Saharan Africa is emphasized by Chen et al. (2026). Nor does the model represent underemployment or the duality between the formal and informal sectors in Senegal (Échevin and Murtin, 2009). The estimated gaps in effective labor therefore cannot be interpreted as a number of jobs lost.

# 7. Policy implications

The evaluation of early screening, regular follow-up and continuous access to essential medicines should not be limited to deaths averted. It should also examine the extent to which these interventions reduce functional limitations and preserve the ability of people living with diabetes to continue working or to return to work.

How care is financed also matters. When households pay directly for consultations, tests and medicines, diabetes-related spending can weigh on their budgets and increase their exposure to financial risk. Better coverage of this care by health risk protection schemes could help reduce this burden. This relief would not, however, necessarily translate into higher national investment: the model cannot determine how households and other payers would use the freed resources.

Finally, better identifying diabetes-related spending in the national health accounts, by type of care and source of financing, would help monitor the cost of care and better estimate the excess cost attributable to the disease. Additional individual-level data would make it possible to refine this estimate by examining how spending varies by diagnostic status.

# 8. Conclusion

This study estimated the output losses associated with diabetes in Senegal between 2010 and 2023 using the EPIC-H model, calibrated to observed GDP and capital stock. In the central specification, cumulative losses over the period, discounted at 2%, amount to 492.8 million 2021 international dollars, or 0.073% of cumulative GDP discounted at the same rate.

Morbidity is the leading channel of losses in all three epidemiological scenarios under the central assumption for converting the YLD/YLL ratio. This ranking nevertheless depends on that assumption: in the central scenario, morbidity falls behind premature mortality when the ratio used in the conversion is multiplied by 0.5.

The estimate measures a simulated output gap from 2010 onward, not the gain that an intervention would actually achieve. It highlights the value of accounting for preserved work capacity in the economic evaluation of diabetes control policies. Better measurement of diabetes-related health spending in Senegal would help to document the cost ratio, which explains the largest share of the simulated variance among the four parameters studied in the Sobol analysis.

# Declarations

**Data and code availability.** The macroeconomic and epidemiological data are public. The replication package contains the Python code, data and regression tests needed to reproduce the numbers, tables and figures in the article. The EHCVM 2021/22 microdata, distributed by ANSD, are not redistributed. The package provides the code to recompute Table A1 from these microdata, as well as a copy of the results. It is available at https://github.com/losdame/epic-diabetes-senegal.

**Funding.** This research received no specific funding.

**Competing interests.** The author declares no competing interests.

# References

Abegunde, D., & Stanciole, A. (2006). An estimation of the economic impact of chronic noncommunicable diseases in selected countries. World Health Organization, Department of Chronic Diseases and Health Promotion.

ANSD. (2024). Enquête harmonisée sur les conditions de vie des ménages (EHCVM-II) au Sénégal, 2021/2022 : rapport final [Harmonized survey on household living conditions (EHCVM-II) in Senegal, 2021/2022: Final report]. Dakar: Agence nationale de la statistique et de la démographie. Microdata: SEN_2021_EHCVM-2_v01_M.

Barro, R. J., & Lee, J.-W. (2013). A new data set of educational attainment in the world, 1950–2010. Journal of Development Economics, 104, 184–198. https://doi.org/10.1016/j.jdeveco.2012.10.001

Bloom, D. E., Chen, S., Kuhn, M., McGovern, M. E., Oxley, L., & Prettner, K. (2020). The economic burden of chronic diseases: Estimates and projections for China, Japan, and South Korea. The Journal of the Economics of Ageing, 17, 100163. https://doi.org/10.1016/j.jeoa.2018.09.002

Chen, S., Cao, Z., Chen, W., Zhao, J., Jiao, L., Prettner, K., Kuhn, M., Pan, A., Bärnighausen, T. W., & Bloom, D. E. (2026). The global macroeconomic burden of diabetes mellitus. Nature Medicine, 32, 126–138. https://doi.org/10.1038/s41591-025-04027-5

Chen, S., Cao, Z., Prettner, K., Kuhn, M., Yang, J., Jiao, L., Wang, Z., Li, W., Geldsetzer, P., Bärnighausen, T., Bloom, D. E., & Wang, C. (2023). Estimates and projections of the global economic cost of 29 cancers in 204 countries and territories from 2020 to 2050. JAMA Oncology, 9(4), 465–472. https://doi.org/10.1001/jamaoncol.2022.7826

Chen, S., Kuhn, M., Prettner, K., & Bloom, D. E. (2018). The macroeconomic burden of noncommunicable diseases in the United States: Estimates and projections. PLOS ONE, 13(11), e0206702. https://doi.org/10.1371/journal.pone.0206702

Cuddington, J. T. (1993). Modeling the macroeconomic effects of AIDS, with an application to Tanzania. The World Bank Economic Review, 7(2), 173–189. https://doi.org/10.1093/wber/7.2.173

Dieleman, J. L., Cao, J., Chapin, A., et al. (2020). US health care spending by payer and health condition, 1996–2016. JAMA, 323(9), 863–884. https://doi.org/10.1001/jama.2020.0734

Échevin, D., & Murtin, F. (2009). What determines productivity in Senegal? Sectoral disparities and the dual labour market. The Journal of Development Studies, 45(10), 1707–1730. https://doi.org/10.1080/00220380902935881

Feenstra, R. C., Inklaar, R., & Timmer, M. P. (2015). The next generation of the Penn World Table. American Economic Review, 105(10), 3150–3182. https://doi.org/10.1257/aer.20130954

Feenstra, R. C., Inklaar, R., & Timmer, M. P. (2024). Penn World Table, version 11.0. Groningen Growth and Development Centre, University of Groningen. https://www.rug.nl/ggdc/productivity/pwt/

Global Burden of Disease Collaborative Network. (2024). Global Burden of Disease Study 2023 (GBD 2023) Results. Institute for Health Metrics and Evaluation (IHME). https://vizhub.healthdata.org/gbd-results/

Grossmann, V., Steger, T. M., & Trimborn, T. (2013). Dynamically optimal R&D subsidization. Journal of Economic Dynamics and Control, 37(3), 516–534. https://doi.org/10.1016/j.jedc.2012.10.007

Heckman, J. J., Lochner, L. J., & Todd, P. E. (2006). Earnings functions, rates of return and treatment effects: The Mincer equation and beyond. In E. Hanushek & F. Welch (Eds.), Handbook of the Economics of Education (Vol. 1, pp. 307–458). Elsevier. https://doi.org/10.1016/S1574-0692(06)01007-5

Herman, J., & Usher, W. (2017). SALib: An open-source Python library for sensitivity analysis. Journal of Open Source Software, 2(9), 97. https://doi.org/10.21105/joss.00097

International Diabetes Federation. (2025). IDF Diabetes Atlas (11th ed.). International Diabetes Federation. https://diabetesatlas.org

International Labour Organization. (2026). ILOSTAT: Labour force participation rate by sex and age (%), Senegal, National Employment Surveys 2015–2023. https://ilostat.ilo.org

Li, J., Zhang, R., Li, R., Song, Q., Gong, Y., Zhang, C., & Yin, X. (2026). The global economic burden of diabetes for 190 countries 2021–50: A macroeconomic modelling study. Nature Communications, 17, 6743. https://doi.org/10.1038/s41467-026-72694-0

Lucas, R. E. (1988). On the mechanics of economic development. Journal of Monetary Economics, 22(1), 3–42. https://doi.org/10.1016/0304-3932(88)90168-7

Mané, P. Y. B., Diagne, A., & Kpegli, Y. T. (2019). Modeling the macroeconomic effects of disease: Extension and application in the context of Senegal. Economics Bulletin, 39(4), 2904–2912.

Mincer, J. A. (1974). Schooling, experience, and earnings. National Bureau of Economic Research.

Ministère de la Santé et de l’Action sociale (MSAS). (2025, March). Enquête STEPS sur les facteurs de risque des maladies non transmissibles : Sénégal, 2024 [STEPS survey on risk factors for noncommunicable diseases: Senegal, 2024; presentation of results].

Ministère de la Santé et de l’Action sociale (MSAS) & Agence japonaise de coopération internationale (JICA). (2021). Enquête de base sur les maladies non transmissibles : rapport final [Baseline survey on noncommunicable diseases: Final report]. République du Sénégal.

Ndiaye, A. A., Konte, M. A., & Kpegli, Y. T. (2017). The Solow model augmented with the net capital inflows to-GDP-ratio. Economics Bulletin, 37(3), 2020–2029. https://shs.hal.science/halshs-02900597

Psacharopoulos, G., & Patrinos, H. A. (2018). Returns to investment in education: A decennial review of the global literature. Education Economics, 26(5), 445–458. https://doi.org/10.1080/09645292.2018.1484426

Saltelli, A., Annoni, P., Azzini, I., Campolongo, F., Ratto, M., & Tarantola, S. (2010). Variance based sensitivity analysis of model output: Design and estimator for the total sensitivity index. Computer Physics Communications, 181(2), 259–270. https://doi.org/10.1016/j.cpc.2009.09.018

Seuring, T., Archangelidi, O., & Suhrcke, M. (2015). The economic costs of type 2 diabetes: A global systematic review. PharmacoEconomics, 33(8), 811–831. https://doi.org/10.1007/s40273-015-0268-9

Shapley, L. S. (1953). A value for n-person games. In H. W. Kuhn & A. W. Tucker (Eds.), Contributions to the Theory of Games (Vol. 2, pp. 307–317). Princeton University Press.

Sobol, I. M. (2001). Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates. Mathematics and Computers in Simulation, 55(1–3), 271–280. https://doi.org/10.1016/S0378-4754(00)00270-6

Solow, R. M. (1956). A contribution to the theory of economic growth. The Quarterly Journal of Economics, 70(1), 65–94. https://doi.org/10.2307/1884513

United Nations, Department of Economic and Social Affairs, Population Division. (2024). World Population Prospects 2024. https://population.un.org/wpp/

Williams, R., Karuranga, S., Malanda, B., Saeedi, P., Basit, A., Besançon, S., Bommer, C., Esteghamati, A., Ogurtsova, K., Zhang, P., & Colagiuri, S. (2020). Global and regional estimates and projections of diabetes-related health expenditure: Results from the International Diabetes Federation Diabetes Atlas, 9th edition. Diabetes Research and Clinical Practice, 162, 108072. https://doi.org/10.1016/j.diabres.2020.108072

World Bank. (2026). World Development Indicators: Current health expenditure (% of GDP) [SH.XPD.CHEX.GD.ZS]; Gross savings (% of GDP) [NY.GNS.ICTR.ZS] [Data set]. DataBank, last updated 16 December 2026; accessed 30 December 2026. https://databank.worldbank.org/source/world-development-indicators

# Appendix

[[TABLE:TableA1_ehcvm_cost_ratio|Table A1 – Health spending and implied cost ratio (EHCVM 2021/22)|Values weighted by household weights. Annual out-of-pocket spending = 4 × (consultations, tests and medicines over the past three months, questions 3.13–3.18) + last hospitalization (3.24) + health-related transport (3.24b) over the past twelve months. Reported diabetes: main health problem in the past thirty days (n = 152). Spending ratio = mean spending of people reporting diabetes / mean spending of people aged 50–70 not reporting it (a group that may include people with unreported diabetes), not standardized by age and sex. R = d × ratio + (1 − d), with d = 0.213 the diagnosed share (IDF, 2025), assuming that undiagnosed people spend like this group. Intervals: 2.5th and 97.5th percentiles of a cluster bootstrap (2,000 replications); the interval for R is conditional on d = 0.213 and reflects only the sampling uncertainty of the spending ratio.]]

[[FIGURE:FigureS1_rho_profile|Figure S1 – Cumulative discounted burden by degree of neutralization ρ|The three channels are neutralized simultaneously to the same degree ρ; central economic parameters. Millions of 2021 PPP dollars.]]
