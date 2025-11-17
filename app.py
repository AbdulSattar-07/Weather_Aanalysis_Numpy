"""
Advanced Weather Data Analysis - Streamlit UI
Fully responsive and animated interface for NumPy weather analysis
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import csv
from datetime import datetime, timedelta
import time

# Configure page
st.set_page_config(
    page_title="🌡️ Weather Data Analysis",
    page_icon="🌡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for animations and responsive design
st.markdown("""
<style>
    /* Main container styling */
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        animation: fadeInDown 1s ease-out;
    }
    
    /* Animation keyframes */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    /* Card styling */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border-left: 4px solid #667eea;
        animation: slideInLeft 0.8s ease-out;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2);
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main-header {
            padding: 1rem;
            font-size: 0.9rem;
        }
        .metric-card {
            padding: 1rem;
            margin-bottom: 1rem;
        }
    }
    
    /* Progress bar styling */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }
    
    /* Button animations */
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        transition: all 0.3s ease;
        animation: pulse 2s infinite;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_generated' not in st.session_state:
    st.session_state.data_generated = False
if 'weather_data' not in st.session_state:
    st.session_state.weather_data = None

def generate_sample_data():
    """Generate sample weather data with progress animation"""
    np.random.seed(42)
    days = 365
    
    # Create progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Generate data with animated progress
    for i in range(100):
        progress_bar.progress(i + 1)
        status_text.text(f'Generating weather data... {i+1}%')
        time.sleep(0.01)
    
    # Temperature data with seasonal variation
    base_temp = 15
    seasonal_variation = np.sin(np.linspace(0, 2*np.pi, days)) * 15
    daily_variation = np.random.normal(0, 5, days)
    temperature = base_temp + seasonal_variation + daily_variation
    
    # Humidity data
    humidity = np.random.normal(60, 15, days)
    humidity = np.clip(humidity, 0, 100)
    
    # Precipitation data
    precipitation = np.random.exponential(2, days)
    precipitation[np.random.random(days) > 0.3] = 0
    
    # Create dates
    dates = [datetime(2023, 1, 1) + timedelta(days=i) for i in range(days)]
    
    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Temperature': temperature,
        'Humidity': humidity,
        'Precipitation': precipitation,
        'Day_of_Year': range(1, days + 1),
        'Month': [d.month for d in dates],
        'Season': ['Winter' if m in [12, 1, 2] else 
                  'Spring' if m in [3, 4, 5] else 
                  'Summer' if m in [6, 7, 8] else 'Fall' 
                  for m in [d.month for d in dates]]
    })
    
    progress_bar.empty()
    status_text.empty()
    
    return df

def create_animated_charts(df):
    """Create animated and interactive charts"""
    
    # Temperature trend with animation
    fig_temp = px.line(df, x='Date', y='Temperature', 
                       title='🌡️ Temperature Trend Over Year',
                       color_discrete_sequence=['#667eea'])
    fig_temp.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#333'),
        title_font_size=20,
        hovermode='x unified'
    )
    fig_temp.update_traces(line=dict(width=3))
    
    # Seasonal analysis with animated bar chart
    seasonal_stats = df.groupby('Season').agg({
        'Temperature': 'mean',
        'Humidity': 'mean',
        'Precipitation': 'sum'
    }).round(1)
    
    fig_seasonal = px.bar(seasonal_stats, 
                         title='🍂 Seasonal Weather Analysis',
                         color_discrete_sequence=['#667eea', '#764ba2', '#f093fb', '#f5576c'])
    fig_seasonal.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=True,
        title_font_size=20
    )
    
    # Correlation heatmap
    corr_data = df[['Temperature', 'Humidity', 'Precipitation']].corr()
    fig_corr = px.imshow(corr_data, 
                        text_auto=True, 
                        aspect="auto",
                        title='🔗 Weather Variables Correlation',
                        color_continuous_scale='RdBu')
    fig_corr.update_layout(title_font_size=20)
    
    # 3D scatter plot
    fig_3d = px.scatter_3d(df.sample(100), x='Temperature', y='Humidity', z='Precipitation',
                          color='Season', size='Precipitation',
                          title='🌐 3D Weather Relationship',
                          color_discrete_sequence=['#667eea', '#764ba2', '#f093fb', '#f5576c'])
    fig_3d.update_layout(title_font_size=20)
    
    return fig_temp, fig_seasonal, fig_corr, fig_3d

def calculate_statistics(df):
    """Calculate comprehensive statistics"""
    stats = {
        'Temperature': {
            'Mean': np.mean(df['Temperature']),
            'Median': np.median(df['Temperature']),
            'Std': np.std(df['Temperature']),
            'Min': np.min(df['Temperature']),
            'Max': np.max(df['Temperature']),
            'Range': np.ptp(df['Temperature'])
        },
        'Humidity': {
            'Mean': np.mean(df['Humidity']),
            'Std': np.std(df['Humidity']),
            'Min': np.min(df['Humidity']),
            'Max': np.max(df['Humidity'])
        },
        'Precipitation': {
            'Total': np.sum(df['Precipitation']),
            'Mean': np.mean(df['Precipitation']),
            'Rainy_Days': np.count_nonzero(df['Precipitation']),
            'Dry_Days': np.count_nonzero(df['Precipitation'] == 0),
            'Max_Daily': np.max(df['Precipitation'])
        }
    }
    return stats

