"""Portfolio risk simulator, Streamlit entry point.

    streamlit run streamlit_app.py

In Spyder: open run_local.py and press F5.
"""
import streamlit as st

from quant import reports
from views import common

st.set_page_config(page_title="Portfolio risk simulator", layout="wide")

pages = [
    st.Page("views/home.py", title="Home", default=True),
    st.Page("views/portfolio.py", title="Portfolio & VaR", url_path="portfolio"),
    st.Page("views/pairs.py", title="Pairs trading", url_path="pairs"),
    st.Page("views/golden.py", title="Golden cross", url_path="golden-cross"),
]
if reports.load():   # the Research tab appears with the first note in reports/
    pages.append(st.Page("views/research.py", title="Research", url_path="research"))
pages.append(st.Page("views/about.py", title="About me", url_path="about"))
page = st.navigation(pages, position="top")

common.sidebar()
page.run()
