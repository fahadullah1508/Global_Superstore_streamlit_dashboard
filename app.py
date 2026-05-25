import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title='Global Superstore Dashboard', page_icon=':bar_chart:', layout='wide')
st.title(':bar_chart: Global Superstore Analytics Dashboard')
st.markdown('**DevelopersHub Corporation - Business Intelligence Solution**')
st.markdown('---')

@st.cache_data
def load_data():
    df = pd.read_csv('Global_Superstore2.csv', encoding='latin-1')
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Order Year'] = df['Order Date'].dt.year
    df['Order Month'] = df['Order Date'].dt.month
    if 'Postal Code' in df.columns:
        df = df.drop('Postal Code', axis=1)
    return df

df = load_data()

# Sidebar filters
st.sidebar.header(':filter: Filters')
regions = ['All'] + sorted(df['Region'].unique().tolist())
selected_region = st.sidebar.selectbox('Select Region:', regions)
categories = ['All'] + sorted(df['Category'].unique().tolist())
selected_category = st.sidebar.selectbox('Select Category:', categories)
subcategories = ['All']
if selected_category != 'All':
    subcategories += sorted(df[df['Category'] == selected_category]['Sub-Category'].unique().tolist())
else:
    subcategories += sorted(df['Sub-Category'].unique().tolist())
selected_subcategory = st.sidebar.selectbox('Select Sub-Category:', subcategories)
years = ['All'] + sorted(df['Order Year'].unique().tolist())
selected_year = st.sidebar.selectbox('Select Year:', years)

filtered_df = df.copy()
if selected_region != 'All':
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]
if selected_category != 'All':
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]
if selected_subcategory != 'All':
    filtered_df = filtered_df[filtered_df['Sub-Category'] == selected_subcategory]
if selected_year != 'All':
    filtered_df = filtered_df[filtered_df['Order Year'] == selected_year]

# KPI Cards
st.subheader(':chart_with_upwards_trend: Key Performance Indicators')
col1, col2, col3, col4 = st.columns(4)
with col1:
    total_sales = filtered_df['Sales'].sum()
    st.metric('Total Sales', f'${total_sales:,.0f}')
with col2:
    total_profit = filtered_df['Profit'].sum()
    st.metric('Total Profit', f'${total_profit:,.0f}')
with col3:
    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
    st.metric('Profit Margin', f'{profit_margin:.1f}%')
with col4:
    total_orders = filtered_df['Order ID'].nunique()
    st.metric('Total Orders', f'{total_orders:,}')

st.markdown('---')

col1, col2 = st.columns(2)
with col1:
    st.subheader(':bar_chart: Sales by Category')
    cat_sales = filtered_df.groupby('Category')['Sales'].sum().reset_index()
    fig = px.pie(cat_sales, values='Sales', names='Category', hole=0.4)
    st.plotly_chart(fig, use_container_width=True)
with col2:
    st.subheader(':chart_with_upwards_trend: Monthly Sales Trend')
    monthly_sales = filtered_df.groupby(filtered_df['Order Date'].dt.to_period('M'))['Sales'].sum().reset_index()
    monthly_sales['Order Date'] = monthly_sales['Order Date'].dt.to_timestamp()
    fig = px.line(monthly_sales, x='Order Date', y='Sales', markers=True)
    st.plotly_chart(fig, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    st.subheader(':world_map: Sales by Region')
    region_sales = filtered_df.groupby('Region').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    fig = px.bar(region_sales, x='Region', y='Sales', color='Profit')
    st.plotly_chart(fig, use_container_width=True)
with col4:
    st.subheader(':busts_in_silhouette: Sales by Segment')
    segment_sales = filtered_df.groupby('Segment')['Sales'].sum().reset_index()
    fig = px.bar(segment_sales, x='Segment', y='Sales', color='Segment')
    st.plotly_chart(fig, use_container_width=True)

st.markdown('---')
st.subheader(':trophy: Top 5 Customers by Sales')
top_customers = filtered_df.groupby('Customer Name').agg({'Sales': 'sum', 'Profit': 'sum', 'Order ID': 'nunique'}).rename(columns={'Order ID': 'Orders'}).sort_values('Sales', ascending=False).head(5).reset_index()
st.dataframe(top_customers, use_container_width=True)

st.markdown('---')
st.subheader(':package: Sub-Category Performance')
subcat_data = filtered_df.groupby('Sub-Category').agg({'Sales': 'sum', 'Profit': 'sum', 'Quantity': 'sum'}).reset_index().sort_values('Sales', ascending=False)
fig = make_subplots(rows=1, cols=2, subplot_titles=('Sales by Sub-Category', 'Profit by Sub-Category'), specs=[[{'type': 'bar'}, {'type': 'bar'}]])
fig.add_trace(go.Bar(x=subcat_data['Sub-Category'], y=subcat_data['Sales'], name='Sales', marker_color='steelblue'), row=1, col=1)
fig.add_trace(go.Bar(x=subcat_data['Sub-Category'], y=subcat_data['Profit'], name='Profit', marker_color='green'), row=1, col=2)
fig.update_layout(height=500, showlegend=False)
st.plotly_chart(fig, use_container_width=True)

st.markdown('---')
st.markdown(':copyright: 2025 DevelopersHub Corporation | Data Science Internship')
