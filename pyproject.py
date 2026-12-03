import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
from folium.plugins import HeatMap

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="Boston Crime Analytics Dashboard", layout="wide")

# 2. DATA INGESTION & DISTRICT MAPPING
@st.cache_data
def load_data():
    # Load dataset
    df = pd.read_csv('crime.csv', encoding='ISO-8859-1', low_memory=False)
    
    # DISTRICT CODE TO NAME MAPPING
    # This replaces codes like 'A1' with readable neighborhood names
    district_map = {
        'A1': 'Downtown', 
        'A15': 'Charlestown', 
        'A7': 'East Boston',
        'B2': 'Roxbury', 
        'B3': 'Mattapan', 
        'C6': 'South Boston',
        'C11': 'Dorchester', 
        'D4': 'South End', 
        'D14': 'Brighton',
        'E5': 'West Roxbury', 
        'E13': 'Jamaica Plain', 
        'E18': 'Hyde Park'
    }
    
    # Create a new column for readable District names
    df['NEIGHBORHOOD'] = df['DISTRICT'].map(district_map).fillna('Other/External')
    
    # Preprocessing
    df['OCCURRED_ON_DATE'] = pd.to_datetime(df['OCCURRED_ON_DATE'])
    # Remove rows without valid coordinates and filter for Boston area
    df = df.dropna(subset=['Lat', 'Long'])
    df = df[df['Lat'] > 40] 
    
    return df

# Load the data
try:
    df = load_data()
except FileNotFoundError:
    st.error("Error: 'crime.csv' not found. Please ensure the file is in the same folder as this script.")
    st.stop()

# 3. SIDEBAR FILTERS
st.sidebar.header("Analysis Filters")

# Filter by Year
years = sorted(df['YEAR'].unique().tolist(), reverse=True)
selected_years = st.sidebar.multiselect("Select Year(s)", years, default=years)

# Filter by Neighborhood (Actual Names instead of Codes)
neighborhoods = sorted(df['NEIGHBORHOOD'].unique().tolist())
selected_neighborhoods = st.sidebar.multiselect("Select Neighborhood(s)", neighborhoods, default=neighborhoods)

# Filter by Specific Crime Types
all_crimes = sorted(df['OFFENSE_CODE_GROUP'].unique().tolist())
top_10_crimes = df['OFFENSE_CODE_GROUP'].value_counts().head(10).index.tolist()
selected_crimes = st.sidebar.multiselect("Select Specific Crimes", all_crimes, default=top_10_crimes)

# Apply All Filters
filtered_df = df[
    (df['YEAR'].isin(selected_years)) & 
    (df['NEIGHBORHOOD'].isin(selected_neighborhoods)) &
    (df['OFFENSE_CODE_GROUP'].isin(selected_crimes))
]

# 4. MAIN DASHBOARD HEADER & METRICS
st.title("🚨 Boston Crime Incident Analytics")
st.markdown(f"Currently visualizing **{len(filtered_df):,}** incidents based on your selections.")

# KPI Metrics
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Incidents", f"{len(filtered_df):,}")
m2.metric("Top Neighborhood", filtered_df['NEIGHBORHOOD'].mode()[0] if not filtered_df.empty else "N/A")
m3.metric("Peak Crime Hour", f"{int(filtered_df['HOUR'].mode()[0])}:00" if not filtered_df.empty else "N/A")
m4.metric("Most Active Day", filtered_df['DAY_OF_WEEK'].mode()[0] if not filtered_df.empty else "N/A")

st.divider()

# 5. VISUALIZATION ROW 1: BAR CHART & PIE CHART
col1, col2 = st.columns([2, 1]) # Column 1 is twice as wide as Column 2

with col1:
    st.subheader("📊 Temporal Trends: Incidents by Hour")
    if not filtered_df.empty:
        hour_counts = filtered_df['HOUR'].value_counts().sort_index().reset_index()
        hour_counts.columns = ['Hour', 'Count']
        fig_hour = px.bar(hour_counts, x='Hour', y='Count', color='Count', 
                         color_continuous_scale='Viridis', template="plotly_white")
        st.plotly_chart(fig_hour, use_container_width=True)

with col2:
    st.subheader("🍰 Crime Type Proportion")
    if not filtered_df.empty:
        pie_data = filtered_df['OFFENSE_CODE_GROUP'].value_counts().reset_index()
        pie_data.columns = ['Type', 'Count']
        # Show top 5 in pie for clarity if list is too long
        fig_pie = px.pie(pie_data.head(10), values='Count', names='Type', 
                         hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
        fig_pie.update_layout(showlegend=False)
        st.plotly_chart(fig_pie, use_container_width=True)

# 6. VISUALIZATION ROW 2: INTERACTIVE HOTSPOT MAP
st.subheader("📍 Geospatial Crime Hotspots")
if not filtered_df.empty:
    # Use a sample of 12,000 points to keep the map fast
    map_sample = filtered_df.sample(min(len(filtered_df), 12000))
    
    # Center map on Boston
    m = folium.Map(location=[42.3601, -71.0589], zoom_start=12, tiles='CartoDB dark_matter')
    
    # Create HeatMap data
    heat_data = [[row['Lat'], row['Long']] for index, row in map_sample.iterrows()]
    HeatMap(heat_data, radius=10, blur=15).add_to(m)
    
    # Render with corrected width parameter
    st_folium(m, width="stretch", height=500)
else:
    st.warning("Adjust your filters to see results on the map.")

# 7. DATA EXPLORER (EXPANDABLE)
with st.expander("🔍 View Raw Incident Data (First 100 Rows)"):
    st.dataframe(filtered_df.head(100), use_container_width=True)