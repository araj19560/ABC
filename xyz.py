import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Investment Portfolio Dashboard", layout="wide")

st.title("💰 Investment Portfolio Dashboard")

# -----------------------------
# Sample Data (as in your Excel)
# -----------------------------
data = {
    "S No.": list(range(1, 19)),
    "Asset Class": [
        "Fixed Deposits", "Real Estate", "Physical Gold", "Physical Silver", "Mutual Funds",
        "Agricultural Investments", "AAA Bonds", "AA Bonds", "Equity Large Cap",
        "Equity Mid Cap", "Equity Small Cap", "T-Bills", "ETF", "REITs", "InvITs",
        "Cryptocurrency", "Corporate bonds", "Luxury Premium Watches"
    ],
    "Reward": [
        "Low", "Moderate to High", "Moderate", "Moderate", "Moderate to High",
        "Moderate", "Low", "Low to Moderate", "Moderate",
        "High", "Very High", "Low", "Moderate", "Moderate", "Moderate",
        "Very High", "Moderate", "Speculative"
    ],
    "Risk involved": [
        "Low", "High", "Low", "Low", "Moderate",
        "Moderate", "Low", "Low to Moderate", "Moderate",
        "High", "Very High", "Low", "Moderate", "Moderate", "Moderate",
        "Very High", "Low to Moderate", "High"
    ],
    "Time for investment": [
        "Short to Medium", "Long Term", "Medium to Long", "Medium to Long", "Medium to Long",
        "Medium to Long", "Medium", "Medium", "Medium to Long",
        "Medium to Long", "Long Term", "Short", "Medium", "Medium to Long", "Medium to Long",
        "High Volatility (Short)", "Medium to Long", "Speculative/Collectible"
    ],
    "Allocation %": [
        0, 20, 0, 0, 10, 0, 0, 0, 10, 15, 25, 0, 0, 3, 4, 10, 0, 3
    ]
}

df = pd.DataFrame(data)

# -----------------------------
# Sidebar Controls
# -----------------------------
st.sidebar.header("Adjust Allocation")
st.sidebar.write("You can edit allocation % for each asset class below:")

for i, row in df.iterrows():
    df.loc[i, "Allocation %"] = st.sidebar.number_input(
        f"{row['Asset Class']}",
        min_value=0,
        max_value=100,
        value=int(row["Allocation %"]),
        step=1
    )

total_allocation = df["Allocation %"].sum()
st.sidebar.markdown(f"### 🔢 Total Allocation: {total_allocation}%")

if total_allocation != 100:
    st.sidebar.error("⚠️ Total allocation should equal 100%")

# -----------------------------
# Display Table
# -----------------------------
st.subheader("📊 Portfolio Overview")
st.dataframe(df, use_container_width=True)

# -----------------------------
# Visualization
# -----------------------------
st.subheader("🎯 Portfolio Allocation Chart")

fig = px.pie(df, names="Asset Class", values="Allocation %", hole=0.4,
             title="Portfolio Allocation by Asset Class")
st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Export Option
# -----------------------------
st.download_button(
    label="⬇️ Download Portfolio as CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="investment_portfolio.csv",
    mime="text/csv"
)

st.success("✅ Portfolio Dashboard Ready!")
