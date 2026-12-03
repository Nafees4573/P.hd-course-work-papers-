# Microeconometrics Empirical Exercise: Randomized Training Offers and Earnings

**PhD coursework paper | Teaching simulation, not real-world empirical research**

## Abstract

This paper demonstrates an applied microeconometric evaluation of a randomized offer of job training. Because no real participant data are supplied, a seeded data-generating process creates synthetic records. We estimate the intention-to-treat (ITT) effect of a randomized offer on follow-up earnings using a difference in means and an ANCOVA regression with pre-treatment controls, reporting HC2 heteroskedasticity-robust standard errors and confidence intervals. We also estimate an adjusted association between training receipt and earnings to illustrate why selection into treatment does not support a causal interpretation. The scripts are provided in Python and R. Results from the generated data are methodological demonstrations only and must not be presented as evidence about real workers, programs, or populations.

## 1. Research question and estimand

The exercise asks: what is the causal effect of being **offered** a training program on follow-up earnings in a randomized-offer design? The primary estimand is the average intention-to-treat effect:

`ITT = E[Y_i | Z_i=1] - E[Y_i | Z_i=0]`,

where `Z_i` is randomized offer assignment and `Y_i` is follow-up earnings. It is the effect of the offer, including any non-participation, not the effect of completing training.

## 2. Simulated data and design

The Python generator creates 2,000 fictional observations by default with a fixed seed. It generates age, education, urban residence, baseline earnings, random offer assignment, offer-induced take-up, and follow-up earnings. An unobserved motivation variable affects take-up and earnings, creating selection into receipt. The simulation includes this latent variable only to make the teaching mechanism explicit; it is not used as a control in analysis. No real records are used.

Because assignment is generated independently of baseline characteristics, the offer indicator is randomized by construction. The ANCOVA specification is:

`Y_i = alpha + tau Z_i + gamma Y_i0 + X_i' delta + epsilon_i`,

where `Y_i0` is baseline earnings and `X_i` contains age, education, and urban residence. Under random assignment, no interference, consistent measurement, and non-differential outcome observation, `tau` identifies the ITT in this simulated experiment. Baseline controls may improve precision; they are not required to repair confounding in a valid randomized assignment.

## 3. Estimation and inference

The unadjusted estimator compares mean follow-up earnings by offer status. The adjusted OLS ANCOVA uses only pre-treatment covariates and HC2 robust standard errors. We report the estimate, standard error, p-value, 95% confidence interval, sample size, and R-squared. A p-value is not an effect size, and statistical significance does not establish substantive importance.

A third regression substitutes treatment receipt for randomized offer. This estimate is reported as an **association only**: motivation affects both take-up and earnings, so treated and untreated participants differ for reasons beyond training. It is not a causal treatment-on-the-treated estimate. An instrumental-variable analysis could use randomized offers under additional assumptions (exclusion, relevance, monotonicity, and a well-defined treatment), but this demonstration deliberately does not claim or estimate that parameter.

## 4. Reproducibility

From the repository root:

```bash
python -m pip install -r requirements-microeconometrics.txt
python scripts/generate_microeconometrics_data.py
python scripts/analyze_microeconometrics.py
Rscript scripts/analyze_microeconometrics.R
```

The Python and R analyses read the same generated CSV. Outputs are saved under `outputs/`. Exact formatting may differ slightly across R and Python versions; the data-generation seed and model specifications are documented in code.

## 5. Limitations

This is a simulation-based methods exercise, not an empirical study of an actual program. Its coefficients are consequences of chosen simulation parameters and random noise. The example assumes valid random assignment and no interference because the generator imposes those conditions. It does not establish that real-world programs randomize offers, that earnings are measured without error, or that effects generalize. The exercise does not assess program costs, welfare, distributional impacts, or external validity.

## 6. Conclusion

The central lesson is estimand discipline: randomized assignment identifies the effect of an offer under design assumptions, while an adjusted comparison by treatment receipt can remain confounded. Reproduce the workflow, inspect assumptions, and replace synthetic data with ethically collected, documented, appropriately authorized data before making substantive claims.

## References

- Angrist, Joshua D., and Jörn-Steffen Pischke. 2009. *Mostly Harmless Econometrics: An Empiricist's Companion*. Princeton University Press. [Publisher](https://press.princeton.edu/books/paperback/9780691120355/mostly-harmless-econometrics).
- Imbens, Guido W., and Donald B. Rubin. 2015. *Causal Inference for Statistics, Social, and Biomedical Sciences: An Introduction*. Cambridge University Press. [DOI](https://doi.org/10.1017/CBO9781139025751).
- Neyman, Jerzy. 1923 [1990]. “On the Application of Probability Theory to Agricultural Experiments.” *Statistical Science* 5(4): 465–480. [DOI](https://doi.org/10.1214/ss/1177012031).
- Rubin, Donald B. 1974. “Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies.” *Journal of Educational Psychology* 66(5): 688–701. [DOI](https://doi.org/10.1037/h0037350).
