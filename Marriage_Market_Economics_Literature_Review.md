# Marriage Markets in India: PhD Literature Review and Research Agenda

**Coursework literature note**  
**Scope:** economics of marriage markets, matching, dowry, demography, social stratification, family decisions, and implications for AI-assisted search. This is a literature map, not an original empirical result or a substitute for reading the cited papers.

## 1. Overview

The economics of marriage studies how people search for partners, form matches, divide gains within households, and respond to institutions and social norms. In India, this literature connects marriage-market outcomes to caste endogamy, education and income differences, sex ratios, marriage payments, and household networks. Three distinctions are essential for this project:

1. **Descriptive patterns versus causal claims:** a trend or regression association does not identify a causal effect without a defensible research design.
2. **Individual choices versus equilibrium:** changes in one group's options or preferences can affect other participants' matching opportunities and outcomes.
3. **Aggregate surplus versus distribution:** an outcome that increases total surplus can still shift bargaining power or costs unevenly across women, men, families, castes, and income groups.

## 2. Caste, preferences, and assortative matching

Banerjee, Duflo, Ghatak, and Lafortune (2013) use Indian matrimonial advertisements to study partner preferences and caste matching. Their work is a useful empirical point of departure for thinking about how observed preferences and social restrictions coexist in a matching market. The paper helps motivate a distinction between preferences expressed in search and realized matches: observed matches are jointly shaped by the available pool, family involvement, and equilibrium, not preferences alone.

**Implication for this project:** treat caste and other social characteristics as contextual dimensions requiring ethical justification and privacy safeguards. A platform's recommendation pattern is not a neutral measurement of compatibility. It may reproduce endogamy or unequal access. Do not frame caste as a score for selecting people.

## 3. Sex ratios and marriage-market composition

Research on sex selection and Indian marriage markets studies how changes in cohort composition can affect matches and the relative positions of groups. A changing sex ratio may alter matching possibilities, but its impact is not mechanically determined: it depends on age ranges, regional mobility, social boundaries, preferences, and how the market is defined. A national sex ratio is not automatically the relevant ratio for a particular marriage market.

**Implication:** define cohorts, geography, age windows, and matching boundaries before claiming a marriage squeeze. Report uncertainty and distinguish population projections from behavior and welfare outcomes.

## 4. Dowry and marriage payments

The economics of marriage payments considers multiple mechanisms: transfers may redistribute marital surplus, respond to relative scarcity, reflect status or quality differences, serve as insurance, or be shaped by social norms and bargaining. These mechanisms can generate similar observed associations, so empirical discrimination among explanations matters. Chiplunkar and Weaver's study of marriage markets and the rise of dowry in India links long-run changes in dowry to market structure and differentiation. Historical evidence and model assumptions should be represented accurately rather than reduced to a single universal “law” of dowry.

Marriage payments should not be equated automatically with efficient transfers or welfare gains. Their direction, amount, voluntariness, recipient, timing, and distributional consequences matter. Dowry is also connected to legal and social harms; an empirical model should not normalize coercion or imply that payment optimization is a policy goal.

**Implication:** if studying payments, separate nominal amount from real value, specify the unit and reporting source, consider recall and selection bias, and analyze outcomes for both parties and families. Do not use the project to calculate recommended dowries.

## 5. Search, matching, and equilibrium

Search models emphasize that agents do not necessarily observe or meet every potential partner. Search costs, information, outside options, market thickness, age-dependent preferences, and waiting can shape both who matches and when. A marriage-market equilibrium model is not just a regression of match outcomes on individual traits: it needs explicit choice sets, preferences, information, timing, and consistency between choices and the distribution of matches.

Discrete-choice frameworks, including conditional logit, can model choices among alternatives under assumptions such as a specified random-utility structure. In matching contexts, choice sets and strategic or family involvement require particular care. If unobserved attributes influence both being shown as an option and being selected, estimates from observed matches can be selected. Expanding a digital choice set may raise expected maximum utility under particular random-utility assumptions, but that mathematical result is not evidence that an actual AI product improves welfare. Added options may be inaccessible, unsuitable, repetitive, or ranked in biased ways.

**Implication:** distinguish (a) choice-set expansion, (b) recommendation exposure, (c) match formation, and (d) relationship welfare. Do not use match probability as a proxy for consent, compatibility, or relationship success.

## 6. Household bargaining and intergenerational effects

Becker's household and social-interaction work, including the Rotten Kid theorem, provides a benchmark for how transfers can affect household incentives under strong assumptions. Bergstrom (1989) revisits those assumptions and the broader household implications. For this project, the theorem should be treated as a theoretical benchmark—not as proof that family members' interests are aligned. Transferability, commitment, information, and timing are substantive assumptions.

A more appropriate research framework can separately consider a daughter's utility, parents' objectives, a grandmother's utility from care, and child welfare. These may align or conflict. Care is an economic input with opportunity costs, and informal transfers may not be contractible or timed to control another person's choices. Family decisions may affect intergenerational mobility through education, employment, wealth, care, and networks; marriage alone does not measure mobility.

Sibling and cross-sibling effects are also plausible: search timing, family resources, marriage order, and information may affect more than one child. Causal interpretation is difficult because family size, sibling composition, parental resources, and marriage timing are jointly determined or correlated with unobserved factors. A study should state the estimand and identify the variation used to distinguish these mechanisms.

## 7. Social norms and institutions

