import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import joblib

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Electricity Demand Forecasting",
    page_icon="⚡",
    layout="wide"
)
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/1046/1046857.png",
    width=80
)
# -----------------------------------
# LOAD DATA
# -----------------------------------

df = pd.read_csv("data/processed/cleaned_demand_data.csv")

# Load trained model
model = joblib.load("models/demand_model.pkl")

# -----------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    ["Dashboard", "Prediction", "Analytics"]
)

# ===================================
# DASHBOARD PAGE
# ===================================

if page == "Dashboard":

    st.title("⚡ Electricity Demand Forecasting Dashboard")

    st.write(
        "AI-powered Electricity Demand Analysis & Forecasting"
    )

    # -----------------------------
    # DATASET PREVIEW
    # -----------------------------

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    # -----------------------------
    # GRAPH 1
    # -----------------------------

    st.subheader("All India Electricity Demand")

    fig1, ax1 = plt.subplots(figsize=(14, 5))

    ax1.plot(
        df["All_India_Demand"],
        color="blue",
        linewidth=2
    )

    ax1.set_title("All India Demand")

    ax1.set_xlabel("Time Index")

    ax1.set_ylabel("Demand (MW)")

    ax1.grid(True)

    st.pyplot(fig1)

    # -----------------------------
    # GRAPH 2
    # -----------------------------

    st.subheader("Regional Demand Comparison")

    fig2, ax2 = plt.subplots(figsize=(14, 6))

    ax2.plot(df["North_Region"], label="North")

    ax2.plot(df["West_Region"], label="West")

    ax2.plot(df["South_Region"], label="South")

    ax2.plot(df["East_Region"], label="East")

    ax2.plot(df["NorthEast_Region"], label="NorthEast")

    ax2.set_title("Regional Electricity Demand Comparison")

    ax2.set_xlabel("Time Index")

    ax2.set_ylabel("Demand (MW)")

    ax2.legend()

    ax2.grid(True)

    st.pyplot(fig2)

# ===================================
# PREDICTION PAGE
# ===================================

elif page == "Prediction":

    st.title("🔮 Predict Electricity Demand")

    # -----------------------------
    # INPUTS
    # -----------------------------

    hour = st.slider(
        "Hour",
        0,
        23,
        10
    )

    minute = st.slider(
        "Minute",
        0,
        59,
        30
    )

    north = st.number_input(
        "North Region Demand",
        value=65000
    )

    west = st.number_input(
        "West Region Demand",
        value=80000
    )

    south = st.number_input(
        "South Region Demand",
        value=62000
    )

    east = st.number_input(
        "East Region Demand",
        value=22000
    )

    northeast = st.number_input(
        "NorthEast Region Demand",
        value=2500
    )

    # -----------------------------
    # PREDICTION
    # -----------------------------

    if st.button("Predict Demand"):

        sample = [[
            hour,
            minute,
            north,
            west,
            south,
            east,
            northeast
        ]]

        prediction = model.predict(sample)

        st.success(
            f"Predicted All India Demand: {prediction[0]:.2f} MW"
        )

# ===================================
# ANALYTICS PAGE
# ===================================

elif page == "Analytics":

    st.title("📊 Demand Analytics")

    # -----------------------------
    # KPI CARDS
    # -----------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Maximum Demand",
        f"{df['All_India_Demand'].max():.0f} MW"
    )

    col2.metric(
        "Minimum Demand",
        f"{df['All_India_Demand'].min():.0f} MW"
    )

    col3.metric(
        "Average Demand",
        f"{df['All_India_Demand'].mean():.0f} MW"
    )

    # -----------------------------
    # EXTRA ANALYTICS
    # -----------------------------

    st.subheader("Demand Statistics")

    st.write(df.describe())

    # -----------------------------
    # HISTOGRAM
    # -----------------------------

    st.subheader("Demand Distribution")

    fig3, ax3 = plt.subplots(figsize=(10, 5))

    ax3.hist(
        df["All_India_Demand"],
        bins=30
    )

    ax3.set_title("Demand Distribution")

    ax3.set_xlabel("Demand (MW)")

    ax3.set_ylabel("Frequency")

    st.pyplot(fig3)

st.markdown("---")
st.markdown(
    "Developed by Fazal | AI & Data Science Project"
)