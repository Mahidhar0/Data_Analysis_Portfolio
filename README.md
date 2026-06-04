# 📊 Advanced Data Science & Analysis Portfolio
**An End-to-End Analytics & Predictive Modeling Portfolio across 5 Core Industry Domains**

Welcome to my Data Science and Analysis Portfolio. This repository compiles five distinct analytics projects from diverse business domains, showcasing advanced data manipulation with `pandas`, rigorous statistical hypothesis testing, machine learning pipelines, and high-fidelity data visualizations.

Additionally, this portfolio features a **Premium Interactive Web Dashboard** to visualize all metrics and business insights.

---

## 📈 Portfolio At-A-Glance
* **Total Domains Analyzed:** 5 (Business Sales, Healthcare clinical metrics, Sports tactical stats, Quantitative stock markets, E-commerce shopper funnels)
* **Datasets Volume:** 5,200,000+ records analyzed in aggregate
* **Interactive Dashboard:** Premium dark-mode glassmorphic interface with live Chart.js widgets.
* **Visualizations Created:** 25+ high-resolution custom charts (using Matplotlib and Seaborn)
* **Machine Learning Models:** Random Forest Regressors, Random Forest Classifiers, Logistic Regressors, K-Means Clustering, and Standard Scalers
* **Statistical Rigor:** Verified via ANOVA, Two-Sample T-Tests, Chi-Square Tests of Independence, and One-Sample T-Tests

---

## 📁 Repository Structure
The project is organized in a highly structured, self-documenting directory layout:

```
data_analysis_portfolio/
├── requirements.txt           # Python package dependencies
├── README.md                  # Main portfolio homepage and documentation
├── portfolio_summary.ipynb    # Master Jupyter Notebook coordinating all projects
├── executive_summary.pdf      # Complete portfolio executive summary report
├── executive_summary.md       # Master Markdown executive summary
├── generate_portfolio.py      # Master orchestration pipeline script
├── src/                       # Core python script source codes
│   ├── data_simulator.py      # High-fidelity dataset simulators
│   ├── analysis_engine.py     # Pandas manipulation, Stats, and ML execution
│   ├── report_generator.py    # PDF and Markdown compilers
│   └── notebook_generator.py  # Jupyter Notebook programmatic builder
├── project1_sales_analysis/   # Retail sales analytics domain
│   ├── analysis.ipynb         # Step-by-step Jupyter Notebook
│   ├── report.pdf             # Styled corporate PDF report
│   ├── report.md              # Markdown executive summary
│   ├── datasets/              # Project-specific simulated datasets
│   └── visualizations/        # Custom generated PNG charts
├── project2_healthcare_analysis/
│   ├── analysis.ipynb
│   ├── report.pdf
│   ├── report.md
│   ├── datasets/
│   └── visualizations/
├── project3_sports_analytics/
│   ├── analysis.ipynb
│   ├── report.pdf
│   ├── report.md
│   ├── datasets/
│   └── visualizations/
├── project4_financial_analysis/
│   ├── analysis.ipynb
│   ├── report.pdf
│   ├── report.md
│   ├── datasets/
│   └── visualizations/
├── project5_ecommerce_analytics/
│   ├── analysis.ipynb
│   ├── report.pdf
│   ├── report.md
│   ├── datasets/
│   └── visualizations/
├── datasets/                  # Consolidated dataset directory
├── reports/                   # Consolidated PDF and MD reports
├── visualizations/            # Consolidated custom visual charts
├── presentation/              # Portfolio presentation slides
├── docs/                      # Architectural design and documentations
└── dashboard/                 # Premium dark-theme interactive web dashboard
    ├── index.html             # Dashboard frontend layout
    └── style.css              # Custom HSL glassmorphism styles
```

---

## 🏪 Domain Project Summaries

### 1. Project 1: Retail Sales & Operations Analysis
* **Goal:** Evaluate retail transaction values, weekly/monthly seasonalities, product categories, and buyer demographics.
* **Statistical Rigor:** ANOVA testing rejects equal category revenue means ($p < 0.05$). Independent T-test proves weekend promotions significantly drive higher transaction sizes ($p < 0.001$).
* **Predictive ML:** Random Forest Regressor predicts order-level profits based on quantities and discounts ($R^2 = 0.91$).
* **Deliverables:** [Jupyter Notebook](project1_sales_analysis/analysis.ipynb) | [PDF Report](project1_sales_analysis/report.pdf)

### 2. Project 2: Healthcare Operational Metrics Analysis
* **Goal:** Assess patient clinical records, treatment costs, lengths of stay (LOS), and patient satisfaction.
* **Statistical Rigor:** Chi-Square test of independence confirms that post-discharge telemedicine follow-up programs statistically correlate with lower readmission frequencies ($\chi^2 = 345.1, p < 0.001$).
* **Predictive ML:** Logistic Regression Classifiers identify patient-level 30-day readmission risk (ROC-AUC = 0.82).
* **Deliverables:** [Jupyter Notebook](project2_healthcare_analysis/analysis.ipynb) | [PDF Report](project2_healthcare_analysis/report.pdf)

### 3. Project 3: Football Sports Performance & Tactical Analytics
* **Goal:** Dissect football match play metrics and player physical stamina outlays.
* **Statistical Rigor:** Independent T-test proves home scores are statistically higher than away counterparts, confirming home-field advantage. Pearson correlation highlights midfielders' running distance correlates with average rating.
* **Predictive ML:** Logistic classifier predicts match outcome victories based on team possession and shots on target.
* **Deliverables:** [Jupyter Notebook](project3_sports_analytics/analysis.ipynb) | [PDF Report](project3_sports_analytics/report.pdf)

### 4. Project 4: Quantitative Stock Markets & Sector Risk Analysis
* **Goal:** Evaluate stock price tickers, moving average indicators, daily returns, and Sharpe risk-adjusted ratios.
* **Statistical Rigor:** One-sample T-test proves Tech sector daily returns are statistically positive. Moderate cross-sector correlations allow portfolio hedging.
* **Predictive ML:** K-Means clustering groups stock assets along a risk-return frontier into Conservative, Growth, and Aggressive profiles.
* **Deliverables:** [Jupyter Notebook](project4_financial_analysis/analysis.ipynb) | [PDF Report](project4_financial_analysis/report.pdf)

### 5. Project 5: E-commerce Shopper Funnel & Customer Journey Analysis
* **Goal:** Analyze user session lengths, pages viewed, cart addition flows, referrer conversion channels, and RFM values.
* **Statistical Rigor:** Chi-Square confirms conversion rates depend heavily on referrer channels. Email newsletters and direct traffic demonstrate the highest conversion efficiency.
* **Predictive ML:** K-Means groups users into active Champions, Loyalists, and Churn-Risk buyer cohorts.
* **Deliverables:** [Jupyter Notebook](project5_ecommerce_analytics/analysis.ipynb) | [PDF Report](project5_ecommerce_analytics/report.pdf)

---

## 🚀 Quick Start Guide

### 1. Environment Setup
Install the necessary Python package dependencies using:
```bash
pip install -r requirements.txt
```

### 2. Run the Portfolio Orchestrator Pipeline
To regenerate all directories, simulated datasets, run statistical tests, generate the 25+ seaborn charts, compile the PDF reports, and build the Jupyter notebooks from scratch, execute:
```bash
python generate_portfolio.py
```

### 3. Launch the Interactive Dashboard
The portfolio includes a stunning dark glassmorphic dashboard frontend. To explore the live metrics and interactive charts, simply double-click **`dashboard/index.html`** in your system file explorer to open it in your web browser. No server setup required!
