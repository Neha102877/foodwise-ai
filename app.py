import streamlit as st
import pandas as pd
import os

# Page settings
st.set_page_config(
    page_title="FoodWise AI",
    page_icon="🥗",
    layout="wide"
)

# Title
st.title("🥗 FoodWise AI")
st.subheader("Predict Food. Prevent Waste. Protect the Future.")
st.write("AI-Powered Universal Food Waste Management System")

# Create data folder
if not os.path.exists("data"):
    os.makedirs("data")

FILE = "data/food_data.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=[
        "Date",
        "Food Prepared",
        "Food Consumed",
        "Food Wasted"
    ])
    df.to_csv(FILE, index=False)

# Navigation
menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Food Waste Tracker",
        "AI Prediction",
        "About"
    ]
)

# DASHBOARD
if menu == "Dashboard":

    st.header("Dashboard")

    df = pd.read_csv(FILE)

    if len(df) > 0:
        prepared = df["Food Prepared"].sum()
        consumed = df["Food Consumed"].sum()
        wasted = df["Food Wasted"].sum()
    else:
        prepared = 0
        consumed = 0
        wasted = 0

    col1, col2, col3 = st.columns(3)

    col1.metric("Food Prepared", f"{prepared} kg")
    col2.metric("Food Consumed", f"{consumed} kg")
    col3.metric("Food Wasted", f"{wasted} kg")

    st.subheader("Food Waste Records")

    if len(df) > 0:

        st.dataframe(df, use_container_width=True)

        st.subheader("Food Waste Analytics")
        waste_percentage=0

        chart_data = df[
            ["Food Prepared", "Food Consumed", "Food Wasted"]
        ]

        st.bar_chart(chart_data)

        if prepared > 0:
            waste_percentage = (wasted / prepared) * 100
        else:
            waste_percentage = 0

        st.metric(
            "Food Waste Percentage",
            f"{waste_percentage:.1f}%"
        )

    else:
        st.info("No records yet. Add your first food record.")

# FOOD WASTE TRACKER
elif menu == "Food Waste Tracker":

    st.header("Add Daily Food Record")

    date = st.date_input("Select Date")

    prepared = st.number_input(
        "Food Prepared (kg)", min_value=0.0
    )

    consumed = st.number_input(
        "Food Consumed (kg)", min_value=0.0
    )

    if st.button("Save Food Record"):

        if prepared <= 0:
            st.error("Please enter food prepared.")

        elif consumed > prepared:
            st.error("Consumed food cannot exceed prepared food.")

        else:
            wasted = prepared - consumed

            new_record = pd.DataFrame([{
                "Date": str(date),
                "Food Prepared": prepared,
                "Food Consumed": consumed,
                "Food Wasted": wasted
            }])

            old_data = pd.read_csv(FILE)

            updated_data = pd.concat(
                [old_data, new_record],
                ignore_index=True
            )

            updated_data.to_csv(FILE, index=False)

            st.success("Food record saved successfully!")

            st.dataframe(updated_data, use_container_width=True)

# AI PREDICTION
elif menu == "AI Prediction":

    st.header("🤖 AI Food Demand Prediction")

    df = pd.read_csv(FILE)

    if len(df) < 7:

        st.warning(
            "Please add at least 7 food records "
            "to train the AI model."
        )

    else:

        from sklearn.ensemble import RandomForestRegressor

        df["Date"] = pd.to_datetime(df["Date"])

        df["Day"] = df["Date"].dt.day
        df["Month"] = df["Date"].dt.month
        df["Weekday"] = df["Date"].dt.weekday

        X = df[["Day", "Month", "Weekday"]]
        y = df["Food Consumed"]

        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

        model.fit(X, y)

        tomorrow = pd.Timestamp.now() + pd.Timedelta(days=1)

        next_day = pd.DataFrame([{
            "Day": tomorrow.day,
            "Month": tomorrow.month,
            "Weekday": tomorrow.weekday()
        }])

        prediction = model.predict(next_day)[0]

        st.success(
            f"Predicted food demand for tomorrow: {prediction:.2f} kg"
        )

        st.info(
            "This is an experimental prediction based on "
            "your recorded food consumption."
        )

# ABOUT
elif menu == "About":

    st.header("About FoodWise AI")

    st.write("""
    FoodWise AI is a universal food waste management
    system designed for:

    - College canteens
    - Restaurants and hotels
    - Hospitals

    Our goal is to reduce unnecessary food preparation,
    monitor food waste and improve food management.
    """)