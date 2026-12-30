%TITLE L’empreinte macroéconomique du diabète au Sénégal (2010–2023) : estimation rétrospective et décomposition des pertes de production
%SUBTITLE The Macroeconomic Footprint of Diabetes in Senegal (2010–2023): A Retrospective Assessment and Decomposition of Output Losses
%AUTHOR LO Serigne Dame
%AFFIL EDJPEG, Université Cheikh Anta Diop de Dakar (UCAD)
%EMAIL serignedame2.lo@ucad.edu.sn

# Résumé

L’empreinte macroéconomique du diabète reste peu documentée au Sénégal. Cette étude estime les pertes de production liées à la maladie entre 2010 et 2023 et les répartit entre trois canaux : la mortalité prématurée, la morbidité et l’effet des dépenses de traitement sur l’accumulation du capital. Nous adaptons le modèle EPIC-H à une analyse rétrospective en comparant une trajectoire de référence, calibrée sur le PIB et le stock de capital observés, à un scénario contrefactuel qui neutralise les effets du diabète dans le modèle. Les pertes cumulées sont actualisées à 2 % et réparties entre les trois canaux selon la méthode de Shapley. L’analyse combine trois scénarios épidémiologiques, 100 000 tirages de Monte-Carlo, une analyse de Sobol et des tests de sensibilité déterministes.

Dans la spécification centrale, les pertes cumulées atteignent 492,8 millions de dollars internationaux de 2021, soit 0,073 % du PIB cumulé actualisé au même taux. La morbidité représente 47,0 % des pertes simulées, devant la mortalité prématurée (30,4 %) et le canal traitement-capital (22,6 %). Pour le scénario épidémiologique central, la simulation de Monte-Carlo donne une médiane de 491,8 millions de dollars internationaux de 2021 et un intervalle paramétrique à 95 % de 419,6 à 576,1 millions ; l’analyse de Sobol attribue l’essentiel de la variance simulée au ratio de coût du diabète. Sous l’hypothèse centrale de conversion, la morbidité reste le premier canal dans les trois scénarios épidémiologiques. Dans le scénario épidémiologique central, elle passe toutefois derrière la mortalité prématurée lorsque le rapport entre les années vécues avec incapacité et les années de vie perdues (YLD/YLL), utilisé pour modéliser le lien entre incapacité et participation au marché du travail, est multiplié par 0,5. Ce résultat souligne l’intérêt de mieux documenter, au Sénégal, le lien entre les limitations fonctionnelles associées au diabète et la participation au marché du travail.

**Mots-clés :** diabète ; pertes de production ; capital humain ; EPIC-H ; morbidité ; mortalité prématurée ; Sénégal.

**Classification JEL :** I15 ; I18 ; J24 ; O55.

# Abstract

The macroeconomic footprint of diabetes remains poorly documented in Senegal. This study estimates diabetes-related output losses from 2010 to 2023 and decomposes them into three channels: premature mortality, morbidity, and the effect of treatment expenditure on capital accumulation. We adapt the EPIC-H model for retrospective analysis by comparing a baseline calibrated to observed GDP and capital stock with a counterfactual that removes the modeled effects of diabetes. We discount cumulative losses at 2% and allocate them across the three channels using the Shapley method. The analysis combines three epidemiological scenarios, 100,000 Monte Carlo draws, a Sobol sensitivity analysis, and deterministic sensitivity tests.

In the central specification, cumulative losses amount to 492.8 million international dollars at 2021 purchasing power parity, equivalent to 0.073% of cumulative GDP discounted at the same rate. Morbidity accounts for 47.0% of simulated losses, followed by premature mortality (30.4%) and the treatment–capital channel (22.6%). In the central epidemiological scenario, the Monte Carlo simulation yields a median of 491.8 million international dollars at 2021 purchasing power parity and a 95% parametric interval of 419.6 to 576.1 million; the Sobol analysis attributes most of the simulated variance to the diabetes cost ratio. Under the baseline conversion assumption, morbidity accounts for the largest share of losses in all three epidemiological scenarios. In the central epidemiological scenario, however, it falls behind premature mortality when the ratio of years lived with disability to years of life lost (YLD/YLL), used to model the link between disability and labor force participation, is multiplied by 0.5. This finding highlights the value of better documenting the relationship between diabetes-related functional limitations and labor force participation in Senegal.

**Keywords:** diabetes; output losses; human capital; EPIC-H; morbidity; premature mortality; Senegal.

**JEL classification:** I15; I18; J24; O55.

# 1. Introduction

Au Sénégal, l’enquête nationale STEPS de 2024 estime que 4,2 % des adultes âgés de 18 à 69 ans sont atteints de diabète (MSAS, 2025). Les conséquences économiques de la maladie ne se limitent pas aux dépenses de santé : les complications peuvent réduire la capacité de travail, tandis que les décès prématurés diminuent le nombre de personnes susceptibles de participer au marché du travail. Le financement des soins soulève aussi une question d’investissement, dans un contexte où les paiements directs restent fréquents et où la couverture des traitements des maladies chroniques demeure limitée (MSAS et JICA, 2021).

Les études de coût de la maladie renseignent sur les dépenses médicales et les pertes individuelles, mais elles ne montrent pas toujours comment ces effets se cumulent à l’échelle de l’économie. Les modèles macroéconomiques dynamiques relient les variations du travail effectif et de l’accumulation du capital à la production agrégée (Cuddington, 1993 ; Abegunde et Stanciole, 2006 ; Bloom et al., 2020). Les applications récentes au diabète portent sur des projections couvrant plusieurs pays (Chen et al., 2026 ; Li et al., 2026). Au Sénégal, l’étude de Mané et al. (2019) porte sur six maladies non transmissibles, mais n’inclut pas le diabète. Il reste ainsi à documenter, dans le contexte sénégalais, l’ampleur des pertes de production spécifiquement associées au diabète et la contribution respective des mécanismes démographiques, sanitaires et d’accumulation du capital à ces pertes.

Dans cette étude, nous cherchons à estimer les pertes de production que le diabète a pu entraîner au Sénégal entre 2010 et 2023, ainsi qu’à identifier les mécanismes qui y ont le plus contribué. Pour ce faire, nous adaptons le modèle EPIC-H à une analyse rétrospective. Plutôt que de projeter une trajectoire de référence, nous la recalibrons chaque année sur le PIB et le stock de capital observés. Nous la comparons ensuite à un scénario contrefactuel qui, à partir de 2010, neutralise conjointement les effets du diabète sur la mortalité, la participation au marché du travail et l’accumulation du capital, tels que représentés dans le modèle. Cette démarche permet d’examiner les pertes simulées sur une période historique en prenant la trajectoire économique observée comme référence, sans prétendre identifier directement un effet causal observé.

