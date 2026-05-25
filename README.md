# Task 5: Interactive Business Dashboard in Streamlit

## Overview
Develop an interactive Streamlit dashboard for analyzing sales, profit, and segment-wise performance using the Global Superstore dataset.

## Objective
Create a user-friendly BI dashboard with filters, KPIs, charts, and data tables.

## Dataset
- **Source:** Global Superstore Dataset
- **Records:** ~50,000 sales transactions
- **Features:** Order details, customer info, product categories, sales, profit, discounts
- **Regions:** Central, East, South, West, etc.

## Dashboard Features
1. **Interactive Filters:**
   - Region selector
   - Category selector
   - Sub-Category selector
   - Year selector

2. **KPI Cards:**
   - Total Sales
   - Total Profit
   - Profit Margin
   - Total Orders

3. **Visualizations:**
   - Sales by Category (Pie chart)
   - Monthly Sales Trend (Line chart)
   - Sales by Region (Bar chart)
   - Sales by Segment (Bar chart)
   - Sub-Category Performance (Dual bar chart)
   - Top 5 Customers table

4. **Technology Stack:**
   - Streamlit for app framework
   - Plotly for interactive charts
   - Pandas for data manipulation

## Files
- `Task5_Streamlit_Dashboard.ipynb` - Analysis and EDA notebook
- `app.py` - Streamlit application code

## Requirements
```
pandas, numpy, matplotlib, seaborn, plotly, streamlit
```

## How to Run
1. Install dependencies: `pip install streamlit plotly`
2. Run the dashboard: `streamlit run app.py`
3. Open browser at `http://localhost:8501`

## Key Features
- Responsive layout that adapts to screen size
- Real-time filtering with instant updates
- Interactive Plotly charts with hover details
- Clean, professional design suitable for business presentations
