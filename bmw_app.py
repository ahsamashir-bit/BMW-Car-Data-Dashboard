import streamlit as st
import pandas as pd 
import numpy as np
from datetime import datetime

# Set page config
st.set_page_config(page_title="BMW Car Analysis", layout="wide", initial_sidebar_state="expanded")

# Title and description
st.title("🚗 BMW Car Data Analysis Dashboard")
st.markdown("**Comprehensive analysis of BMW vehicle inventory with detailed insights**")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('bmw.csv')
    # Clean data
    df['model'] = df['model'].str.strip()
    df['fuelType'] = df['fuelType'].str.strip()
    df['transmission'] = df['transmission'].str.strip()
    return df

df = load_data()

# ==================== SIDEBAR ====================
st.sidebar.header("📊 Filters")

# Year range filter
year_range = st.sidebar.slider("Select Year Range", 
                                int(df['year'].min()), 
                                int(df['year'].max()), 
                                (int(df['year'].min()), int(df['year'].max())))

# Model filter
models = ['All'] + sorted(df['model'].unique().tolist())
selected_model = st.sidebar.selectbox("Select Model", models)

# Fuel type filter
fuel_types = ['All'] + sorted(df['fuelType'].unique().tolist())
selected_fuel = st.sidebar.selectbox("Select Fuel Type", fuel_types)

# Price range filter
price_range = st.sidebar.slider("Select Price Range (£)", 
                                 int(df['price'].min()), 
                                 int(df['price'].max()), 
                                 (int(df['price'].min()), int(df['price'].max())))

# Apply filters
filtered_df = df[
    (df['year'] >= year_range[0]) & (df['year'] <= year_range[1]) &
    (df['price'] >= price_range[0]) & (df['price'] <= price_range[1])
]

if selected_model != 'All':
    filtered_df = filtered_df[filtered_df['model'] == selected_model]

if selected_fuel != 'All':
    filtered_df = filtered_df[filtered_df['fuelType'] == selected_fuel]

# ==================== KEY METRICS ====================
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Total Vehicles", len(filtered_df), delta=f"{len(filtered_df)/len(df)*100:.1f}%")

with col2:
    avg_price = filtered_df['price'].mean()
    st.metric("Avg Price (£)", f"£{avg_price:,.0f}", delta=f"£{avg_price - df['price'].mean():,.0f}")

with col3:
    avg_mileage = filtered_df['mileage'].mean()
    st.metric("Avg Mileage", f"{avg_mileage:,.0f}", delta=f"{avg_mileage - df['mileage'].mean():,.0f}")

with col4:
    avg_mpg = filtered_df['mpg'].mean()
    st.metric("Avg MPG", f"{avg_mpg:.1f}", delta=f"{avg_mpg - df['mpg'].mean():.1f}")

with col5:
    avg_engine = filtered_df['engineSize'].mean()
    st.metric("Avg Engine (L)", f"{avg_engine:.2f}", delta=f"{avg_engine - df['engineSize'].mean():.2f}")

# ==================== TABS ====================
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📈 Overview", "💰 Price Analysis", "⛽ Fuel & Efficiency", "🔧 Technical", "📋 Data"])

# TAB 1: OVERVIEW
with tab1:
    st.subheader("Vehicle Distribution by Model")
    st.write("Overview charts removed - Plotly library removed")

# TAB 2: PRICE ANALYSIS
with tab2:
    st.subheader("Price Analysis")
    st.write("Price analysis charts removed - Plotly library removed")

# TAB 3: FUEL & EFFICIENCY
with tab3:
    st.subheader("Fuel & Efficiency")
    st.write("Fuel and efficiency charts removed - Plotly library removed")

# TAB 4: TECHNICAL
with tab4:
    st.subheader("Technical Analysis")
    st.write("Technical charts removed - Plotly library removed")

# TAB 5: DATA TABLE
with tab5:
    st.subheader("Filtered Dataset")
    st.dataframe(filtered_df.sort_values('price', ascending=False), use_container_width=True)
    
    # Summary statistics
    st.subheader("Summary Statistics")
    st.dataframe(filtered_df.describe().T, use_container_width=True)
    
    # Download button
    csv = filtered_df.to_csv(index=False)
    st.download_button("Download Data as CSV", csv, "bmw_filtered_data.csv", "text/csv")