Les pertes simulées sont réparties entre la mortalité prématurée, la morbidité et l’effet des dépenses de traitement sur l’accumulation du capital dans le scénario contrefactuel à l’aide de la décomposition de Shapley, afin que le résultat ne dépende pas de l’ordre d’introduction de ces canaux. Dans la spécification centrale, nous estimons les dépenses de traitement attribuables au diabète à partir des dépenses courantes de santé au Sénégal, de la prévalence estimée par le Global Burden of Disease et du ratio de dépenses de santé entre personnes atteintes de diabète et personnes non diabétiques, retenu par l’IDF comme valeur de référence, sans transposer de coûts unitaires étrangers. Nous distinguons enfin les écarts entre scénarios épidémiologiques de l’incertitude liée aux paramètres du modèle, afin d’établir quelles hypothèses influencent le plus l’estimation.

La section 2 situe l’étude dans la littérature. La section 3 présente la méthode, et la section 4 présente les données et le calibrage. La section 5 présente les résultats, la section 6 les discute au regard de la littérature et des limites de l’analyse, la section 7 examine les implications pour les politiques publiques et la section 8 conclut.

[[FIGURE:Figure0_research_design|Figure 1 – Schéma de l’étude : données, canaux de transmission et analyses|Dans la trajectoire contrefactuelle, les trois canaux sont neutralisés à partir de 2010 ; la trajectoire de référence reproduit exactement le PIB et le capital observés.]]

# 2. Cadre théorique et revue de littérature

L’évaluation économique d’une maladie dépend de ce que l’on cherche à mesurer. Les études de coût de la maladie recensent les dépenses médicales et certaines pertes indirectes, tandis que les approches fondées sur la valeur statistique de la vie attribuent une valeur monétaire aux pertes de bien-être. La revue de Seuring et al. (2015) montre que les études de coût dominent la littérature sur le diabète de type 2, alors que les études sur le marché du travail portent presque exclusivement sur les pays à revenu élevé. Ces travaux renseignent sur les dépenses et les pertes individuelles, mais ne montrent pas toujours comment leurs effets se cumulent à l’échelle de l’économie. L’approche macroéconomique les complète en estimant les pertes de production agrégée, sans chercher à mesurer le coût total de la maladie pour la société.

Dans le modèle de Solow (1956), la production dépend du travail et du capital physique, dont l’accumulation est financée par une partie de la production épargnée. Une maladie peut donc peser sur la production en réduisant le travail disponible ou les ressources consacrées à l’investissement. Son effet dépend aussi des personnes qu’elle touche. Mincer (1974) relie les gains individuels à la scolarité et à l’expérience, tandis que Lucas (1988) introduit le capital humain dans l’analyse de la croissance. Une diminution du nombre de travailleurs peut ainsi avoir des effets différents selon les groupes d’âge et leur niveau de capital humain. Au Sénégal, Échevin et Murtin (2009) montrent que les écarts de facteurs de production et de leurs rendements expliquent environ deux tiers de l’écart de production entre les secteurs formel et informel, sur un marché du travail dual.

Le cadre EPIC estime les pertes de production en comparant une trajectoire de référence à une trajectoire contrefactuelle où les effets modélisés de la maladie sont neutralisés. Abegunde et Stanciole (2006) y représentent la mortalité et les dépenses médicales, en supposant que 10 % de ces dépenses sont financées par l’épargne dans le scénario central, mais ne prennent en compte ni la morbidité ni les différences de capital humain. Dans une application antérieure au VIH/sida, Cuddington (1993) tenait déjà compte de la baisse de l’efficacité du travail liée à la morbidité, des différences d’expérience entre les travailleurs et de la part des dépenses médicales financée par l’épargne. Le cadre EPIC-H de Bloom et al. (2020) distingue les effets de la mortalité et de la morbidité sur le travail effectif, en les ajustant par le capital humain. Il suppose également qu’une fraction des dépenses de traitement évitées est réinvestie. Chen et al. (2018, 2023) fixent cette fraction au taux d’épargne. La contribution du canal traitement-capital dépend ainsi à la fois du coût de traitement estimé et de la part des dépenses évitées que le modèle réaffecte à l’investissement.

Au Sénégal, Mané et al. (2019) étudient les effets de six maladies non transmissibles sur la période 2015–2035 à l’aide d’un modèle de Solow en économie ouverte. Ils reprennent le ratio des entrées nettes de capitaux au PIB introduit dans le modèle de Solow par Ndiaye et al. (2017) et le font dépendre de l’écart entre le rendement net du capital et le taux d’intérêt international. Les maladies influencent ainsi ce ratio en modifiant la production et le stock de capital. Notre étude ne modélise pas séparément la réponse des flux de capitaux : elle représente l’accumulation historique du capital par un taux effectif d’investissement calibré sur les stocks observés.

Pour le diabète, Chen et al. (2026) montrent que prendre en compte les soins informels augmente sensiblement le fardeau estimé. Li et al. (2026) montrent que l’incapacité contribue davantage aux pertes de production projetées que la mortalité prématurée. Les auteurs soulignent toutefois que la relation proportionnelle supposée entre les années vécues avec incapacité (YLD) et les années de vie perdues (YLL) peut simplifier à l’excès la représentation des effets économiques des complications non mortelles. Les deux études transposent des coûts de traitement observés aux États-Unis (Dieleman et al., 2020) aux autres pays en fonction de la dépense de santé par habitant. Li et al. (2026) signalent que cette méthode peut surestimer les coûts dans les systèmes de santé où les dépenses sont faibles.

Notre étude applique le cadre EPIC-H sur la période 2010–2023 pour estimer les pertes de production associées au diabète au Sénégal. Alors que les applications internationales récentes d’EPIC-H portent principalement sur des projections à long terme, y compris pour le Sénégal (Chen et al., 2026), nous proposons une estimation rétrospective fondée sur le PIB et le stock de capital observés. Nous examinons trois canaux de transmission : la mortalité prématurée, la morbidité et l’effet des dépenses de traitement sur l’accumulation du capital. Dans la spécification centrale, les coûts de traitement attribuables au diabète sont estimés à partir des dépenses courantes de santé au Sénégal, de la prévalence du diabète issue du Global Burden of Disease et du ratio de dépenses de santé utilisé par l’IDF comme valeur de référence, sans transposer directement de coûts unitaires étrangers.

# 3. Méthodologie

## 3.1 Architecture du modèle et logique contrefactuelle

L’étude adapte le cadre de Bloom et al. (2020), repris par Chen et al. (2023, 2026), au diabète. Plutôt que de projeter la trajectoire de référence, elle la calibre chaque année sur le PIB et le stock de capital observés entre 2010 et 2023, puis simule les écarts de production associés à la neutralisation des effets du diabète représentés dans le modèle. Les deux trajectoires partent des stocks démographiques et de capital observés en 2010 : le modèle mesure donc les pertes qui s’accumulent à partir de cette date, comme dans les applications prospectives où la maladie est supprimée au début de la période (Chen et al., 2026).

