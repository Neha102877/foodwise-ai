import streamlit as st
import pandas as pd
import os
from sklearn.ensemble import RandomForestRegressor

# PAGE SETTINGS
st.set_page_config(
    page_title="FoodWise AI",
    page_icon="🥗",
    layout="wide"
)

# DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F4F8F5;
}
h1, h2, h3 {
    color: #176B45;
}
div[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #DCE9DF;
}
.stButton button {
    background-color: #198754;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# TITLE
st.title("🥗 FoodWise AI")
st.subheader("Predict Food. Prevent Waste. Protect the Future.")
st.write("AI-Powered Universal Food Waste Management System")

# DATA STORAGE
if not os.path.exists("data"):
    os.makedirs("data")

FILE = "data/food_data.csv"

columns = [
    "Date",
    "Food Prepared",
    "Food Consumed",
    "Food Wasted"
]

if not os.path.exists(FILE):
    pd.DataFrame(columns=columns).to_csv(FILE, index=False)

df = pd.read_csv(FILE)

# NAVIGATION
menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Dashboard",
        "Food Waste Tracker",
        "AI Prediction",
        "Inventory Management",
        "About"
    ]
)
# HOME PAGE
if menu == "Home":

    st.title("🥗 Welcome to FoodWise AI")

    st.subheader(
        "Predict Food. Prevent Waste. Protect the Future."
    )

    st.markdown("""
    ### 🌱 Smart Food Waste Management

    FoodWise AI is an AI-powered platform designed to
    help organizations manage food efficiently and
    reduce unnecessary food waste.

    Our system supports:

    - 🏫 College canteens
    - 🏨 Restaurants and hotels
    - 🏥 Hospitals
    """)

    st.divider()

    st.header("✨ Our Smart Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📊 *Dashboard*\n\nMonitor food preparation, consumption and waste.")

        st.info("🤖 *AI Prediction*\n\nEstimate future food demand using machine learning.")

        st.info("📦 *Inventory Management*\n\nMonitor food quantities and expiry dates.")

    with col2:
        st.info("📝 *Food Waste Tracker*\n\nRecord daily food preparation and consumption.")

        st.info("📥 *CSV Reports*\n\nDownload food records for analysis.")

        st.info("⚠️ *Smart Alerts*\n\nIdentify low stock and food items nearing expiry.")

    st.divider()

    st.header("🎯 Our Mission")

    st.write(
        "To promote responsible food management through "
        "data-driven insights and machine learning."
    )

    st.success(
        "Together, we can reduce food waste and build a sustainable future."
    )
# DASHBOARD
if menu == "Dashboard":

    st.header("📊 FoodWise AI Dashboard")
    st.caption("Smart food waste monitoring and analytics")

    prepared = pd.to_numeric(df["Food Prepared"], errors="coerce").fillna(0).sum()
    consumed = pd.to_numeric(df["Food Consumed"], errors="coerce").fillna(0).sum()
    wasted = pd.to_numeric(df["Food Wasted"], errors="coerce").fillna(0).sum()

    waste_percentage = (wasted / prepared * 100) if prepared > 0 else 0
    consumption_percentage = (consumed / prepared * 100) if prepared > 0 else 0

    st.subheader("🌱 Overall Food Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("🥗 Food Prepared", f"{prepared:.1f} kg")
    col2.metric("🍽️ Food Consumed", f"{consumed:.1f} kg")
    col3.metric("♻️ Food Wasted", f"{wasted:.1f} kg")
    col4.metric("📉 Waste Percentage", f"{waste_percentage:.1f}%")

    st.divider()

    st.subheader("📈 Food Consumption Analysis")

    if not df.empty:

        chart_data = df[
            ["Food Prepared", "Food Consumed", "Food Wasted"]
        ].apply(pd.to_numeric, errors="coerce").fillna(0)

        st.bar_chart(chart_data)

        st.subheader("📊 Food Distribution")

        distribution = pd.DataFrame({
            "Category": ["Consumed", "Wasted"],
            "Quantity": [consumed, wasted]
        })

        st.bar_chart(
            distribution.set_index("Category")
        )

        st.subheader("📋 Recent Food Records")
        st.dataframe(
            df.tail(10),
            use_container_width=True,
            hide_index=True
        )
        st.download_button(
            "📥 Download Food Waste Report",
            df.to_csv(index=False),
            "FoodWise_Report.csv",
            "text/csv"
        )


        st.info(
            f"{consumption_percentage:.1f}% of prepared food was consumed."
        )

    else:
        st.info("No food records available. Add your first record.")

    st.caption("FoodWise AI | Predict Food. Prevent Waste. Protect the Future.")
        # FOOD WASTE TRACKER
elif menu == "Food Waste Tracker":

    st.header("📝 Food Waste Tracker")
    st.write("Add your daily food consumption details.")

    with st.form("food_record_form"):

        date = st.date_input("Select Date")

        prepared_input = st.number_input(
            "Food Prepared (kg)",
            min_value=0.0,
            step=1.0
        )

        consumed_input = st.number_input(
            "Food Consumed (kg)",
            min_value=0.0,
            step=1.0
        )

        submitted = st.form_submit_button("Save Food Record")

    if submitted:

        if prepared_input <= 0:
            st.error("Please enter a valid amount of food prepared.")

        elif consumed_input > prepared_input:
            st.error("Food consumed cannot exceed food prepared.")

        else:
            wasted_input = prepared_input - consumed_input

            new_record = pd.DataFrame([{
                "Date": str(date),
                "Food Prepared": prepared_input,
                "Food Consumed": consumed_input,
                "Food Wasted": wasted_input
            }])

            updated_data = pd.concat(
                [df, new_record],
                ignore_index=True
            )

            updated_data.to_csv(FILE, index=False)

            st.success("Food record saved successfully!")

            st.metric(
                "Food Wasted",
                f"{wasted_input:.1f} kg"
            )

            st.dataframe(
                updated_data,
                use_container_width=True
            )

    st.subheader("Previous Food Records")

    if not df.empty:
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No previous records available.")
        # AI PREDICTION
elif menu == "AI Prediction":

    st.header("🤖 AI Food Demand Prediction")

    if len(df) < 7:

        st.warning(
            "Please add at least 7 food records to train the AI model."
        )

    else:

        try:
            ai_data = df.copy()

            ai_data["Date"] = pd.to_datetime(
                ai_data["Date"], errors="coerce"
            )

            ai_data["Food Consumed"] = pd.to_numeric(
                ai_data["Food Consumed"], errors="coerce"
            )

            ai_data = ai_data.dropna(
                subset=["Date", "Food Consumed"]
            )

            ai_data["Day"] = ai_data["Date"].dt.day
            ai_data["Month"] = ai_data["Date"].dt.month
            ai_data["Weekday"] = ai_data["Date"].dt.weekday

            if len(ai_data) < 7:

                st.warning(
                    "At least 7 valid dated records are required."
                )

            else:
                X = ai_data[
                    ["Day", "Month", "Weekday"]
                ]

                y = ai_data["Food Consumed"]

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
                    f"Predicted food demand for tomorrow: {max(0, prediction):.2f} kg"
                )

                st.info(
                    "This is an experimental prediction. More historical data is needed for reliable results."
                )

        except Exception as e:

            st.error(f"Prediction could not be generated: {e}")


