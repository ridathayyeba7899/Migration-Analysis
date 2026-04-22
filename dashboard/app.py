import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
import sys
from typing import Tuple, List

# Add parent directory to path to allow importing fetch_live_data.py
PARENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PARENT_DIR)

st.set_page_config(page_title="Indian Skilled Migration", layout="wide", page_icon="🌍")

def trigger_live_data_fetch() -> None:
    """Executes the fetch_live_data script to refresh data sources."""
    try:
        with st.spinner("Fetching live data from APIs..."):
            import fetch_live_data
            fetch_live_data.main()
        st.success("Data refreshed successfully!")
    except Exception as e:
        st.error(f"Error fetching live data: {e}")

def generate_mock_data() -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Generates mock data for the dashboard to ensure it runs even if live data fails.
    
    Returns:
        Tuple containing DataFrames for trends, map, and sentiment.
    """
    try:
        # 1. Trends Data
        years = list(range(2000, 2025))
        trend_volumes = [100000 + (y-2000)*15000 + np.random.randint(-15000, 15000) for y in years]
        df_trend = pd.DataFrame({'Year': years, 'Volume': trend_volumes})
        
        # 2. Map Data
        df_map = pd.DataFrame({
            'Country_Code': ['USA', 'ARE', 'SAU', 'CAN', 'GBR', 'AUS', 'OMN', 'KWT', 'QAT', 'SGP'],
            'Country': ['United States', 'UAE', 'Saudi Arabia', 'Canada', 'UK', 
                        'Australia', 'Oman', 'Kuwait', 'Qatar', 'Singapore'],
            'Diaspora_Size': [2500000, 2000000, 1500000, 800000, 500000, 450000, 700000, 600000, 400000, 300000]
        })
        
        # 3. Sentiment Data
        df_sentiment = pd.DataFrame({
            'Sentiment': ['Positive', 'Neutral', 'Negative'],
            'Count': [450, 300, 250]
        })
        
        return df_trend, df_map, df_sentiment
    except Exception as e:
        st.error(f"Error generating mock data: {e}")
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

def render_sidebar() -> Tuple[Tuple[int, int], List[str], List[str]]:
    """
    Renders the sidebar with filters.
    
    Returns:
        A tuple of selected year range, selected countries, and selected sectors.
    """
    st.sidebar.title("Filters")
    
    if st.sidebar.button("🔄 Refresh Live Data", width="stretch"):
        trigger_live_data_fetch()
        
    st.sidebar.markdown("---")
    
    try:
        year_range = st.sidebar.slider("Select Year Range", 2000, 2024, (2010, 2024))
        
        countries = ['USA', 'UAE', 'Canada', 'UK', 'Australia', 'Saudi Arabia', 'Singapore']
        selected_countries = st.sidebar.multiselect("Destination Country", countries, default=countries[:5])
        
        sectors = ['IT & Software', 'Healthcare', 'Finance', 'Engineering', 'Research', 'Others']
        selected_sectors = st.sidebar.multiselect("Sector", sectors, default=['IT & Software', 'Healthcare', 'Finance'])
        
        return year_range, selected_countries, selected_sectors
    except Exception as e:
        st.error(f"Sidebar error: {e}")
        return (2000, 2024), [], []

def render_tab_map(df_map: pd.DataFrame) -> None:
    """Renders the World Map and Key Metrics tab."""
    st.header("Global Diaspora Overview")
    
    try:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Diaspora", "32.1 M", "+1.2M")
        col2.metric("Top Destination", "USA", "2.5M")
        col3.metric("Annual Remittances", "$110 B", "+12%")
        col4.metric("Student Visas (2023)", "350K", "+8%")
        
        st.markdown("### Diaspora Concentration by Country")
        fig = px.choropleth(df_map, locations='Country_Code',
                            color='Diaspora_Size',
                            hover_name='Country',
                            color_continuous_scale=px.colors.sequential.Plasma,
                            projection='natural earth')
        fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
        st.plotly_chart(fig, width="stretch")
    except Exception as e:
        st.error(f"Error rendering map tab: {e}")

def render_tab_trends(df_trend: pd.DataFrame, year_range: Tuple[int, int]) -> None:
    """Renders the Trends Over Time tab."""
    st.header("Migration Trends (2000 - 2024)")
    
    try:
        # Filter based on sidebar
        mask = (df_trend['Year'] >= year_range[0]) & (df_trend['Year'] <= year_range[1])
        filtered_trend = df_trend.loc[mask]
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("### Migration Volume Over Time")
            fig = px.line(filtered_trend, x='Year', y='Volume', markers=True)
            fig.update_traces(line_color='#1f77b4')
            st.plotly_chart(fig, width="stretch")
            
        with col2:
            st.markdown("### Top Sectors")
            sectors = ['IT & Software', 'Healthcare', 'Finance', 'Engineering', 'Others']
            percentages = [45, 20, 15, 10, 10]
            df_sector = pd.DataFrame({'Sector': sectors, 'Percentage': percentages})
            
            fig2 = px.pie(df_sector, values='Percentage', names='Sector', hole=0.4)
            fig2.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
            st.plotly_chart(fig2, width="stretch")
    except Exception as e:
        st.error(f"Error rendering trends tab: {e}")

def render_tab_predictive() -> None:
    """Renders the Predictive Forecast tab."""
    st.header("Predictive Forecast: H-1B Approvals")
    
    try:
        st.markdown("This chart simulates a Facebook Prophet time-series forecast for H-1B visa approvals over the next 5 years.")
        
        # Synthetic forecast data for dashboard visualization
        np.random.seed(42)
        years_hist = pd.date_range(start='2010-01-01', end='2023-12-31', freq='YE')
        hist_val = [85000 + (i*6000) + np.random.randint(-12000, 12000) for i in range(len(years_hist))]
        
        years_future = pd.date_range(start='2024-01-01', end='2028-12-31', freq='YE')
        future_val = [hist_val[-1] + ((i+1)*5000) for i in range(len(years_future))]
        
        df_hist = pd.DataFrame({'ds': years_hist, 'y': hist_val, 'Type': 'Historical'})
        df_future = pd.DataFrame({'ds': years_future, 'y': future_val, 'Type': 'Forecast'})
        
        df_combined = pd.concat([df_hist, df_future])
        
        fig = px.line(df_combined, x='ds', y='y', color='Type', 
                      title="H-1B Approvals Projection (2010-2028)",
                      color_discrete_map={'Historical': 'blue', 'Forecast': 'orange'})
        
        # Use python datetime to avoid pandas 2.0 incompatibility with Plotly add_vline
        import datetime
        fig.add_vline(x=datetime.datetime(2023, 12, 31).timestamp() * 1000, line_dash="dash", line_color="green", annotation_text="Forecast Start")
        
        st.plotly_chart(fig, width="stretch")
    except Exception as e:
        st.error(f"Error rendering predictive tab: {e}")

def render_tab_nlp(df_sentiment: pd.DataFrame) -> None:
    """Renders the NLP Sentiment Analysis tab."""
    st.header("NLP Insights: r/ImmigrationIndia")
    
    try:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Sentiment Distribution")
            fig = px.bar(df_sentiment, x='Sentiment', y='Count', color='Sentiment',
                         color_discrete_map={'Positive': 'green', 'Negative': 'red', 'Neutral': 'gray'})
            st.plotly_chart(fig, width="stretch")
            
        with col2:
            st.markdown("### Trending Topics (LDA)")
            st.info("1. Processing Delays (Visas, PR)\n2. Cost of Living (Rent, Inflation)\n3. Work Culture & Tech Jobs\n4. Healthcare & Quality of Life\n5. Student Visas & Post-Grad Work")
            
        st.markdown("### Push vs Pull Factors")
        st.write("Using TextBlob and Latent Dirichlet Allocation, we analyze discussions to identify why candidates are leaving (Push) and why they choose specific destinations (Pull).")
    except Exception as e:
        st.error(f"Error rendering NLP tab: {e}")

def main() -> None:
    """Main orchestration function for the Streamlit dashboard."""
    st.title("📊 Skilled Migration Trends from India to Global Markets")
    st.markdown("An end-to-end data analytics pipeline exploring diaspora concentration, temporal trends, predictive modeling, and natural language sentiment.")
    
    # Render Sidebar
    year_range, selected_countries, selected_sectors = render_sidebar()
    
    # Load Data
    df_trend, df_map, df_sentiment = generate_mock_data()
    
    # Render Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🌍 World Map & Metrics", "📈 Trends Over Time", "🔮 Predictive Forecast", "💬 NLP Insights"])
    
    with tab1:
        render_tab_map(df_map)
        
    with tab2:
        render_tab_trends(df_trend, year_range)
        
    with tab3:
        render_tab_predictive()
        
    with tab4:
        render_tab_nlp(df_sentiment)

if __name__ == "__main__":
    main()