Le paramètre ρ ∈ [0, 1] mesure le degré de neutralisation. La valeur ρ = 1, retenue dans la spécification centrale, correspond à la neutralisation complète des effets modélisés. Dans l’analyse du degré de neutralisation, on applique la même valeur de ρ aux trois canaux. Les valeurs intermédiaires représentent une neutralisation partielle, et non une baisse observée de la prévalence ou l’effet d’une intervention.

## 3.2 Production agrégée et capital humain

La production est représentée par une fonction Cobb-Douglas à rendements constants augmentée du capital humain :

$$ Y_{t} = A_{t} K_{t}^{α} H_{t}^{1−α} (1)

où Y_{t} est le PIB réel, K_{t} le stock de capital physique, H_{t} le travail effectif agrégé et A_{t} la productivité globale des facteurs (PGF). L’élasticité α = 0,35 est proche de la valeur de 0,33 retenue par Grossmann et al. (2013) et de la valeur 1/3 de Mané et al. (2019). Chen et al. (2023, 2026) utilisent plutôt la part du capital propre à chaque pays, tirée de la Penn World Table ; pour le Sénégal, elle est d’environ 0,50 sur 2010–2023. Cette valeur est examinée dans les analyses de sensibilité (tableau 7) : elle laisse le fardeau total presque inchangé, mais accroît la part du canal traitement-capital. Le capital humain moyen de chaque groupe d’âge et de sexe suit une fonction mincérienne (Chen et al., 2023, équation 5) :

$$ h_{t}(a,s) = exp[η_{1} ys_{t}(a,s) + η_{2} X_{t}(a,s) + η_{3} X_{t}(a,s)^{2}] (2)

où ys_{t}(a,s) est le nombre moyen d’années de scolarité et X_{t}(a,s) = max{âge − ys − 5 ; 0} l’expérience potentielle. Les coefficients η_{1} = 0,091, η_{2} = 0,1301 et η_{3} = −0,0023 sont ceux de Chen et al. (2023), qui les tirent de Psacharopoulos et Patrinos (2018) et de Heckman et al. (2006). Le travail effectif observé agrège les contributions de chaque cellule :

$$ H_{t} = Σ_{a,s} h_{t}(a,s) · ℓ_{t}(a,s) · N_{t}(a,s) (3)

où N_{t}(a,s) est la population et ℓ_{t}(a,s) le taux de participation au marché du travail.

## 3.3 Les trois canaux de transmission

### 3.3.1 Mortalité prématurée

La population contrefactuelle corrige la population observée de la mortalité attribuable au diabète (Chen et al., 2023, équation 9), avec un suivi des cohortes adapté aux classes quinquennales. Pour chaque classe, l’âge représentatif x_{a} est le milieu de la classe, fixé à 70 ans pour la classe ouverte des 65 ans et plus. Pour chaque année de recul k, la fonction G rattache l’âge reconstitué x_{a} − k à sa classe :

$$ N̄_{t}(a,s) = N_{t}(a,s) / Π_{k∈K_{t,a}} [1 − ρ σ^{r}_{t−k}(G(x_{a} − k), s)] (4)

où σ^{r} est le taux de mortalité attribuable au diabète et K_{t,a} = {k ∈ {1, …, t − 2010} : x_{a} − k ≥ 10}. En 2010, cet ensemble est vide et la population contrefactuelle est égale à la population observée.

### 3.3.2 Morbidité

En l’absence de mesure directe des pertes de travail liées à la morbidité, le modèle utilise le rapport ξ = YLD/YLL entre les années vécues avec incapacité et les années de vie perdues (Chen et al., 2023, équations 10–12). Ce rapport mesure une charge sanitaire, et non une perte de productivité. À la suite de Chen et al. (2023, 2026) et de Li et al. (2026), il sert d’indicateur de l’intensité de l’incapacité par rapport à la mortalité. Les décès réduisent l’effectif de la population (équation 4) ; dans l’équation (5), le taux de sortie de la population active dû à l’incapacité est supposé égal au taux de mortalité attribuable multiplié par ξ, et ce taux sert à ajuster la participation au marché du travail. Cette spécification ne mesure ni l’absentéisme ni les baisses de productivité chez les personnes qui restent en emploi. L’effet cumulé est pondéré par la persistance p ∈ (0, 1), liée à la durée moyenne de la maladie D par p = 1 − 1/D :

$$ ℓ̄_{t}(a,s) = ℓ_{t}(a,s) / Π_{k∈K_{t,a}} [1 − ρ p^{k−1} σ^{r}_{t−k}(·) ξ_{t−k}(·)] (5)

Le travail effectif contrefactuel est :

$$ H̄_{t} = Σ_{a,s} h_{t}(a,s) · ℓ̄_{t}(a,s) · N̄_{t}(a,s).

Le taux de participation contrefactuel est plafonné à 0,95, contrainte qui n’est jamais active dans la spécification centrale.

### 3.3.3 Coûts de traitement et accumulation du capital

Le coût annuel de traitement TC_{t} est obtenu par une approche descendante, ancrée sur la dépense courante de santé DS_{t} observée. Selon la méthode de l’IDF Diabetes Atlas (Williams et al., 2020 ; IDF, 2025), on suppose qu’une personne diabétique engage en moyenne R fois la dépense de santé d’une personne sans diabète. Si π_{t} désigne la prévalence du diabète dans la population, la dépense totale vaut DS_{t} = N c [1 + (R − 1) π_{t}], où c est la dépense d’une personne sans diabète, et le surcoût attribuable au diabète en représente la part :

$$ TC_{t} = DS_{t} × (R − 1) π_{t} / [1 + (R − 1) π_{t}] (6)

La spécification centrale retient R = 2, valeur de référence de l’IDF. La prévalence π_{t} est le nombre de cas du GBD rapporté à la population totale : l’épidémiologie provient ainsi d’une source unique dans l’ensemble du modèle, et aucun coût unitaire étranger n’est transposé. Dans chaque scénario épidémiologique, TC_{t} est recalculé en fonction de la prévalence de ce scénario.

Dans le scénario contrefactuel, une fraction χ_{t} des dépenses évitées est réaffectée à l’investissement (Bloom et al., 2020 ; Chen et al., 2023, équation 19). Selon Chen et al. (2026), χ_{t} correspond au taux d’épargne brute de l’année t (Banque mondiale, NY.GNS.ICTR.ZS). Ce taux constitue une approximation macroéconomique de la fraction des ressources libérées susceptible d’être réaffectée à l’investissement, et non une mesure directe de la part des dépenses médicales évitées effectivement investie. Le montant réinvesti vaut ρ χ_{t} TC_{t}.

## 3.4 Ancrage empirique et calibrage

