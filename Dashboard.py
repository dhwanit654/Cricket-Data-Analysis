import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Cricket Dashboard",
    page_icon="🏏",
    layout="wide"
)

df = pd.read_csv("cricket.csv")

df["Strike_Rate"] = (
    df["Runs"] / df["Balls"] * 100
)

st.title("🏏 Cricket Analytics Dashboard")
st.write("Player Performance Analysis")

# Dashboard Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Players", len(df))
col2.metric("Total Runs", int(df["Runs"].sum()))
col3.metric("Total Wickets", int(df["Wickets"].sum()))
col4.metric("Average Runs", round(df["Runs"].mean(), 2))

st.divider()

# Top Batsman
st.subheader("🏆 Top 10 Batsman")

top10 = df.nlargest(10, "Runs")

fig, ax = plt.subplots(figsize=(12, 5))
sns.barplot(data=top10, x="Player", y="Runs", ax=ax)

plt.xticks(rotation=45)
st.pyplot(fig)
plt.close(fig)

# Top Bowler
st.subheader("🎯 Top 10 Bowlers")

bowlers = df.nlargest(10, "Wickets")

fig, ax = plt.subplots(figsize=(12, 5))
sns.barplot(data=bowlers, x="Player", y="Wickets", ax=ax)

plt.xticks(rotation=45)
st.pyplot(fig)
plt.close(fig)

# Player Selection
st.subheader("🔍 Player Analysis")

player = st.selectbox(
    "Select Player",
    df["Player"]
)

selected = df[df["Player"] == player].iloc[0]

st.write("Player:", player)
st.write("Runs:", selected["Runs"])
st.write("Wickets:", selected["Wickets"])
st.write("Strike Rate:", round(selected["Strike_Rate"], 2))

st.subheader("Complete Cricket Data")
st.dataframe(df, use_container_width=True)
st.divider()

st.header("🏏 Player Comparison")

col1, col2 = st.columns(2)

with col1:
    player1 = st.selectbox(
        "Select First Player",
        df["Player"],
        key="player1"
    )

with col2:
    player2 = st.selectbox(
        "Select Second Player",
        df["Player"],
        key="player2"
    )

p1 = df[df["Player"] == player1].iloc[0]
p2 = df[df["Player"] == player2].iloc[0]

comparison = pd.DataFrame({
    "Player": [player1, player2],
    "Runs": [p1["Runs"], p2["Runs"]],
    "Wickets": [p1["Wickets"], p2["Wickets"]],
    "Strike Rate": [
        p1["Strike_Rate"],
        p2["Strike_Rate"]
    ]
})

st.dataframe(comparison, use_container_width=True)

st.bar_chart(
    comparison.set_index("Player")[["Runs", "Wickets"]]
)
# STEP 5: Advanced Cricket Analysis

st.divider()

st.header("🏏 Advanced Cricket Analysis")

# Highest Run Scorer
best_batsman = df.loc[df["Runs"].idxmax()]

st.subheader("🏆 Best Batsman")

st.write("Player:", best_batsman["Player"])
st.write("Total Runs:", best_batsman["Runs"])

# Best Bowler
best_bowler = df.loc[df["Wickets"].idxmax()]

st.subheader("🎯 Best Bowler")

st.write("Player:", best_bowler["Player"])
st.write("Total Wickets:", best_bowler["Wickets"])

# Player Search
st.subheader("🔍 Search Player")

search = st.text_input("Enter Player Name")

if search:
    result = df[
        df["Player"].str.contains(
            search, case=False, na=False
        )
    ]

    st.dataframe(result, use_container_width=True)

# Runs Filter
st.subheader("📊 Runs Filter")

minimum_runs = st.slider(
    "Select Minimum Runs",
    min_value=0,
    max_value=int(df["Runs"].max()),
    value=100
)

filtered_data = df[df["Runs"] >= minimum_runs]

st.dataframe(filtered_data, use_container_width=True)

# Download Dataset
st.subheader("⬇️ Download Cricket Data")

st.download_button(
    "Download CSV",
    df.to_csv(index=False),
    "cricket_analysis.csv",
    "text/csv"
)