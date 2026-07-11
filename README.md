# Supply Chain Optimization using Predictive Analytics

## Project Overview
This project presents an AI-based Supply Chain Optimization System designed to predict future product demand. By leveraging Facebook Prophet for time-series forecasting, the system analyzes historical sales data to generate actionable inventory recommendations (Increase Stock, Maintain Stock, or Reduce Stock). The project includes an interactive Streamlit web application and a Tableau dashboard for data visualization and business decision-making.

## Objectives
- Forecast future product demand using historical sales data.
- Improve inventory planning through predictive analytics.
- Apply business logic (a 10% buffer threshold) to generate precise inventory recommendations.
- Visualize forecasting results and trends using Tableau and Streamlit.

## Technologies Used
- **Languages & Libraries:** Python, Pandas, NumPy
- **Machine Learning:** Facebook Prophet
- **Visualization & Deployment:** Streamlit, Tableau
- **Development Tools:** Jupyter Notebook, GitHub

## Dataset Information
This project utilizes a historical retail sales dataset. To ensure optimal model performance and resource management, the predictive modeling focus was narrowed to a specific subset of the data.
- **Raw Data Scope:** 913,000 records (10 Stores, 50 Products) across 5 years (2013–2017).
- **Optimized Model Scope:** The Prophet model was specifically trained and evaluated on **Store 1** across all 50 items to generate the final forecasts.

## Machine Learning Model
**Facebook Prophet** is utilized for time-series forecasting. The model isolates historical sales trends and seasonality to predict future daily product demand, which is then passed through a custom business logic layer to generate final stocking recommendations.

## Tableau Dashboard
The interactive dashboard visualizes the core business insights, including:
- Predicted Sales Trends (Seasonality)
- Stock Recommendation Breakdown (Increase/Maintain/Reduce)
- Top 10 Items by Demand
- **View Live Dashboard:** [Supply Chain Optimization Dashboard](https://public.tableau.com/app/profile/ameesha.c4027/viz/Major_project_supply_chain/SupplyChainOptimizationDashboard)

## Streamlit Web Application
The deployed application serves as a decision-support tool for store managers, featuring:
- Dataset Overviews
- Item-specific Demand Forecasting
- Direct Inventory Recommendations based on model outputs
- **Access the Live App:** [Supply Chain Streamlit App](https://supply-chain-optimization-using-predictive-analytics-uujmukfzn.streamlit.app/)

## Author
**Ameesha C** MCA (Artificial Intelligence)  
Amrita Vishwa Vidyapeetham