La PGF est calculée chaque année comme le résidu de la fonction de production, ce qui garantit que la trajectoire sans neutralisation reproduit exactement le PIB observé, quelle que soit la valeur de α. Comme la PGF est recalibrée pour chaque valeur de α, ce paramètre ne modifie pas la trajectoire de référence, mais il influe sur la réponse de la production aux variations contrefactuelles du capital et du travail effectif :

$$ A_{t} = Y^{obs}_{t} / [(K^{obs}_{t})^{α} (H^{obs}_{t})^{1−α}] (7)

Avec un taux de dépréciation δ = 0,05, le taux effectif d’investissement est déduit de la loi d’accumulation du capital ; il ne distingue pas les sources de financement de l’investissement. Il est calculé pour t = 2010, …, 2022, afin de disposer du stock de capital observé en t + 1 :

$$ γ^{eff}_{t} = [K^{obs}_{t+1} − (1 − δ) K^{obs}_{t}] / Y^{obs}_{t} (8)

Le capital contrefactuel part du niveau observé en 2010 et évolue selon :

$$ K̄_{t+1} = (1 − δ) K̄_{t} + γ^{eff}_{t} Ȳ_{t} + ρ χ_{t} TC_{t}, avec Ȳ_{t} = A_{t} K̄_{t}^{α} H̄_{t}^{1−α} (9)

## 3.5 Fardeau, décomposition et incertitude

### 3.5.1 Fardeau cumulé actualisé

$$ B = Σ_{t=2010}^{2023} (Ȳ_{t} − Y^{obs}_{t}) / (1 + r)^{t−2010} (10)

où r = 0,02 est le taux d’actualisation social, comme chez Chen et al. (2023, 2026). Le fardeau est rapporté au PIB cumulé actualisé sur la même période.

### 3.5.2 Décomposition de Shapley

Pour attribuer le fardeau aux trois canaux — mortalité (M), morbidité (D) et traitement (T) — indépendamment de l’ordre d’évaluation, l’étude utilise la valeur de Shapley (1953). Pour chaque canal j :

$$ φ_{j} = Σ_{S⊆{M,D,T}∖{j}} [|S|! (2 − |S|)! / 3!] [v(S ∪ {j}) − v(S)] (11)

où v(S) est le fardeau lorsque seuls les canaux de S sont neutralisés. Comme v(∅) = 0, la somme des contributions donne le fardeau total. La même décomposition, appliquée année par année aux écarts non actualisés, donne la répartition annuelle des pertes.

### 3.5.3 Protocole d’incertitude et de sensibilité

L’incertitude est examinée en quatre temps.

(i) **Scénarios épidémiologiques.** Trois scénarios — bas, central et haut — utilisent les bornes inférieures, les estimations centrales et les bornes supérieures des intervalles d’incertitude à 95 % du GBD pour la mortalité, les YLD, les YLL et la prévalence. Sans tirages conjoints du GBD, ces bornes s’interprètent comme des scénarios plutôt que comme des quantiles d’une distribution conjointe.

(ii) **Simulation de Monte-Carlo.** Une simulation de 100 000 tirages, commune aux trois scénarios épidémiologiques, fait varier conjointement quatre paramètres : α ~ U[0,30 ; 0,40], δ ~ U[0,03 ; 0,08], p ~ U[0,85 ; 0,99] et le ratio de coût R ~ Triangulaire(1,5 ; 2 ; 3). Le taux d’épargne brute χ_{t} conserve sa série annuelle observée et n’est pas soumis à une variation aléatoire.

(iii) **Analyse de sensibilité globale.** Une analyse de sensibilité de Sobol (2001), estimée avec la bibliothèque SALib (Herman et Usher, 2017) selon le plan de Saltelli et al. (2010), est réalisée sur le scénario épidémiologique central. Elle utilise 16 384 points de base et quatre paramètres : α ~ U[0,30 ; 0,40], δ ~ U[0,03 ; 0,08], p ~ U[0,85 ; 0,99] et R ~ U[1,5 ; 3]. Le plan sans estimation des interactions d’ordre deux donne 98 304 évaluations du modèle. Il permet de mesurer la contribution de chacun de ces paramètres à la variance du fardeau. Ces indices décomposent la variance obtenue sous ces lois uniformes, et non celle de la distribution du Monte-Carlo, où R suit une loi triangulaire. Le taux d’actualisation, choix normatif plutôt qu’incertitude paramétrique, est exclu de ces deux analyses et fait l’objet d’une analyse séparée aux taux de 0 % et de 3 %.

La PGF et le taux effectif d’investissement sont recalibrés à chaque tirage, de sorte que les écarts sont toujours mesurés par rapport à la même trajectoire historique.

(iv) **Analyses déterministes complémentaires.** Elles examinent plusieurs choix de spécification : χ = 0,10, correspondant au taux d’épargne retenu par Mané et al. (2019) ; R = 3 ; trois autres méthodes de calcul du coût de traitement ; une valeur de α issue de la Penn World Table ; les bornes de δ et de p ; ainsi que le capital humain retenu pour la classe des 65 ans et plus.

Enfin, pour tester la sensibilité des résultats au lien supposé entre incapacité et participation au marché du travail, on applique un multiplicateur de 0,5 ou de 1,5 au rapport YLD/YLL dans l’équation (5). Tous les autres paramètres restent à leur valeur centrale. Pour chaque valeur, on recalcule le fardeau total et les contributions de Shapley. Un multiplicateur de 1 reproduit la spécification centrale.

# 4. Données et calibrage

Le panel couvre le Sénégal de 2010 à 2023 et comprend 336 cellules, réparties entre 12 classes d’âge et deux sexes. Les effectifs de population proviennent des World Population Prospects 2024 (United Nations, 2024). L’étude Global Burden of Disease 2023 fournit les données de mortalité attribuable au diabète, de prévalence, d’incidence, d’années vécues avec incapacité (YLD) et d’années de vie perdues (YLL) (Global Burden of Disease Collaborative Network, 2024). Pour construire la classe des 65 ans et plus, nous additionnons les décès, les YLD et les YLL des groupes 65–69 ans et 70 ans et plus, puis recalculons le taux de mortalité à partir des décès et de la population de la classe agrégée.

La série de scolarité moyenne par âge et sexe s’appuie sur les valeurs de Barro et Lee (2013) pour 2010. Pour les 65 ans et plus, la valeur de départ est la moyenne des classes 65–69 ans, 70–74 ans et 75 ans et plus, pondérée par leurs effectifs. Aux jalons quinquennaux suivants, chaque classe reprend la scolarité de la classe immédiatement plus jeune cinq ans auparavant, à deux exceptions près : les 15–19 ans conservent leur niveau de 2010, et les 65 ans et plus combinent les valeurs des 60–64 ans et des 65 ans et plus de la période précédente, pondérées par leurs effectifs. La scolarité des 10–14 ans est fixée à cinq ans. Les valeurs annuelles sont obtenues par interpolation linéaire ; 2025 sert de jalon de calcul pour interpoler jusqu’en 2023. Cette construction ne tient pas compte des différences de mortalité ou de migration selon le niveau d’études, ni des années d’études que les jeunes peuvent acquérir entre les classes de 15–19 ans et de 20–24 ans.

