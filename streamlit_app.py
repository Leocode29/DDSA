import streamlit as st
import pandas as pd
import plotly.express as px
from Analysis import (
    key_metrics, volatility_analysis, cumulative_returns,
    sector_performance, correlation_matrix, monthly_gainers_losers
)

st.title("📈 Nifty 50 Stock Performance Dashboard")


# --- Key Metrics ---
top_10_green, top_10_loss, market_summary = key_metrics()

st.subheader("📊 Market Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Green Stocks ↑", market_summary["Total Green Stocks"])
col2.metric("Red Stocks ↓", market_summary["Total Red Stocks"])
col3.metric("Avg Price (₹)", market_summary["Average Price"])
col4.metric("Avg Volume", market_summary["Average Volume"])

st.write("🟢 **Top 10 Best Performing Stocks**")
st.dataframe(top_10_green)

st.write("🔴 **Top 10 Worst Performing Stocks**")
st.dataframe(top_10_loss)


# --- Volatility ---
st.subheader("⚡ Top 10 Most Volatile Stocks")
vol = volatility_analysis()
fig_vol = px.bar(vol, x="Stock", y="Volatility")
st.plotly_chart(fig_vol, use_container_width=True)


# --- Cumulative Returns ---
st.subheader("📈 Cumulative Return of Top 5 Stocks")
cr = cumulative_returns()
fig_cr = px.line(cr, x="Date", y="Cumulative_Return", color="Stock")
st.plotly_chart(fig_cr, use_container_width=True)


# --- Sector Performance ---
st.subheader("🏭 Sector-wise Average Performance")
sec = sector_performance()
fig_sec = px.bar(sec, x="Sector", y="One_Year_Return")
st.plotly_chart(fig_sec, use_container_width=True)


# --- Correlation ---
st.subheader("🔗 Stock Price Correlation Heatmap")
corr = correlation_matrix()
fig_corr = px.imshow(corr, color_continuous_scale="RdBu", aspect="auto")
st.plotly_chart(fig_corr, use_container_width=True)


# --- Monthly Gainers & Losers ---
st.subheader("📅 Monthly Top Gainers & Losers")
monthly = monthly_gainers_losers()
month = st.selectbox("Select Month", sorted(monthly["Month"].unique()))
selected = monthly[monthly["Month"] == month]

gainers = selected.sort_values("Month_Return", ascending=False).head(5)
losers = selected.sort_values("Month_Return", ascending=True).head(5)

col1, col2 = st.columns(2)
col1.write("🟢 **Top 5 Gainers**")
col1.dataframe(gainers)

col2.write("🔴 **Top 5 Losers**")
col2.dataframe(losers)