Social norms can shape beliefs about appropriate marriage timing, partner characteristics, payments, and family roles. Norms are not merely individual preferences: they may be sustained by expectations about what others do and approve of, and by sanctions or coordination. Empirical work should distinguish private beliefs, perceived social expectations, behavior, and enforcement. This is particularly important when evaluating practices such as child marriage or dowry-related pressure; intervention should center rights, safety, and consent.

Marriage also carries legal and institutional effects—rights, obligations, kinship recognition, inheritance, and access to benefits—that vary by jurisdiction and household. The market framework should not imply that all social benefits require marriage or that a higher marriage rate is inherently desirable.

## 8. AI-assisted partner search: a research gap

The cited economics literature on Indian marriage markets largely predates current generative and recommendation systems. It offers useful tools—matching, search, equilibrium, bargaining, and selection—but does not by itself establish the effects of AI-assisted matching. A careful study should define the treatment: platform availability, algorithmic recommendation, ranking design, or user interaction with an AI system. It should measure who is exposed to which options, how users can change settings, and who opts out or is excluded.

Potential benefits include reduced search frictions, improved access to information, translation, and wider geographic reach. Potential harms include biased rankings, privacy loss, sensitive-trait inference, manipulation, unequal visibility, commodification of intimacy, and dependence on platform incentives. These are hypotheses and risks to investigate, not proven outcomes for every system.

A credible evaluation could use a consent-based randomized encouragement or phased deployment with a non-AI alternative, if ethically acceptable. Outcomes should include search cost, agency, exposure, match outcomes, user-reported wellbeing, safety, and distributional effects. A quasi-experimental design must justify its source of exogenous variation and test identifying assumptions. It must not infer “stability” from a single match rate.

## 9. Identification and statistical reporting

The numerical OLS and IV tables in the project's earlier notes are not verified findings unless the underlying dataset, code, sampling procedure, and variable definitions are available and reproducible. In particular:

- A statistically significant OLS coefficient is an association conditional on included variables; it is not automatically causal.
- An instrument is not valid because it is an ID, sequence, or rank. It needs a substantive relevance argument and a defensible exclusion restriction, plus appropriate first-stage and inference reporting.
- If the outcome is binary, linear probability models can be descriptive but need appropriate standard errors and interpretation; logit/probit marginal effects answer a different parameter question.
- Data generated for a demonstration cannot support conclusions about Indian households or real platform users.
- Statistical non-significance is not evidence of no effect or stable market conditions. Report confidence intervals, effect sizes, model uncertainty, and out-of-sample predictive performance.

## 10. Suggested literature review structure for the thesis

1. Define the marriage market and explain demographic/cohort construction.
2. Review matching, search frictions, and equilibrium models.
3. Review caste, education, class, and assortative matching in India.
4. Review sex ratios, marriage squeeze, and demographic transitions.
5. Review dowry and other marriage payments: competing mechanisms and evidence.
6. Review household bargaining, family networks, sibling effects, care, and mobility.
7. Introduce social norms and legal/institutional context.
8. Identify what existing economics literature does and does not say about AI recommendations.
9. State the research gap, estimand, data, identification assumptions, ethics, and limitations.

## References and authoritative starting points

- Becker, Gary S. (1974). “A Theory of Social Interactions.” *Journal of Political Economy*, 82(6), 1063–1093. DOI: [10.1086/260265](https://doi.org/10.1086/260265).
- Bergstrom, Theodore C. (1989). “A Fresh Look at the Rotten Kid Theorem—and Other Household Mysteries.” *Journal of Political Economy*, 97(5), 1138–1159. DOI: [10.1086/261645](https://doi.org/10.1086/261645).
- Banerjee, Abhijit, Esther Duflo, Maitreesh Ghatak, and Jeanne Lafortune (2013). “Marry for What? Caste and Mate Selection in Modern India.” *American Economic Journal: Microeconomics*, 5(2), 33–72. [Journal page](https://www.aeaweb.org/articles?id=10.1257/mic.5.2.33); [NBER Working Paper 14958](https://www.nber.org/papers/w14958).
- Chiplunkar, Gaurav, and Jeffrey Weaver (2023). “Marriage Markets and the Rise of Dowry in India.” *Journal of Development Economics*, 164, 103115. [IZA Discussion Paper 16135](https://www.iza.org/publications/dp/16135); [author-hosted paper](https://gauravchiplunkar.com/papers/2023_chiplunkar_weaver_jde.pdf).
- Das, S., and S. Dasgupta (2022). “Marriage Market Responses in the Wake of a Natural Disaster in India.” UNU-WIDER Working Paper 2022/134. [Official WIDER publication](https://www.wider.unu.edu/publication/marriage-market-responses-wake-natural-disaster-india). Working-paper evidence; verify the final publication status before citing as a journal article.
- Hussam, Reshmaan N. “Sex Selection and the Indian Marriage Market.” Harvard Business School Working Paper 18-029. [HBS paper page/PDF](https://www.hbs.edu/ris/download.aspx?name=18-029.pdf). Check the current version and publication status before final citation.
- Anderson, Siwan. (2007). “The Economics of Dowry and Brideprice.” *Journal of Economic Perspectives*, 21(4), 151–174. DOI: [10.1257/jep.21.4.151](https://doi.org/10.1257/jep.21.4.151). A useful overview of economic explanations and evidence on marriage payments.

### Citation practice

Verify the latest publication version, author order, page range, and claims against the publisher or author source before submitting coursework. Do not cite search snippets as sources. Distinguish journal articles, working papers, and conceptual arguments. The summaries above are orientation notes and should be checked against the full papers.