Les taux de participation au marché du travail par sexe et par classe d’âge proviennent des Enquêtes nationales sur l’emploi (ENES) publiées par ILOSTAT pour 2015, 2016, 2017, 2019, 2022 et 2023 (Organisation internationale du Travail, 2026). Les classes d’âge disponibles correspondent à celles du modèle. Nous interpolons linéairement les taux entre les années d’enquête et appliquons les valeurs de 2015 à la période 2010–2014. Le taux de participation des 10–14 ans est fixé à zéro.

Le PIB réel (rgdpna), le stock de capital (rnna) et la population totale proviennent de la Penn World Table 11.0 (Feenstra et al., 2015, 2024). La dépense courante de santé en pourcentage du PIB (SH.XPD.CHEX.GD.ZS) et le taux d’épargne brute (NY.GNS.ICTR.ZS) proviennent des World Development Indicators de la Banque mondiale (World Bank, 2026). Sauf indication contraire, les montants sont exprimés en millions de dollars internationaux constants de 2021. Les équivalents en FCFA utilisent le facteur de conversion PPA de 2021 (222,74 FCFA par dollar international) ; les équivalents en dollars US utilisent le taux de change de marché de la même année (554,53 FCFA par dollar).

Le tableau 1 présente les paramètres de la spécification centrale et leurs plages d’incertitude. La persistance de la morbidité, fixée à 0,95, correspond à une durée moyenne de la maladie d’environ 20 ans, déduite du rapport entre prévalence et incidence.

[[TABLE:Table1_parameters|Tableau 1 – Paramètres de la spécification centrale et plages d’incertitude|Les plages de α, δ, p et R sont celles du Monte-Carlo et de l’analyse de Sobol ; R suit une loi triangulaire dans le Monte-Carlo et une loi uniforme dans l’analyse de Sobol. r est examiné séparément.]]

Le tableau 2 présente le calibrage du coût de traitement. Avec un ratio de dépenses de santé de 2, le diabète représente entre 3,9 % et 4,5 % des dépenses courantes de santé selon l’année. Le coût estimé passe de 64,0 millions en 2010 à 144,0 millions en 2023. Le coût implicite par cas varie de 126 à 189 dollars internationaux de 2021 sur la période. Dans le modèle, les dépenses évitées une année ne modifient le stock de capital que l’année suivante (équation 9). Les dépenses de traitement de 2023 n’influent donc pas sur les pertes de production estimées jusqu’en 2023.

[[TABLE:Table2_treatment_costs|Tableau 2 – Calibrage du coût de traitement du diabète (méthode R = 2), années choisies|Montants en millions de dollars internationaux PPA de 2021, sauf le coût par cas, exprimé en dollars internationaux PPA de 2021. π : cas du GBD rapportés à la population totale. La série complète figure dans le dossier de réplication.]]

À titre de comparaison, l’IDF estime les dépenses liées au diabète au Sénégal à 159,5 millions de dollars internationaux pour 2024 (IDF, 2025 ; losange de la figure 2). La proximité de ces montants donne un ordre de grandeur, mais ne valide pas le coût estimé : l’IDF utilise elle aussi une méthode fondée sur un ratio de dépenses.

Les paiements directs observés dans l’EHCVM 2021/22 (ANSD, 2024) offrent un autre point de comparaison. Les 152 personnes ayant déclaré le diabète comme principal problème de santé du mois ont des dépenses directes moyennes 5,64 fois supérieures à celles des personnes de 50 à 70 ans qui ne déclarent pas le diabète (intervalle de confiance à 95 % par bootstrap sur les grappes : 3,79–8,36). Si les personnes non diagnostiquées, estimées à 78,7 % des cas par l’IDF, dépensent autant que le groupe de comparaison, le ratio implicite est de 1,99 (1,59–2,57 ; tableau A1). Ce résultat est compatible avec un ratio de 2, sans le confirmer. Il repose uniquement sur les paiements directs, sur un petit échantillon et sur une comparaison non standardisée par âge et sexe. Le groupe de comparaison peut en outre inclure des personnes dont le diabète n’a pas été déclaré.

[[FIGURE:Figure3_treatment_cost_methods|Figure 2 – Coût annuel de traitement du diabète selon la méthode de calcul|Millions de dollars PPA de 2021. Le losange indique la dépense nationale liée au diabète publiée par l’IDF pour 2024 (dollars internationaux).]]

# 5. Résultats

## 5.1 Fardeau macroéconomique cumulé

Dans la spécification centrale, les pertes de production cumulées entre 2010 et 2023 atteignent 492,8 millions de dollars internationaux de 2021 après actualisation à 2 %, soit 0,073 % du PIB cumulé actualisé. Sans actualisation, elles s’élèvent à 590,4 millions (tableau 3).

Par construction, l’écart de production est nul en 2010. Il s’accroît ensuite régulièrement pour atteindre 90,2 millions en 2023, soit 0,121 % du PIB de cette année (figure 3). En 2023, la population contrefactuelle dépasse la population observée d’environ 16 391 personnes, et le stock de capital contrefactuel dépasse le stock observé de 380,6 millions.

[[TABLE:Table3_headline|Tableau 3 – Fardeau macroéconomique du diabète, scénario central, 2010–2023|Montants en millions de dollars PPA de 2021, actualisés à 2 % sauf mention contraire.]]

[[FIGURE:Figure1_annual_loss_by_channel|Figure 3 – Perte annuelle de production par canal, 2010–2023|Scénario épidémiologique central ; décomposition de Shapley appliquée à l’écart de chaque année (non actualisé). Montants en millions de dollars PPA de 2021.]]

## 5.2 Canaux de transmission

La décomposition de Shapley attribue 47,0 % du fardeau central à la morbidité (231,5 millions), 30,4 % à la mortalité prématurée (150,0 millions) et 22,6 % au canal traitement-capital (111,3 millions) (tableau 4). La morbidité est le premier canal dans les trois scénarios épidémiologiques ; sa part passe de 44,4 % dans le scénario bas à 48,4 % dans le scénario haut (figure 4). Le rapport entre les contributions de la morbidité et de la mortalité varie de 1,48 à 1,62 selon le scénario. Entre les scénarios bas et haut, la contribution du canal traitement-capital passe de 95,1 à 129,2 millions de dollars internationaux de 2021. Elle progresse toutefois moins que celles de la mortalité et de la morbidité, si bien que sa part dans le fardeau total passe de 28,2 % à 18,9 %. La contribution annuelle de chacun des trois canaux augmente au cours de la période (figure 3).

