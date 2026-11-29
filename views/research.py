import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from quant import reports
from views.common import BLUE, GREY, get_price_history, label, md, pct, show_chart

st.title("Research")
st.write("Valuation, credit and Python notes on listed companies. Each note is dated: figures are those of that day, "
         "the price below is live.")

notes = reports.load()
kinds = ["All"] + [k for k in reports.TYPES if any(n.get("type") == k for n in notes)]
kind = st.segmented_control("Type", kinds, default="All", label_visibility="collapsed") or "All"
shown = [n for n in notes if kind == "All" or n.get("type") == kind]

slugs = [n["slug"] for n in shown]
wanted = st.query_params.get("note")
current = st.selectbox("Note", slugs, index=slugs.index(wanted) if wanted in slugs else 0,
                       format_func=lambda s: next(f"{n['date']:%d %b %Y} · {n.get('type', '')} · {n['title']}"
                                                  for n in shown if n["slug"] == s))
st.query_params["note"] = current
note = next(n for n in shown if n["slug"] == current)

st.divider()
st.header(note["title"])
facts = [f"{note['date']:%d %B %Y}" if note["date"] else None, note.get("type"), note.get("rating")]
st.caption(" · ".join(f for f in facts if f))

ticker = note.get("ticker")
if ticker:
    prices = get_price_history(ticker)
    if not prices.empty:
        price, target = float(prices.iloc[-1]), note.get("target")
        cols = st.columns(3)
        cols[0].metric(f"{label(ticker)} now", f"{price:,.2f}")
        if target:
            cols[1].metric("Target price", f"{target:,.2f}")
            cols[2].metric("Upside", pct(target / price - 1))
        fig = go.Figure(go.Scatter(x=prices.index, y=prices.values, name=ticker, line=dict(color=BLUE)))
        if note["date"]:
            fig.add_vline(x=pd.Timestamp(note["date"]), line=dict(color=GREY, dash="dot"))
        if target:
            fig.add_hline(y=target, line=dict(color=GREY, dash="dash"), annotation_text="Target")
        show_chart(fig, height=280, selector=False)
        st.caption("Dotted line: date of the note.")

st.markdown(md(note["body"]))
st.caption("Personal analysis for educational purposes, not investment advice.")