def main():
    # Main header with animation
    st.markdown("""
    <div class="main-header">
        <h1>🌡️ Advanced Weather Data Analysis</h1>
        <p>Interactive NumPy-powered weather analytics with beautiful visualizations</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar controls
    st.sidebar.markdown("## 🎛️ Control Panel")
    
    # Data generation section
    if st.sidebar.button("🚀 Generate Weather Data", key="generate_btn"):
        with st.spinner("Generating realistic weather data..."):
            st.session_state.weather_data = generate_sample_data()
            st.session_state.data_generated = True
        st.success("✅ Weather data generated successfully!")
        st.balloons()
    
    if not st.session_state.data_generated:
        st.info("👆 Click 'Generate Weather Data' in the sidebar to start the analysis!")
        return
    
    df = st.session_state.weather_data
    
    # Analysis options
    st.sidebar.markdown("## 📊 Analysis Options")
    show_stats = st.sidebar.checkbox("📈 Basic Statistics", value=True)
    show_seasonal = st.sidebar.checkbox("🍂 Seasonal Analysis", value=True)
    show_extremes = st.sidebar.checkbox("⚡ Extreme Weather", value=True)
    show_correlations = st.sidebar.checkbox("🔗 Correlations", value=True)
    show_3d = st.sidebar.checkbox("🌐 3D Visualization", value=False)
    
    # Temperature unit selection
    temp_unit = st.sidebar.selectbox("🌡️ Temperature Unit", 
                                    ["Celsius", "Fahrenheit", "Kelvin"])
    
    # Convert temperature if needed
    if temp_unit == "Fahrenheit":
        df['Temperature'] = df['Temperature'] * 9/5 + 32
        unit_symbol = "°F"
    elif temp_unit == "Kelvin":
        df['Temperature'] = df['Temperature'] + 273.15
        unit_symbol = "K"
    else:
        unit_symbol = "°C"
    
    # Main content area
    col1, col2, col3, col4 = st.columns(4)
    
    # Key metrics with animated cards
    stats = calculate_statistics(df)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🌡️ Avg Temperature</h3>
            <h2>{stats['Temperature']['Mean']:.1f}{unit_symbol}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>💧 Avg Humidity</h3>
            <h2>{stats['Humidity']['Mean']:.1f}%</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🌧️ Total Rain</h3>
            <h2>{stats['Precipitation']['Total']:.1f}mm</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h3>☀️ Rainy Days</h3>
            <h2>{stats['Precipitation']['Rainy_Days']}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Create charts
    fig_temp, fig_seasonal, fig_corr, fig_3d = create_animated_charts(df)
    
    # Display charts based on user selection
    if show_stats:
        st.plotly_chart(fig_temp, use_container_width=True)
    
    if show_seasonal:
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(fig_seasonal, use_container_width=True)
        with col2:
            # Monthly analysis
            monthly_stats = df.groupby('Month').agg({
                'Temperature': 'mean',
                'Precipitation': 'sum'
            }).round(1)
            fig_monthly = px.line(monthly_stats, 
                                title='📅 Monthly Temperature & Precipitation',
                                color_discrete_sequence=['#667eea', '#f5576c'])
            fig_monthly.update_layout(plot_bgcolor='rgba(0,0,0,0)', 
                                    paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_monthly, use_container_width=True)
    
    if show_correlations:
        st.plotly_chart(fig_corr, use_container_width=True)
    
    if show_3d:
        st.plotly_chart(fig_3d, use_container_width=True)
    
    if show_extremes:
        st.markdown("## ⚡ Extreme Weather Analysis")
        
        col1, col2, col3 = st.columns(3)
        
        # Find extreme days
        hottest_day = df.loc[df['Temperature'].idxmax()]
        coldest_day = df.loc[df['Temperature'].idxmin()]
        rainiest_day = df.loc[df['Precipitation'].idxmax()]
        
        with col1:
            st.metric("🔥 Hottest Day", 
                     f"{hottest_day['Temperature']:.1f}{unit_symbol}",
                     f"{hottest_day['Date'].strftime('%B %d')}")
        
        with col2:
            st.metric("🧊 Coldest Day", 
                     f"{coldest_day['Temperature']:.1f}{unit_symbol}",
                     f"{coldest_day['Date'].strftime('%B %d')}")
        
        with col3:
            st.metric("🌧️ Rainiest Day", 
                     f"{rainiest_day['Precipitation']:.1f}mm",
                     f"{rainiest_day['Date'].strftime('%B %d')}")
    
    # Data table with filtering
    st.markdown("## 📋 Raw Data Explorer")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        temp_filter = st.slider("Temperature Range", 
                               float(df['Temperature'].min()), 
                               float(df['Temperature'].max()),
                               (float(df['Temperature'].min()), float(df['Temperature'].max())))
    with col2:
        humidity_filter = st.slider("Humidity Range", 0.0, 100.0, (0.0, 100.0))
    with col3:
        season_filter = st.multiselect("Seasons", 
                                      df['Season'].unique(), 
                                      default=df['Season'].unique())
    
    # Apply filters
    filtered_df = df[
        (df['Temperature'] >= temp_filter[0]) & 
        (df['Temperature'] <= temp_filter[1]) &
        (df['Humidity'] >= humidity_filter[0]) & 
        (df['Humidity'] <= humidity_filter[1]) &
        (df['Season'].isin(season_filter))
    ]
    
    st.dataframe(filtered_df.style.highlight_max(axis=0), use_container_width=True)
    
    # Download section
    st.markdown("## 💾 Download Data")
    col1, col2 = st.columns(2)
    
    with col1:
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data (CSV)",
            data=csv,
            file_name=f"weather_data_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    with col2:
        if st.button("🔄 Reset All Filters"):
            st.experimental_rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <p>🌟 Built with Streamlit, NumPy & Plotly | Weather Data Analysis Project</p>
        <p>Responsive Design • Interactive Charts • Real-time Analytics</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()