[[TABLE:Table4_shapley|Tableau 4 – Décomposition de Shapley du fardeau selon le scénario épidémiologique|Montants en millions de dollars PPA de 2021, actualisés à 2 %. Les contributions s’additionnent avant arrondi.]]

[[FIGURE:Figure2_shapley_by_scenario|Figure 4 – Décomposition de Shapley du fardeau selon le scénario épidémiologique|Parts du fardeau cumulé actualisé ; totaux en millions de dollars PPA de 2021.]]

Lorsque les trois canaux sont neutralisés simultanément à un degré ρ croissant, le fardeau augmente presque proportionnellement à ρ (figure S1) : une neutralisation de moitié correspond à 246,2 millions dans le scénario central, soit 50,0 % du fardeau sous neutralisation complète. Bloom et al. (2020) montrent qu’une approximation d’ordre 1 rend l’écart d’offre de travail presque proportionnel à l’intensité du choc lorsque les taux de mortalité et de morbidité sont faibles ; dans notre modèle, cette quasi-proportionnalité est un résultat de simulation qui tient malgré la rétroaction du capital.

## 5.3 Incertitude

Avec les paramètres économiques centraux, le fardeau varie de 337,2 millions dans le scénario épidémiologique bas à 683,2 millions dans le scénario épidémiologique haut, soit 0,050 % à 0,101 % du PIB cumulé actualisé. Cet écart reflète la variation entre scénarios et ne constitue pas un intervalle probabiliste.

La simulation de Monte-Carlo décrit la dispersion du fardeau pour un scénario épidémiologique donné (tableau 5, figure 5). Dans le scénario central, les 100 000 tirages donnent une médiane de 491,8 millions, une moyenne de 493,4 millions et un intervalle paramétrique à 95 % de 419,6 à 576,1 millions (0,062 % à 0,085 % du PIB cumulé actualisé). La médiane reste très proche de l’estimation déterministe.

[[TABLE:Table5_uncertainty|Tableau 5 – Distribution simulée du fardeau (Monte-Carlo, 100 000 tirages)|Montants en millions de dollars PPA de 2021. Chaque intervalle dépend du scénario épidémiologique et des lois retenues pour les paramètres.]]

[[FIGURE:Figure4_monte_carlo|Figure 5 – Distribution simulée du fardeau selon le scénario épidémiologique|Médiane, intervalles à 50 % et 95 % ; le triangle indique l’estimation déterministe. Montants en millions de dollars PPA de 2021.]]

Dans le dispositif de Sobol, où les quatre paramètres suivent des lois uniformes (R sur [1,5 ; 3]), la majeure partie de la variance du fardeau revient au ratio de coût R (indice de premier ordre S1 = 0,767 ; indice total ST = 0,775), suivi de la persistance de la morbidité p (S1 = 0,224) (tableau 6, figure 6). L’élasticité du capital et la dépréciation contribuent très peu, car la PGF et le taux d’investissement sont recalibrés à chaque tirage. La somme des indices de premier ordre atteint 99,2 % : les interactions ne représentent qu’environ 0,8 % de la variance dans l’espace paramétrique étudié.

[[TABLE:Table6_sobol|Tableau 6 – Indices de sensibilité de Sobol (scénario central)|Entre parenthèses : demi-largeur de l’intervalle de confiance à 95 % (bootstrap). Plan de Saltelli, base 2^{14} = 16 384 points, lois uniformes (R sur [1,5 ; 3]), graine fixée.]]

[[FIGURE:Figure5_sobol|Figure 6 – Indices de sensibilité de Sobol de premier ordre et totaux|Scénario épidémiologique central ; barres d’erreur : intervalles de confiance à 95 %.]]

## 5.4 Analyses de sensibilité

Les variantes portant sur le coût du traitement modifient sensiblement le fardeau estimé (tableau 7 et figure 7). Le canal traitement-capital ne dépasse la morbidité que dans une variante : lorsque le coût par cas est appliqué au nombre de cas du GBD âgés de 15 ans et plus. Le taux d’actualisation modifie le montant du fardeau (590,4 millions à 0 % ; 451,5 millions à 3 %), sans en modifier sensiblement la répartition. Attribuer aux 65 ans et plus le capital humain des 60–64 ans porte le fardeau à 553,3 millions et la part de la mortalité à 34,3 %.

Le montant total et le classement des canaux dépendent aussi du lien supposé entre incapacité et participation au marché du travail. En appliquant un multiplicateur de 0,5 au rapport YLD/YLL, le fardeau tombe à 377,0 millions de dollars internationaux de 2021. La morbidité représente alors 30,7 % des pertes, derrière la mortalité prématurée (39,8 %), mais devant le canal traitement-capital (29,5 %). Avec un multiplicateur de 1,5, le fardeau atteint 608,8 millions et la part de la morbidité s’élève à 57,1 %. Ce test met en évidence la sensibilité des résultats à l’hypothèse de conversion, sans la valider empiriquement.

[[TABLE:Table7_sensitivity|Tableau 7 – Analyses de sensibilité déterministes (scénario central)|Fardeau en millions de dollars PPA de 2021 ; % PIB cumulé : part du PIB cumulé actualisé au taux de la spécification.]]

[[FIGURE:Figure6_sensitivity|Figure 7 – Analyses de sensibilité déterministes (scénario central)|a. Fardeau cumulé actualisé ; la ligne verticale indique la spécification centrale. b. Répartition de Shapley entre canaux.]]

# 6. Discussion

## 6.1 Interprétation des canaux

Dans la spécification centrale, la morbidité constitue le premier canal de pertes de production, devant la mortalité prématurée et le canal traitement-capital simulé. Sa première place se maintient dans les trois scénarios épidémiologiques lorsque l’hypothèse de conversion de l’incapacité en baisse de participation reste inchangée, mais le classement des deux autres canaux varie. Elle ne résiste pas, en revanche, à une conversion plus faible : avec un multiplicateur de 0,5 appliqué au rapport YLD/YLL, la morbidité passe derrière la mortalité prématurée (section 5.4). Le classement des canaux dépend donc d’une hypothèse que les données sénégalaises ne permettent pas encore de vérifier directement.

Le rapport YLD/YLL dépasse 2 entre 20 et 44 ans pour les deux sexes dans les données utilisées. Les taux de participation issus de l’ENES varient toutefois sensiblement selon l’âge et le sexe, y compris dans cette tranche d’âge. Un rapport YLD/YLL élevé traduit une charge sanitaire importante, mais ne permet pas de déterminer directement la proportion de personnes qui cessent de travailler ou de rechercher un emploi. Le modèle traduit cette charge par un ajustement du taux de participation au marché du travail. Il ne mesure ni l’absentéisme ni les pertes de productivité des personnes qui restent en emploi. La contribution attribuée à la morbidité doit donc être interprétée comme le résultat d’une hypothèse de modélisation de la participation, et non comme une mesure directe des pertes de productivité liées aux limitations fonctionnelles.

