"""
Interactive Web Interface for PI-LSTM Framework
Run with: python -m http.server, then open index.html
Or: streamlit run interface.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json

# Import the framework
import sys
sys.path.insert(0, '/home/claude')
from pi_lstm_framework import (
    SiteConfiguration,
    SyntheticDataGenerator,
    SimplePhysicsModel,
    SimpleLSTMModel,
    PerformanceMetrics,
    PILSTMPipeline
)

# ============================================================================
# PAGE CONFIG
# ============================================================================

st.set_page_config(
    page_title="PI-LSTM Framework",
    page_icon="🌡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🌡️ Physics-Informed LSTM Framework")
st.markdown("Interactive tool for ground temperature prediction with synthetic data generation")

# ============================================================================
# SIDEBAR: SITE CONFIGURATION
# ============================================================================

with st.sidebar:
    st.header("📍 Site Configuration")
    
    # Site basic info
    site_name = st.text_input("Site Name", value="My_Study_Site")
    latitude = st.number_input("Latitude (°N)", value=35.72, min_value=-90.0, max_value=90.0)
    longitude = st.number_input("Longitude (°E)", value=94.13, min_value=-180.0, max_value=180.0)
    elevation = st.number_input("Elevation (m)", value=4500, min_value=0, max_value=10000)
    
    # Measurement depths
    st.subheader("Measurement Depths")
    depths_input = st.text_input(
        "Depths (m), comma-separated",
        value="0.05,0.5,1,2,5,10,15",
        help="e.g., 0.05,0.2,0.5,1,2,5,10"
    )
    try:
        depths_m = [float(x.strip()) for x in depths_input.split(',')]
    except:
        depths_m = [0.05, 0.5, 1.0, 2.0, 5.0, 10.0, 15.0]
    
    # Time period
    st.subheader("Study Period")
    col1, col2 = st.columns(2)
    with col1:
        start_year = st.number_input("Start Year", value=2010, min_value=2000, max_value=2025)
        start_month = st.number_input("Start Month", value=1, min_value=1, max_value=12)
    with col2:
        end_year = st.number_input("End Year", value=2015, min_value=2000, max_value=2025)
        end_month = st.number_input("End Month", value=12, min_value=1, max_value=12)
    
    start_date = f"{start_year}-{start_month:02d}-01"
    end_date = f"{end_year}-{end_month:02d}-01"
    
    # Sensor specs
    st.subheader("Sensor Specifications")
    sensor_accuracy = st.number_input(
        "Sensor Accuracy (±°C)",
        value=0.1,
        min_value=0.01,
        max_value=1.0,
        step=0.01
    )
    
    description = st.text_area(
        "Site Description",
        value="Permafrost research site"
    )
    
    # Run button
    st.markdown("---")
    run_analysis = st.button("▶️ Run Analysis", use_container_width=True, type="primary")

# ============================================================================
# MAIN CONTENT AREA
# ============================================================================

if run_analysis:
    # Create site configuration
    site_config = SiteConfiguration(
        site_name=site_name,
        latitude=latitude,
        longitude=longitude,
        elevation=elevation,
        depths_m=depths_m,
        start_date=start_date,
        end_date=end_date,
        measurement_frequency='daily',
        sensor_accuracy=sensor_accuracy,
        description=description
    )
    
    # Run pipeline
    with st.spinner("⏳ Running analysis... this may take a moment"):
        pipeline = PILSTMPipeline(site_config, seed=42)
        results = pipeline.run(verbose=False)
    
    # Store in session state
    st.session_state.results = results
    st.session_state.site_config = site_config

# ============================================================================
# DISPLAY RESULTS
# ============================================================================

if 'results' in st.session_state:
    results = st.session_state.results
    site_config = st.session_state.site_config
    
    # Tabs for organization
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Overview",
        "📈 Data Visualization",
        "🎯 Performance Metrics",
        "🔧 Configuration",
        "💾 Export Data"
    ])
    
    # ========================================================================
    # TAB 1: OVERVIEW
    # ========================================================================
    
    with tab1:
        st.header(f"📍 {site_config.site_name}")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Latitude", f"{site_config.latitude}°N")
        with col2:
            st.metric("Longitude", f"{site_config.longitude}°E")
        with col3:
            st.metric("Elevation", f"{site_config.elevation} m")
        with col4:
            st.metric("# Depths", len(site_config.depths_m))
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Study Period", f"{len(results['met_data'])} days")
        with col2:
            duration = (site_config.end_date - site_config.start_date).days / 365.25
            st.metric("Duration", f"{duration:.1f} years")
        with col3:
            st.metric("Train/Test Split", "70/30")
        with col4:
            improvement = results['metrics']['improvement']
            st.metric("RMSE Improvement", f"{improvement:.1f}%")
        
        st.markdown("---")
        
        # Summary statistics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Meteorological Data Summary")
            met_df = results['met_data'].describe().round(2)
            st.dataframe(met_df)
        
        with col2:
            st.subheader("🌡️ Ground Temperature Summary")
            gt_df = results['gt_data'].iloc[:, 1:].describe().round(2)
            st.dataframe(gt_df)
    
    # ========================================================================
    # TAB 2: DATA VISUALIZATION
    # ========================================================================
    
    with tab2:
        st.header("📈 Data Visualization")
        
        # Meteorological data
        st.subheader("1. Air Temperature & Snow Depth")
        
        fig = go.Figure()
        
        met_data = results['met_data']
        fig.add_trace(go.Scatter(
            x=met_data['Date'],
            y=met_data['AirTemperature_C'],
            name='Air Temperature',
            line=dict(color='red', width=1),
            yaxis='y1'
        ))
        
        fig.add_trace(go.Bar(
            x=met_data['Date'],
            y=met_data['SnowDepth_m'],
            name='Snow Depth',
            marker=dict(color='lightblue', opacity=0.6),
            yaxis='y2'
        ))
        
        fig.update_layout(
            title="Meteorological Forcing Data",
            xaxis=dict(title="Date"),
            yaxis=dict(title="Air Temperature (°C)", side='left'),
            yaxis2=dict(title="Snow Depth (m)", overlaying='y', side='right'),
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Ground temperature time series
        st.subheader("2. Ground Temperature Profile")
        
        gt_data = results['gt_data']
        depths = site_config.depths_m
        
        fig = go.Figure()
        
        for i, depth in enumerate(depths):
            fig.add_trace(go.Scatter(
                x=gt_data['Date'],
                y=gt_data[f'Depth_{depth}m_C'],
                name=f'{depth}m depth',
                line=dict(width=1)
            ))
        
        fig.update_layout(
            title="Observed Ground Temperature at Multiple Depths",
            xaxis=dict(title="Date"),
            yaxis=dict(title="Temperature (°C)"),
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Depth profile heatmap
        st.subheader("3. Temperature Heatmap (Depth vs Time)")
        
        gt_array = gt_data.iloc[:, 1:].values
        
        fig = go.Figure(data=go.Heatmap(
            z=gt_array.T,
            x=gt_data['Date'],
            y=[f'{d}m' for d in depths],
            colorscale='RdBu_r',
            colorbar=dict(title="Temp (°C)")
        ))
        
        fig.update_layout(
            title="Ground Temperature Heatmap (Depth vs Time)",
            xaxis=dict(title="Date"),
            yaxis=dict(title="Depth"),
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # ========================================================================
    # TAB 3: PERFORMANCE METRICS
    # ========================================================================
    
    with tab3:
        st.header("🎯 Model Performance Comparison")
        
        physics_metrics = results['metrics']['physics']
        lstm_metrics = results['metrics']['lstm']
        
        # Metrics comparison
        col1, col2, col3 = st.columns(3)
        
        metrics_names = ['RMSE', 'Bias', 'R2', 'MAE']
        
        for metric_name in metrics_names:
            physics_val = physics_metrics[metric_name]
            lstm_val = lstm_metrics[metric_name]
            
            if metric_name in ['RMSE', 'MAE', 'Bias']:
                improvement = (physics_val - lstm_val) / physics_val * 100 if physics_val != 0 else 0
            else:  # R2
                improvement = (lstm_val - physics_val) / physics_val * 100 if physics_val != 0 else 0
            
            with col1 if metric_name == 'RMSE' else (col2 if metric_name == 'Bias' else col3):
                st.metric(
                    metric_name,
                    f"{lstm_val:.4f}",
                    f"{improvement:+.1f}%",
                    delta_color="inverse" if metric_name in ['RMSE', 'MAE', 'Bias'] else "normal"
                )
        
        st.markdown("---")
        
        # Detailed comparison table
        st.subheader("Detailed Metrics")
        
        comparison_df = pd.DataFrame({
            'Metric': metrics_names,
            'Physics Model': [physics_metrics[m] for m in metrics_names],
            'LSTM Model': [lstm_metrics[m] for m in metrics_names],
            'LSTM Better?': [
                '✓ Yes' if (physics_metrics[m] > lstm_metrics[m] 
                           if m in ['RMSE', 'MAE', 'Bias'] 
                           else physics_metrics[m] < lstm_metrics[m])
                else '✗ No'
                for m in metrics_names
            ]
        }).round(4)
        
        st.dataframe(comparison_df, use_container_width=True)
        
        # Prediction accuracy by depth
        st.subheader("Performance by Depth")
        
        test_slice = results['test_indices']
        gt_test = results['gt_data'].iloc[test_slice, 1:].values
        lstm_pred = results['lstm_pred']
        physics_pred = results['physics_pred']
        
        depth_results = []
        for i, depth in enumerate(depths):
            lstm_rmse = PerformanceMetrics.rmse(gt_test[:, i], lstm_pred[:, i])
            physics_rmse = PerformanceMetrics.rmse(gt_test[:, i], physics_pred[:, i])
            
            depth_results.append({
                'Depth (m)': depth,
                'Physics RMSE': physics_rmse,
                'LSTM RMSE': lstm_rmse,
                'Improvement': f"{(physics_rmse - lstm_rmse) / physics_rmse * 100:.1f}%"
            })
        
        depth_df = pd.DataFrame(depth_results)
        st.dataframe(depth_df, use_container_width=True)
        
        # Visualization
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=depth_df['Depth (m)'],
            y=depth_df['Physics RMSE'],
            name='Physics Model',
            marker_color='lightblue'
        ))
        
        fig.add_trace(go.Bar(
            x=depth_df['Depth (m)'],
            y=depth_df['LSTM RMSE'],
            name='LSTM Model',
            marker_color='lightcoral'
        ))
        
        fig.update_layout(
            title="RMSE by Depth",
            xaxis=dict(title="Depth (m)"),
            yaxis=dict(title="RMSE (°C)"),
            barmode='group',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # ========================================================================
    # TAB 4: CONFIGURATION
    # ========================================================================
    
    with tab4:
        st.header("🔧 Current Configuration")
        
        config_dict = site_config.to_dict()
        config_dict['description'] = site_config.description
        
        st.json(config_dict)
        
        st.markdown("---")
        st.info("""
        **How to update for real data:**
        
        1. **Replace synthetic data generation** in `SyntheticDataGenerator`
           - Load your actual meteorological CSV files
           - Load your actual ground temperature observations
        
        2. **Replace physics model** in `SimplePhysicsModel`
           - Integrate GIPL2, CLM4, or your preferred model
           - Use actual model code/wrapper
        
        3. **Replace LSTM** in `SimpleLSTMModel`
           - Use TensorFlow/PyTorch LSTM
           - Implement actual training with backpropagation
        
        4. **Update site configurations**
           - Change latitude, longitude, elevation for your sites
           - Adjust depths to match your measurements
           - Update date range to your study period
        """)
    
    # ========================================================================
    # TAB 5: EXPORT DATA
    # ========================================================================
    
    with tab5:
        st.header("💾 Export Results")
        
        # Export meteorological data
        st.subheader("Meteorological Data")
        met_csv = results['met_data'].to_csv(index=False)
        st.download_button(
            label="📥 Download Meteorological Data (CSV)",
            data=met_csv,
            file_name=f"{site_name}_meteorological_data.csv",
            mime="text/csv"
        )
        
        # Export ground temperature data
        st.subheader("Ground Temperature Observations")
        gt_csv = results['gt_data'].to_csv(index=False)
        st.download_button(
            label="📥 Download Ground Temperature (CSV)",
            data=gt_csv,
            file_name=f"{site_name}_ground_temperature.csv",
            mime="text/csv"
        )
        
        # Export predictions
        st.subheader("Model Predictions")
        test_slice = results['test_indices']
        
        predictions_df = pd.DataFrame(
            results['lstm_pred'],
            columns=[f'LSTM_Pred_{d}m' for d in site_config.depths_m]
        )
        predictions_df.insert(0, 'Date', results['gt_data']['Date'].iloc[test_slice].values)
        
        pred_csv = predictions_df.to_csv(index=False)
        st.download_button(
            label="📥 Download LSTM Predictions (CSV)",
            data=pred_csv,
            file_name=f"{site_name}_lstm_predictions.csv",
            mime="text/csv"
        )
        
        # Export metrics
        st.subheader("Performance Metrics")
        metrics_dict = {
            'Physics Model': results['metrics']['physics'],
            'LSTM Model': results['metrics']['lstm'],
            'RMSE Improvement (%)': results['metrics']['improvement']
        }
        
        metrics_json = json.dumps(metrics_dict, indent=2)
        st.download_button(
            label="📥 Download Metrics (JSON)",
            data=metrics_json,
            file_name=f"{site_name}_metrics.json",
            mime="application/json"
        )

else:
    st.info("""
    ### 👈 Configure your site in the sidebar and click **"Run Analysis"**
    
    This framework helps you:
    
    ✅ **Define study sites** with location, depths, and time period
    
    ✅ **Generate synthetic data** based on physical principles
    
    ✅ **Run complete PI-LSTM pipeline**:
    - Physics model simulation (GIPL2 equivalent)
    - LSTM pretraining on physics output
    - LSTM fine-tuning on observations
    - Performance evaluation
    
    ✅ **Visualize results** with interactive plots
    
    ✅ **Export data** for further analysis
    
    ### 📝 Default Configuration
    The sidebar shows a sample site (Xidatan, Qinghai-Tibet Plateau).
    You can modify all parameters or add your own sites.
    
    ### 🔄 Ready for Real Data
    Once your actual data arrives, simply:
    1. Replace the synthetic data generator with real data loaders
    2. Replace the simple physics model with GIPL2 or your model
    3. Replace the LSTM implementation with TensorFlow/PyTorch
    4. Update site configurations for your locations
    """)