# ABOUT PAGE
elif menu == "About":

    st.header("🌱 About FoodWise AI")

    st.write("""
    FoodWise AI is an AI-powered universal food waste management system.

    It is designed for:

    - College canteens
    - Restaurants and hotels
    - Hospitals

    Main Features:

    - Food preparation tracking
    - Food consumption monitoring
    - Automatic food waste calculation
    - Food waste analytics
    - Machine learning food demand prediction

    Our mission is to reduce unnecessary food preparation
    and promote responsible food management.
    """)

    st.success(
        "Predict Food. Prevent Waste. Protect the Future."
    )

    # INVENTORY MANAGEMENT
elif menu == "Inventory Management":

    st.header("📦 Food Inventory Management")

    inventory_file = "data/inventory.csv"

    inventory_columns = [
        "Food Item",
        "Quantity (kg)",
        "Expiry Date"
    ]

    if not os.path.exists(inventory_file):
        pd.DataFrame(columns=inventory_columns).to_csv(
            inventory_file, index=False
        )

    inventory = pd.read_csv(inventory_file)

    st.subheader("Add Food Item")

    with st.form("inventory_form"):

        item = st.text_input("Food Item Name")

        quantity = st.number_input(
            "Available Quantity (kg)",
            min_value=0.0,
            step=1.0
        )

        expiry = st.date_input("Expiry Date")

        saved = st.form_submit_button("Add Inventory")

    if saved:

        if item.strip() == "" or quantity <= 0:
            st.error("Enter a food name and valid quantity.")

        else:
            new_item = pd.DataFrame([{
                "Food Item": item,
                "Quantity (kg)": quantity,
                "Expiry Date": str(expiry)
            }])

            inventory = pd.concat(
                [inventory, new_item],
                ignore_index=True
            )

            inventory.to_csv(inventory_file, index=False)

            st.success("Food item added successfully!")

            st.rerun()

    st.subheader("Current Inventory")

    if not inventory.empty:

        st.dataframe(inventory, use_container_width=True)

        st.subheader("Inventory Alerts")

        inventory["Expiry Date"] = pd.to_datetime(
            inventory["Expiry Date"], errors="coerce"
        )

        today = pd.Timestamp.now().normalize()

        for _, row in inventory.iterrows():

            if row["Expiry Date"] < today:
                st.error(f"{row['Food Item']} has expired.")

            elif row["Expiry Date"] <= today + pd.Timedelta(days=3):
                st.warning(f"{row['Food Item']} is expiring soon.")

            if row["Quantity (kg)"] <= 5:
                st.warning(f"Low stock: {row['Food Item']}")

    else:
        st.info("No inventory items added yet.")