Le canal traitement-capital simulé représente un peu plus d’un cinquième des pertes dans la spécification centrale. Son poids dépend du surcoût des soins attribué au diabète et de la fraction des dépenses évitées que le modèle suppose réinvestie. Le taux d’épargne brute sert à fixer cette fraction, mais ne renseigne pas sur l’usage que les ménages ou les autres financeurs feraient effectivement des ressources libérées. Cette hypothèse constitue ainsi un mécanisme simulé de transmission des dépenses de santé à l’accumulation du capital, et non une mesure directe de l’investissement évincé par le diabète. Dans l’analyse de Sobol, le ratio de coût (R) explique 76,7 % de la variance simulée au premier ordre, ce qui en fait le paramètre dominant parmi les quatre étudiés. Le multiplicateur appliqué au rapport YLD/YLL fait l’objet d’une analyse de sensibilité distincte et n’entre pas dans cette comparaison.

La part attribuée à la mortalité prématurée passe de 30,4 % à 34,3 % lorsque le modèle attribue aux personnes âgées de 65 ans et plus le même capital humain qu’aux personnes de 60 à 64 ans. Cette variation souligne que la contribution de la mortalité dépend également du capital humain et du travail effectif attribués aux personnes qui auraient survécu dans le scénario contrefactuel.

## 6.2 Confrontation avec la littérature

Dans la spécification centrale, la contribution plus élevée de la morbidité que de la mortalité prématurée rejoint le résultat de Li et al. (2026). L’analyse de sensibilité précise toutefois la portée de ce rapprochement : ce classement dépend de l’intensité attribuée au lien entre incapacité et participation au marché du travail et s’inverse lorsque cette conversion est fortement réduite.

La comparaison avec Chen et al. (2026) dépend également du périmètre retenu pour les dépenses de santé. La part du canal traitement-capital est de 13,3 % lorsque seuls les cas diagnostiqués sont pris en compte dans le calcul des coûts, contre 14,0 % dans leur estimation pour les pays à revenu intermédiaire inférieur. Elle atteint 22,6 % dans notre spécification centrale, qui inclut également les cas non diagnostiqués. Cette différence suggère que le périmètre des coûts attribués au diabète peut modifier sensiblement la décomposition des pertes. Elle ne peut toutefois pas être interprétée directement comme une mesure des différences d’accès aux traitements, compte tenu des différences possibles de définition, de couverture et de méthode d’estimation des dépenses.

L’étude prolonge les travaux de Mané et al. (2019) sur le Sénégal en examinant spécifiquement le diabète sur la période historique 2010–2023 et en distinguant trois canaux de pertes de production : mortalité prématurée, morbidité et traitement-capital. Le calibrage reproduit la trajectoire observée du capital, mais ne permet pas d’isoler la réaction des flux nets de capitaux dans le scénario contrefactuel. Les résultats doivent ainsi être interprétés comme une estimation rétrospective conditionnelle aux hypothèses du modèle, et non comme une mesure causale de la production qui aurait effectivement été réalisée en l’absence de diabète.

## 6.3 Limites et pistes de recherche

Deux pistes d’amélioration empirique se dégagent de cette analyse. La première consisterait à documenter, à partir de données individuelles sénégalaises, le lien entre diabète, limitations fonctionnelles et participation au marché du travail, en distinguant les effets selon l’âge et le sexe. La seconde serait de mieux mesurer les dépenses de santé liées au diabète selon l’âge et le statut diagnostique, en intégrant, si possible, les paiements directs des ménages et les dépenses prises en charge par les autres financeurs. Le ratio implicite de 1,99 issu de l’EHCVM fournit un repère empirique local, mais repose uniquement sur les paiements directs des ménages et sur une hypothèse concernant les cas non diagnostiqués. Il ne permet donc pas de valider directement le ratio de 2 retenu pour l’ensemble des dépenses de santé.

Les scénarios épidémiologiques ne propagent pas conjointement l’incertitude associée aux estimations du GBD. Par ailleurs, les trajectoires contrefactuelles partent des stocks observés en 2010. L’estimation ne reconstitue donc pas les effets économiques accumulés avant cette date et reste conditionnée aux niveaux initiaux retenus.

Enfin, l’étude estime des pertes de production et non l’ensemble des coûts économiques du diabète. Elle exclut notamment les soins informels, dont Chen et al. (2026) soulignent l’importance en Afrique subsaharienne. Le modèle ne représente pas non plus le sous-emploi ni la dualité entre les secteurs formel et informel au Sénégal (Échevin et Murtin, 2009). Les écarts estimés de travail effectif ne peuvent donc pas être interprétés comme un nombre d’emplois perdus.

# 7. Implications pour les politiques publiques

L’évaluation du dépistage précoce, du suivi régulier et de l’accès continu aux médicaments essentiels ne devrait pas se limiter aux décès évités. Elle devrait également examiner dans quelle mesure ces interventions réduisent les limitations fonctionnelles et préservent la capacité des personnes vivant avec le diabète à poursuivre leur activité professionnelle ou à reprendre un emploi.

Le mode de financement des soins compte également. Lorsque les ménages financent directement les consultations, les examens et les médicaments, les dépenses liées au diabète peuvent peser sur leur budget et accroître leur exposition au risque financier. Une meilleure couverture de ces soins par les dispositifs de protection contre le risque maladie pourrait contribuer à réduire cette charge. Cet allègement ne se traduirait toutefois pas nécessairement par une hausse de l’investissement national : le modèle ne permet pas de déterminer comment les ménages et les autres financeurs utiliseraient les ressources libérées.

Enfin, mieux identifier les dépenses liées au diabète dans les comptes nationaux de la santé, par type de soins et par source de financement, aiderait à suivre le coût de la prise en charge et à mieux estimer le surcoût attribuable à la maladie. Des données individuelles complémentaires permettraient d’affiner cette estimation en examinant les variations des dépenses selon le statut diagnostique.

# 8. Conclusion

Cette étude a estimé les pertes de production associées au diabète au Sénégal entre 2010 et 2023 à l’aide du modèle EPIC-H, calibré sur le PIB et le stock de capital observés. Dans la spécification centrale, les pertes cumulées sur la période, actualisées à 2 %, atteignent 492,8 millions de dollars internationaux de 2021, soit 0,073 % du PIB cumulé actualisé au même taux.

La morbidité constitue le premier canal de pertes dans les trois scénarios épidémiologiques, sous l’hypothèse centrale de conversion du rapport YLD/YLL. Cette hiérarchie dépend toutefois de cette hypothèse : dans le scénario central, la morbidité passe derrière la mortalité prématurée lorsque le rapport utilisé dans la conversion est multiplié par 0,5.

