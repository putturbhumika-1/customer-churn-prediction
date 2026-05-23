"""
Customer Churn Intelligence Platform - Main Application
Multi-module interactive platform with decision support features
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.model_manager import ChurnModelManager, categorize_customers, suggest_strategy

# Page configuration
st.set_page_config(
    page_title="Churn Intelligence Platform",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3em;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1em;
        font-weight: bold;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin: 10px 0;
    }
    .risk-high {
        color: #ff4444;
        font-weight: bold;
    }
    .risk-medium {
        color: #ffaa00;
        font-weight: bold;
    }
    .risk-low {
        color: #00aa00;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data' not in st.session_state:
    # Load dataset
    try:
        st.session_state.data = pd.read_csv('data/customer_churn.csv')
    except FileNotFoundError:
        st.error("Dataset not found. Please run the setup script first.")
        st.stop()

if 'model_manager' not in st.session_state:
    st.session_state.model_manager = None

if 'predictions' not in st.session_state:
    st.session_state.predictions = None

if 'selected_customer' not in st.session_state:
    st.session_state.selected_customer = None

if 'action_logs' not in st.session_state:
    st.session_state.action_logs = []

# Sidebar Navigation
st.sidebar.markdown("# 📊 CHURN INTELLIGENCE")
st.sidebar.markdown("---")

page_options = {
    "🏠 Control Panel": "control_panel",
    "👤 Customer Intelligence": "customer_intelligence",
    "⚠️ Risk Segmentation": "risk_segmentation",
    "🧠 Decision Engine": "decision_engine",
    "💡 Churn Analyzer": "churn_analyzer",
    "📈 Scenario Simulation": "scenario_simulation",
    "⏳ Temporal Analysis": "temporal_analysis",
    "🎯 Action Center": "action_center",
    "📋 Report Generator": "report_generator",
}

selected_page = st.sidebar.radio(
    "Navigate",
    list(page_options.keys()),
    key="page_selection"
)

st.sidebar.markdown("---")

# Model status
if st.sidebar.checkbox("Load ML Model", value=True):
    if st.session_state.model_manager is None:
        with st.sidebar.spinner("Loading model..."):
            try:
                st.session_state.model_manager = ChurnModelManager('models')
                
                # Generate predictions for all customers
                st.session_state.predictions = st.session_state.model_manager.predict_batch(
                    st.session_state.data
                )
                st.session_state.predictions = categorize_customers(st.session_state.predictions)
                
                st.sidebar.success("✅ Model loaded successfully!")
            except Exception as e:
                st.sidebar.error(f"Failed to load model: {str(e)}")
    else:
        st.sidebar.success("✅ Model ready")
else:
    st.sidebar.info("Model not loaded - some features will be unavailable")

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Total Customers:** {len(st.session_state.data)}")
if st.session_state.predictions is not None:
    high_risk = len(st.session_state.predictions[st.session_state.predictions['Risk_Level'] == 'High'])
    st.sidebar.markdown(f"**At-Risk Customers:** {high_risk}")

# Page routing
page_map = {
    "control_panel": "pages.control_panel",
    "customer_intelligence": "pages.customer_intelligence",
    "risk_segmentation": "pages.risk_segmentation",
    "decision_engine": "pages.decision_engine",
    "churn_analyzer": "pages.churn_analyzer",
    "scenario_simulation": "pages.scenario_simulation",
    "temporal_analysis": "pages.temporal_analysis",
    "action_center": "pages.action_center",
    "report_generator": "pages.report_generator",
}

# Import and run the selected page
try:
    page_module = __import__(page_map[page_options[selected_page]], fromlist=['show_page'])
    page_module.show_page()
except ImportError as e:
    st.error(f"Page not found: {str(e)}")
except Exception as e:
    st.error(f"Error loading page: {str(e)}")
    st.write("Please ensure all page files are present in the pages/ directory")
