#!/usr/bin/env python
"""
Setup script - Generate data and train model
Run this once before starting the Streamlit app
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data_generator import generate_customer_churn_data, save_dataset
from model_trainer import train_model, save_model

def main():
    print("=" * 60)
    print("CUSTOMER CHURN INTELLIGENCE PLATFORM - SETUP")
    print("=" * 60)
    print()
    
    # Step 1: Generate Dataset
    print("📊 Step 1: Generating customer dataset...")
    print("-" * 60)
    
    df = generate_customer_churn_data(n_customers=5000)
    save_dataset(df, 'data/customer_churn.csv')
    
    print()
    
    # Step 2: Train Model
    print("🧠 Step 2: Training churn prediction model...")
    print("-" * 60)
    
    model, scaler, encoders, feature_names, importance_df = train_model(df)
    save_model(model, scaler, encoders, feature_names, importance_df)
    
    print()
    print("=" * 60)
    print("✅ SETUP COMPLETE!")
    print("=" * 60)
    print()
    print("🚀 You can now start the Streamlit application:")
    print()
    print("   streamlit run app.py")
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()
