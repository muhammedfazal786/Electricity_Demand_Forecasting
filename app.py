import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import joblib
import datetime

# ====================================
# PAGE CONFIG
# ====================================

st.set_page_config(
    page_title="Electricity Demand Forecasting",
    page_icon="⚡",
    layout="wide"
)

# ====================================
# LOAD DATA
# ====================================

clean_df = pd.read_csv(
    "data/processed/cleaned_demand_data.csv"
)

feature_df = pd.read_csv(
    "data/processed/feature_engineered_data.csv"
)

# Load trained model
model = joblib.load(
    "models/demand_model.pkl"
)

# ====================================
# SIDEBAR
# ====================================

st.sidebar.title("⚡ Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Dashboard",
        "Prediction",
        "Analytics"
    ]
)

# ====================================
# DASHBOARD PAGE
# ====================================

if page == "Dashboard":

    st.title(
        "⚡ Electricity Demand Forecasting Dashboard"
    )

    st.write(
        "AI-powered Electricity Demand Analysis & Forecasting"
    )

    # Dataset Preview
    st.subheader("Dataset Preview")

    st.dataframe(clean_df.head())

    # KPI Cards
    col1, col2, col3 = st.columns(3)
    col1.metric(
    "Maximum Demand",
    f"{clean_df['All_India_Demand'].max():.0f} MW"
    )

    col2.metric(
    "Minimum Demand",
    f"{clean_df['All_India_Demand'].min():.0f} MW"
    )

    col3.metric(
    "Average Demand",
    f"{clean_df['All_India_Demand'].mean():.0f} MW"
    )

# -----------------------------------
# Peak Time & Lowest Time
# -----------------------------------

    peak_time = clean_df.loc[
    clean_df["All_India_Demand"].idxmax(),
    "Time"
    ]

    lowest_time = clean_df.loc[
    clean_df["All_India_Demand"].idxmin(),
    "Time"
    ]
    peak_time = pd.to_datetime(peak_time).strftime(
    "%I:%M %p"
    )

    lowest_time = pd.to_datetime(lowest_time).strftime(
    "%I:%M %p"
    )

    col4, col5 = st.columns(2)

    col4.metric(
    "Peak Time",
    str(peak_time)
    )

    col5.metric(
    "Lowest Time",
    str(lowest_time)
    )
    
# Graph 1 
    st.subheader(
        "All India Electricity Demand"
    )

    fig1, ax1 = plt.subplots(
        figsize=(14, 6)
    )

    ax1.plot(
        clean_df["All_India_Demand"],
        linewidth=2
    )

    ax1.set_title(
        "All India Electricity Demand"
    )

    ax1.set_xlabel(
        "Time Index"
    )

    ax1.set_ylabel(
        "Demand (MW)"
    )

    ax1.grid(True)

    st.pyplot(fig1)

    # Graph 2
    st.subheader(
        "Regional Demand Comparison"
    )

    fig2, ax2 = plt.subplots(
        figsize=(14, 5)
    )

    ax2.plot(
        clean_df["North_Region"],
        label="North"
    )

    ax2.plot(
        clean_df["West_Region"],
        label="West"
    )

    ax2.plot(
        clean_df["South_Region"],
        label="South"
    )

    ax2.plot(
        clean_df["East_Region"],
        label="East"
    )

    ax2.plot(
        clean_df["NorthEast_Region"],
        label="NorthEast"
    )

    ax2.set_title(
        "Regional Electricity Demand"
    )

    ax2.set_xlabel(
        "Time Index"
    )

    ax2.set_ylabel(
        "Demand (MW)"
    )

    ax2.legend()

    ax2.grid(True)

    st.pyplot(fig2)

# ====================================
# PREDICTION PAGE
# ====================================

elif page == "Prediction":

    st.title(
        "🔮 Predict Electricity Demand"
    )

    st.write(
        "Predict electricity demand using time-based forecasting."
    )
    st.info(
    "Model Used: Linear Regression | Accuracy (R²): 0.9998"
    )

    latest_row = feature_df.iloc[-1]

    # ----------------------------
    # USER INPUTS
    # ----------------------------

    st.subheader(
        "Select Time"
    )

    hour = st.slider(
        "Hour",
        0,
        23,
        int(latest_row["Hour"])
    )

    minute = st.slider(
        "Minute",
        0,
        59,
        int(latest_row["Minute"])
    )

    # ----------------------------
    # AUTO FEATURES
    # ----------------------------

    peak_hour = int(
        18 <= hour <= 22
    )

    current_day = datetime.datetime.now().strftime(
        "%A"
    )

    is_weekend = int(
        current_day in [
            "Saturday",
            "Sunday"
        ]
    )

    demand_lag_1 = latest_row[
        "Demand_Lag_1"
    ]

    demand_lag_2 = latest_row[
        "Demand_Lag_2"
    ]

    demand_lag_3 = latest_row[
        "Demand_Lag_3"
    ]

    rolling_avg_5 = latest_row[
        "Rolling_Avg_5"
    ]

    # ----------------------------
    # INFO CARDS
    # ----------------------------

    st.subheader(
        "Forecast Information"
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Peak Hour",
        "Yes" if peak_hour else "No"
    )

    col2.metric(
        "Weekend",
        "Yes" if is_weekend else "No"
    )

    # ----------------------------
    # PREDICTION
    # ----------------------------

    if st.button(
        "⚡ Forecast Electricity Demand"
    ):

        sample = [[
            hour,
            minute,
            peak_hour,
            is_weekend,
            demand_lag_1,
            demand_lag_2,
            demand_lag_3,
            rolling_avg_5
        ]]

        prediction = model.predict(
            sample
        )

        st.success(
            f"⚡ Predicted All India Demand: {prediction[0]:,.2f} MW"
        )

        st.subheader("Forecast Result")

        st.metric(
            label="⚡ Predicted Electricity Demand",
            value=f"{prediction[0]:,.0f} MW"
            )

# ====================================
# ANALYTICS PAGE
# ====================================

elif page == "Analytics":

    st.title(
        "📊 Demand Analytics"
    )

    st.subheader(
        "Dataset Statistics"
    )

    st.dataframe(
        clean_df.describe()
    )

    st.subheader(
        "Demand Distribution"
    )

    fig3, ax3 = plt.subplots(
        figsize=(12, 4)
    )

    ax3.hist(
        clean_df["All_India_Demand"],
        bins=30
    )

    ax3.set_title(
        "Demand Distribution"
    )

    ax3.set_xlabel(
        "Demand (MW)"
    )

    ax3.set_ylabel(
        "Frequency"
    )

    ax3.grid(True)

    st.pyplot(fig3)

# ====================================
# FOOTER
# ====================================

st.markdown("---")

st.markdown(
    "Developed by Fazal | AI & Data Science Project"
)