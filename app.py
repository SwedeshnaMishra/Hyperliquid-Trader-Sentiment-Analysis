import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Trader Dashboard", layout="wide")

st.title("📈 Trader Performance Dashboard")

df = pd.read_csv("data/historical_data.csv")

# KPIs
total_trades = len(df)
total_pnl = df['Closed PnL'].sum()
avg_trade = df['Size USD'].mean()
win_rate = (df['Closed PnL'] > 0).mean() * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Trades", f"{total_trades:,}")
col2.metric("Net Realized PnL", f"{total_pnl:,.2f}")
col3.metric("Avg Trade Size", f"{avg_trade:,.2f}")
col4.metric("Win Rate", f"{win_rate:.1f}%")
st.markdown("---")

# Coin Filter
coin = st.selectbox("Select Coin", ["All"] + list(df['Coin'].unique()))

if coin != "All":
    df = df[df['Coin'] == coin]

# Chart 1
fig, ax = plt.subplots(figsize=(8,4))
p1 = df['Closed PnL'].quantile(0.01)
p99 = df['Closed PnL'].quantile(0.99)

filtered = df[
    (df['Closed PnL'] >= p1) &
    (df['Closed PnL'] <= p99)
]

sns.histplot(filtered['Closed PnL'], bins=40, ax=ax)

ax.set_title("PnL Distribution (Trimmed Outliers)")

# Chart 2
fig2, ax2 = plt.subplots(figsize=(8,4))
sns.countplot(data=df, x='Side', ax=ax2)
ax2.set_title("Buy vs Sell Trades")

# Show Side by Side
col1, col2 = st.columns(2)

with col1:
    st.pyplot(fig)

with col2:
    st.pyplot(fig2)

# Raw Data
st.subheader("Sample Data")
st.dataframe(df.head(20), use_container_width=True)