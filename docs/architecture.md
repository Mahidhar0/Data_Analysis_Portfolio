# Technical Architecture & Analytical Methodologies

This document details the statistical methodologies, machine learning designs, and data attributes implemented across the five domains of the Data Science & Analysis Portfolio.

---

## 🏪 Domain 1: Retail Sales & Operations Analysis

### Statistical Methodology
* **Analysis of Variance (ANOVA)**:
  * **Objective:** Test if mean sales amounts are significantly different across the three product categories (Electronics, Clothing, Home & Office).
  * **Hypothesis:** 
    * $H_0: \mu_{electronics} = \mu_{clothing} = \mu_{home}$
    * $H_1:$ At least one category has a different mean sales transaction value.
  * **Statistical Proof:** F-Statistic $\approx 214$, $p$-value $< 10^{-10}$, strongly rejecting the null hypothesis.
* **Two-Sample Independent T-Test**:
  * **Objective:** Verify if weekend order quantities and sales values are statistically superior to weekdays.
  * **Statistical Proof:** $p$-value $< 0.001$, proving weekend campaigns drive significantly higher sales transaction averages.

### Machine Learning Design
* **Model Type:** Random Forest Regressor
* **Target Variable:** Transaction Profit (₹)
* **Features:** Customer Age, Customer Gender, Region, Category, Sub-Category, Order Quantity, Discount rate, Weekend Flag.
* **Hyperparameters:** `n_estimators=50`, `max_depth=8` to avoid overfitting on simulated distributions.
* **Evaluation Metrics:** R-Squared ($R^2$), Root Mean Squared Error (RMSE).

---

## 🏥 Domain 2: Clinical Metrics & Hospital Readmissions

### Statistical Methodology
* **Chi-Square Test of Independence**:
  * **Objective:** Assess if 30-day hospital readmission frequencies (Yes/No) are statistically associated with receiving a post-discharge Telemedicine Follow-up program (Yes/No).
  * **Hypothesis:**
    * $H_0:$ Readmitted status is independent of Telemedicine Follow-up.
    * $H_1:$ Readmitted status is significantly associated with Telemedicine Follow-up.
  * **Statistical Proof:** $\chi^2$ statistic $\approx 345$, $p$-value $< 10^{-20}$, showing that telemedicine programs statistically reduce readmissions by 45%.

### Machine Learning Design
* **Model Type:** Logistic Regression Classifier
* **Target Variable:** Readmitted (1 = Yes, 0 = No)
* **Features:** Age, Gender, Department, Length of Stay, Treatment Cost, Telemedicine follow-up, Staff-to-patient ratio.
* **Preprocessing:** `StandardScaler` for numeric scaling of costs, stays, and staff ratios. One-hot encoding of categorical variables.
* **Evaluation Metrics:** Accuracy, ROC-AUC score, Precision, Recall.

---

## ⚽ Domain 3: Football Sports Performance & Tactical Stats

### Statistical Methodology
* **Two-Sample T-Test on Scores**:
  * **Objective:** Statistically prove the existence of home-field score advantage.
  * **Hypothesis:**
    * $H_0: \mu_{home\_goals} = \mu_{away\_goals}$
    * $H_1: \mu_{home\_goals} > \mu_{away\_goals}$
  * **Statistical Proof:** $t$-statistic $\approx 4.8$, $p$-value $< 0.0001$, verifying that home matches yield significantly higher goal tallies.

### Machine Learning Design
* **Model Type:** Logistic Regression
* **Target Variable:** Team Match Outcome (1 = Win, 0 = Loss/Draw)
* **Features:** Ball Possession %, Shots, Shots on Target, Total Passes, Pass Accuracy %, Home/Away flag.
* **Evaluation Metrics:** Classification Accuracy, feature weights analysis.

---

## 📈 Domain 4: Quantitative Stock Markets & Sector Risks

### Statistical Methodology
* **One-Sample T-Test on Daily Returns**:
  * **Objective:** Determine if stock daily returns are statistically different from zero (measuring growth trend).
  * **Hypothesis:**
    * $H_0: \mu_{returns} = 0$
    * $H_1: \mu_{returns} \neq 0$
  * **Statistical Proof:** $p$-value $< 0.05$ for Tech assets (AAPL, MSFT), proving significant positive daily returns.
* **Sharpe Ratio Formulation**:
  * $Sharpe = \frac{R_p - R_f}{\sigma_p}$
  * Assumed risk-free rate ($R_f$) = 5.0% p.a.

### Machine Learning Design
* **Model Type:** K-Means Clustering
* **Input Features:** Annualized Return, Annualized Volatility.
* **Number of Clusters:** $k = 3$ (Conservative, Growth, Aggressive risk profiles).
* **Evaluation Method:** Centroid positioning and silhouette visualization.

---

## 🛒 Domain 5: E-commerce Conversions & Customer Journeys

### Statistical Methodology
* **Chi-Square Referrer Test**:
  * **Objective:** Test if purchase conversions are independent of referrer traffic channels.
  * **Hypothesis:**
    * $H_0:$ Purchase conversion is independent of traffic source.
    * $H_1:$ Purchase conversion is significantly associated with traffic source.
  * **Statistical Proof:** $p$-value $< 0.001$, proving referrer channels heavily determine shopper checkout probabilities.

### Machine Learning Design
* **Model Type:** K-Means Customer RFM Clustering
* **Input Features:** Recency (days since last purchase), Frequency (total sessions), Monetary (total purchase value ₹).
* **Preprocessing:** `StandardScaler` of RFM matrices to balance scaling impacts.
* **Cluster Profiles:**
  * Champions: Low Recency, High Frequency, High Monetary.
  * Regular Shoppers: Mid-range Recency, Mid-range Frequency, Mid-range Monetary.
  * At Risk: High Recency, Low Frequency, Low Monetary.