L’estimation mesure un écart de production simulé à partir de 2010, et non le gain qu’une intervention permettrait effectivement d’obtenir. Elle souligne l’intérêt de tenir compte de la capacité de travail préservée dans l’évaluation économique des politiques de lutte contre le diabète. Une meilleure mesure des dépenses de santé liées au diabète au Sénégal aiderait à mieux documenter le ratio de coût, qui explique la plus grande part de la variance simulée parmi les quatre paramètres étudiés dans l’analyse de Sobol.

# Déclarations

**Disponibilité des données et du code.** Les données macroéconomiques et épidémiologiques sont publiques. Le dossier de réplication contient le code Python, les données et les tests de non-régression nécessaires pour reproduire les chiffres, tableaux et figures de l’article. Les microdonnées de l’EHCVM 2021/22, diffusées par l’ANSD, ne sont pas redistribuées. Le dossier fournit le code permettant de recalculer le tableau A1 à partir de ces microdonnées, ainsi qu’une copie des résultats. Il est disponible à l’adresse https://github.com/losdame/epic-diabetes-senegal.

**Financement.** Cette recherche n’a bénéficié d’aucun financement spécifique.

**Conflits d’intérêts.** L’auteur déclare ne pas avoir de conflit d’intérêts.

# Références

Abegunde, D., & Stanciole, A. (2006). An estimation of the economic impact of chronic noncommunicable diseases in selected countries. World Health Organization, Department of Chronic Diseases and Health Promotion.

ANSD. (2024). Enquête harmonisée sur les conditions de vie des ménages (EHCVM-II) au Sénégal, 2021/2022 : rapport final. Dakar : Agence nationale de la statistique et de la démographie. Microdonnées : SEN_2021_EHCVM-2_v01_M.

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

Li, J., Zhang, R., Li, R., Song, Q., Gong, Y., Zhang, C., & Yin, X. (2026). The global economic burden of diabetes for 190 countries 2021–50: A macroeconomic modelling study. Nature Communications, 17, 6743. https://doi.org/10.1038/s41467-026-72694-0

Lucas, R. E. (1988). On the mechanics of economic development. Journal of Monetary Economics, 22(1), 3–42. https://doi.org/10.1016/0304-3932(88)90168-7

Mané, P. Y. B., Diagne, A., & Kpegli, Y. T. (2019). Modeling the macroeconomic effects of disease: Extension and application in the context of Senegal. Economics Bulletin, 39(4), 2904–2912.

Mincer, J. A. (1974). Schooling, experience, and earnings. National Bureau of Economic Research.

Ministère de la Santé et de l’Action sociale (MSAS). (2025, mars). Enquête STEPS sur les facteurs de risque des maladies non transmissibles : Sénégal, 2024 [présentation des résultats].

Ministère de la Santé et de l’Action sociale (MSAS) et Agence japonaise de coopération internationale (JICA). (2021). Enquête de base sur les maladies non transmissibles : rapport final. République du Sénégal.

Ndiaye, A. A., Konte, M. A., & Kpegli, Y. T. (2017). The Solow model augmented with the net capital inflows to-GDP-ratio. Economics Bulletin, 37(3), 2020–2029. https://shs.hal.science/halshs-02900597

Organisation internationale du Travail. (2026). ILOSTAT : taux d’activité par sexe et âge (%), Sénégal, Enquêtes nationales sur l’emploi 2015–2023. https://ilostat.ilo.org

Psacharopoulos, G., & Patrinos, H. A. (2018). Returns to investment in education: A decennial review of the global literature. Education Economics, 26(5), 445–458. https://doi.org/10.1080/09645292.2018.1484426

Saltelli, A., Annoni, P., Azzini, I., Campolongo, F., Ratto, M., & Tarantola, S. (2010). Variance based sensitivity analysis of model output: Design and estimator for the total sensitivity index. Computer Physics Communications, 181(2), 259–270. https://doi.org/10.1016/j.cpc.2009.09.018

Seuring, T., Archangelidi, O., & Suhrcke, M. (2015). The economic costs of type 2 diabetes: A global systematic review. PharmacoEconomics, 33(8), 811–831. https://doi.org/10.1007/s40273-015-0268-9

Shapley, L. S. (1953). A value for n-person games. In H. W. Kuhn & A. W. Tucker (Eds.), Contributions to the Theory of Games (Vol. 2, pp. 307–317). Princeton University Press.

Sobol, I. M. (2001). Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates. Mathematics and Computers in Simulation, 55(1–3), 271–280. https://doi.org/10.1016/S0378-4754(00)00270-6

Solow, R. M. (1956). A contribution to the theory of economic growth. The Quarterly Journal of Economics, 70(1), 65–94. https://doi.org/10.2307/1884513

United Nations, Department of Economic and Social Affairs, Population Division. (2024). World Population Prospects 2024. https://population.un.org/wpp/

Williams, R., Karuranga, S., Malanda, B., Saeedi, P., Basit, A., Besançon, S., Bommer, C., Esteghamati, A., Ogurtsova, K., Zhang, P., & Colagiuri, S. (2020). Global and regional estimates and projections of diabetes-related health expenditure: Results from the International Diabetes Federation Diabetes Atlas, 9th edition. Diabetes Research and Clinical Practice, 162, 108072. https://doi.org/10.1016/j.diabres.2020.108072

World Bank. (2026). World Development Indicators: Current health expenditure (% of GDP) [SH.XPD.CHEX.GD.ZS]; Gross savings (% of GDP) [NY.GNS.ICTR.ZS] [Data set]. DataBank, last updated 16 December 2026; accessed 30 December 2026. https://databank.worldbank.org/source/world-development-indicators

# Annexe

[[TABLE:TableA1_ehcvm_cost_ratio|Tableau A1 – Dépenses de santé et ratio de coût implicite (EHCVM 2021/22)|Valeurs pondérées par les poids des ménages. Dépense directe annuelle = 4 × (consultations, examens et médicaments des trois derniers mois, questions 3.13–3.18) + dernière hospitalisation (3.24) + transport sanitaire (3.24b) des douze derniers mois. Diabète déclaré : principal problème de santé des trente derniers jours (n = 152). Ratio de dépense = dépense moyenne des personnes déclarant le diabète / dépense moyenne des personnes de 50–70 ans ne le déclarant pas (groupe pouvant inclure des diabétiques non déclarés), non standardisé par âge et sexe. R = d × ratio + (1 − d), avec d = 0,213 la part de diagnostiqués (IDF, 2025), en supposant que les non-diagnostiqués dépensent comme ce groupe. Intervalles : percentiles 2,5 et 97,5 d’un bootstrap sur les grappes (2 000 réplications) ; l’intervalle de R est conditionnel à d = 0,213 et ne reflète que l’incertitude d’échantillonnage du ratio de dépense.]]

[[FIGURE:FigureS1_rho_profile|Figure S1 – Fardeau cumulé actualisé selon le degré de neutralisation ρ|Les trois canaux sont neutralisés simultanément au même degré ρ ; paramètres économiques centraux. Millions de dollars PPA de 2021.]]
