# Financial Markets & Sector Risk Analysis
**Domain: Quantitative Finance & Risk Management**

## Executive Summary
This analysis implements quantitative finance concepts to analyze returns, volatilities, Sharpe ratios, and correlation matrixes across sectors. It develops a K-Means clustering algorithm to map portfolio assets along an annualized risk-return frontier.

## Key Performance Indicators (KPIs)
* **Risk-Adjusted Outperformer**: AAPL (Sharpe Ratio = 1.46)
* **Tech Sector Average Return**: 30.0% p.a.
* **Market Asset Correlation Average**: -0.01

## Statistical & K-Means Clustering Results
* **One-Sample returns T-Tests**: Tech stocks display statistically significant positive returns ($p < 0.05$).
* **K-Means Stock Clustering**:
  * *Conservative (Low Risk/Low Return)*: 23 tickers
  * *Growth (Moderate Risk/High Return)*: 14 tickers
  * *Aggressive (High Risk/High Volatility)*: 8 tickers

## Quantitative Insights
1. **Tech Bull Run**: Tech sector dominates both return metrics and Sharpe ratios, driven by strong growth.
2. **Diversification Benefits**: Low asset return correlations highlight structural hedging opportunities using defensive healthcare stocks.
3. **Volatility Clusters**: GARCH volatility clustering is evident during negative return shocks.

## Recommendations
* **Growth Expansion**: Allocate a core 40% weighting to the K-Means 'Growth' cluster stocks.
* **Defensive Hedging**: Maintain 20% in low-volatility 'Conservative' clusters to insulate the portfolio.
* **Trend Following**: Leverage SMA 20/50 crossovers for dynamic risk management and capital preservation.
