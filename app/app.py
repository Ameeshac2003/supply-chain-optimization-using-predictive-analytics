import streamlit as st

st.set_page_config(
    page_title="Supply Chain Optimization",
    page_icon="📦",
    layout="wide"
)
st.markdown("""
<style>
a[href^="#"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)



# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "🏠 Home",
        "📊 Dataset Overview",
        "📈 Demand Forecasting",
        "📦 Inventory Recommendation",
        "📉 Tableau Dashboard",
        "ℹ️ About Project"
    ]
)

if page == "🏠 Home":

    st.title("📦 Supply Chain Optimization System")
    st.markdown("## AI-Based Demand Forecasting and Inventory Recommendation")

    st.info("""
This application uses Machine Learning and Data Analytics to help businesses
forecast future product demand, optimize inventory levels, and support
better supply chain decision-making.
""")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🎯 Project Objectives")

        st.success("✔ Forecast future product demand")
        st.success("✔ Recommend inventory actions")
        st.success("✔ Improve supply chain planning")
        st.success("✔ Support business decision making")

    with col2:
        st.subheader("🛠 Technologies Used")

        st.info("🐍 Python")
        st.info("🐼 Pandas")
        st.info("🔢 NumPy")
        st.info("📈 Prophet")
        st.info("🌐 Streamlit")
        st.info("📊 Tableau")

        import pandas as pd

        df = pd.read_csv("Data/Retail_sales_data.csv")

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📄 Total Records", len(df))

    with col2:
        st.metric("📋 Total Features", len(df.columns))

    with col3:
        st.metric("🤖 ML Model", "Prophet")

    st.subheader("✨ Key Features")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.success("📊 Dataset Overview")

    with c2:
        st.success("📈 Demand Forecasting")

    with c3:
        st.success("📦 Inventory Recommendation")

    c4, c5 = st.columns(2)

    with c4:
        st.success("📉 Tableau Dashboard")

    with c5:
        st.success("🤖 Machine Learning Model")

    st.markdown("---")

    st.caption("Developed by Ameesha C | MCA (AI) Major Project")

elif page == "📊 Dataset Overview":


    import pandas as pd

    df = pd.read_csv("Data/Retail_sales_data.csv")

    st.title("📊 Dataset Overview")

    st.subheader("Dataset Information")

    st.write(f"**Dataset Name:** Retail Sales Data")

    st.write(f"**Total Records:** {df.shape[0]}")

    st.write(f"**Total Features:** {df.shape[1]}")

    st.write("**Feature Names:**")

    st.write(", ".join(df.columns))

    st.markdown("---")

    st.subheader("Dataset Preview")

    store_filter = st.selectbox(
        "Filter by Store",
        ["All"] + sorted(df["store"].unique().tolist())
    )

    if store_filter == "All":
        filtered_df = df
    else:
        filtered_df = df[df["store"] == store_filter]

    st.dataframe(filtered_df.sample(20, random_state=42))

elif page == "📈 Demand Forecasting":
    st.title("📈 Demand Forecasting")

    import pandas as pd

    forecast = pd.read_csv("Data/store_1_forecasts.csv")
    item_filter = st.selectbox(
        "Filter by Item",
        ["All"] + sorted(forecast["item"].unique().tolist())
    )

    if item_filter == "All":
        filtered_forecast = forecast
    else:
        filtered_forecast = forecast[forecast["item"] == item_filter]
    st.info("""
    This page displays the demand forecast generated using the Prophet model for Store 1.
    The model predicts future product sales based on historical sales data,
     helping businesses estimate future demand and improve inventory planning.
    """)

    st.subheader("📈 Predicted Sales Trend")

    chart_data = filtered_forecast.iloc[::30].copy()
    chart_data["ds"] = chart_data["ds"].astype(str)

    st.line_chart(chart_data.set_index("ds")["yhat"])

    st.subheader("Forecast Dataset")

    st.dataframe(filtered_forecast)

elif page == "📦 Inventory Recommendation":
    st.title("📦 Inventory Recommendation")

    import pandas as pd

    optimized_df = pd.read_csv("Data/optimized_supply_chain_data.csv")

    st.info("""
    This page displays inventory recommendations generated using the optimized supply chain dataset.
    The recommendations help businesses decide whether to increase, 
    maintain, or reduce stock levels based on predicted demand.
    """)

    st.subheader("📊 Inventory Recommendation Distribution")

    recommendation_count = (
        optimized_df["Recommendation"]
        .value_counts()
    )

    st.bar_chart(recommendation_count)
    st.subheader("Recommendation Dataset")

    recommendation_filter = st.selectbox(
        "Filter by Recommendation",
        ["All", "Increase Stock", "Maintain Stock", "Reduce Stock"]
    )

    if recommendation_filter == "All":
        filtered_df = optimized_df
    else:
        filtered_df = optimized_df[
            optimized_df["Recommendation"] == recommendation_filter
            ]

    st.dataframe(filtered_df)

elif page == "📉 Tableau Dashboard":

    st.title("📉 Tableau Dashboard")

    st.info("""
    This Tableau dashboard provides an interactive visualization of sales trends,
    demand forecasting, inventory recommendations, and overall supply chain performance.
    """)

    from pathlib import Path

    image_path = Path(__file__).parent.parent / "Tableau_dashboards" / "Screenshot 2026-07-09 202954.png"



    st.image(str(image_path),
             caption="Supply Chain Optimization Dashboard",
             use_container_width=True)

elif page == "ℹ️ About Project":

    st.title("ℹ️ About Project")

    st.markdown("""
    ## 📌 Project Overview

    This project focuses on Supply Chain Optimization using Machine Learning and Data Analytics.
    It helps businesses forecast future product demand, optimize inventory levels, and support
    data-driven decision-making through interactive dashboards.

    ---
    """)

    st.subheader("🎯 Project Objectives")

    st.markdown("""
    - Predict future product demand using Facebook Prophet.
    - Recommend inventory actions (Increase Stock, Maintain Stock, Reduce Stock).
    - Analyze sales trends using Tableau Dashboard.
    - Improve supply chain planning through data visualization.
    """)

    st.subheader("🛠 Technologies Used")

    st.markdown("""
    - Python
    - Pandas
    - NumPy
    - Prophet
    - Streamlit
    - Tableau
    """)

    st.subheader("🤖 Machine Learning Model")

    st.success("""
    Prophet Forecasting Model was used to predict future product demand
    based on historical sales data.
    """)

    st.subheader("✨ Project Features")

    st.markdown("""
    ✅ Dataset Overview

    ✅ Demand Forecasting

    ✅ Inventory Recommendation

    ✅ Tableau Dashboard

    ✅ Interactive Streamlit Web Application
    """)

    st.markdown("---")

    st.caption("Developed by Ameesha C | MCA (AI) Major Project")



