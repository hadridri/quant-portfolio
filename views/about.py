import streamlit as st

st.title("Hadrien Bonhomme")
st.write("Structured Credit Analyst at BNP Paribas CIB. MSc Corporate & Investment Banking at NEOMA Business School.")
st.markdown("[E-mail](mailto:h.bonhomme@hotmail.com) · [LinkedIn](https://www.linkedin.com/in/hadrien-bonhomme)")

left, right = st.columns([2, 1], gap="large")

with left:
    st.header("Experience")
    st.markdown("""
**BNP Paribas CIB**, Structured Credit Analyst, Global Capital Markets EMEA  
*Paris, Sep 2026 – Sep 2027*
- Monitor 10+ post-signing credit financings (about €3bn committed): covenants (leverage, ICR, DSCR, LTV), ESG and early-warning signals.
- Draft credit memos for the Credit Committee (10+ to date): financial and capital structure analysis, debt capacity, internal rating.
- Build Excel cash flow models with interest rate stress tests on €500M+ of upcoming maturities.

**BNP Paribas Wealth Management**, Structured Credit Analyst, Direct Investments (UHNW clients)  
*Paris, Jan – Jul 2026*
- Automated tail-risk monitoring of 35 CLOs with Excel VBA and the Moody's Analytics API: weekly reporting from about 5 hours to 20 minutes.
- Due diligence on 3 US CLO managers, shortlisted from 30 and approved by the Investment Committee.

**Hermès**, Financial Analyst  
*Paris, Jan – Jul 2025*
- Monthly revenue reporting to the Executive Committee; Power BI dashboard (12 sell-in KPIs) adopted as the official monitoring tool.
- Margin and royalty analysis on 2,000 SKUs; monthly consolidation of 4 legal entities (over €200M).

**Salvation Army Foundation**, Finance & Procurement Analyst  
*Paris, May – Aug 2024*
- Built the procurement function with the CFO: RFPs, supplier KPIs, a repository of about 500 contracts.
""")

    st.header("Education")
    st.markdown("""
- **NEOMA Business School**, MSc Corporate & Investment Banking, 2023 – 2027
- **Xi'an Jiaotong-Liverpool University**, China, MSc in Management, Aug – Dec 2025
- **HEC preparatory class**, Mathematics and Geopolitics, Paris, 2021 – 2023
""")

    st.header("Projects")
    st.markdown("""
- **This site**: portfolio risk simulator in Python, with e-mail alerts run by GitHub Actions.
- **Euronext x Dauphine-PSL Portfolio Management Challenge**, Oct 2026 – May 2027: €200k virtual portfolio of Euronext stocks,
  with a Python dashboard for volatility, beta, Sharpe ratio, drawdown and VaR.
""")

with right:
    st.header("Skills")
    st.markdown("""
**Credit and finance**  
Credit analysis, capital structure, cash flow modelling, valuation, LBO, covenants, Basel III/IV, IFRS 9, fixed income

**Risk and quant**  
VaR and Expected Shortfall, Monte Carlo, portfolio optimisation, cointegration, backtesting

**Python**  
pandas, NumPy, SciPy, statsmodels, Plotly, Streamlit, yfinance, GitHub Actions

**Tools**  
Bloomberg, PitchBook, Moody's Analytics, Excel (VBA), Power BI, Power Query, SAP

**Certifications**  
J.P. Morgan Investment Banking (Forage), Bocconi Venture Capital & Private Equity, Bloomberg BMC

**Languages**  
French (native), English (C1), Spanish (B2)
""")
