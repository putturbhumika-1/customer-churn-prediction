#!/usr/bin/env python
"""
Quick start script - Install dependencies and run setup
"""

import subprocess
import sys
import os

def run_command(cmd, description):
    print(f"\n{'=' * 60}")
    print(f"📦 {description}...")
    print('=' * 60)
    result = subprocess.run(cmd, shell=True)
    return result.returncode == 0

def main():
    print("\n" + "=" * 60)
    print("QUICK START - CUSTOMER CHURN INTELLIGENCE PLATFORM")
    print("=" * 60)
    
    # Step 1: Install dependencies
    success = run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing dependencies"
    )
    
    if not success:
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Step 2: Generate data and train model
    success = run_command(
        f"{sys.executable} setup.py",
        "Generating data and training model"
    )
    
    if not success:
        print("❌ Failed to setup data and model")
        sys.exit(1)
    
    # Step 3: Launch Streamlit app
    print("\n" + "=" * 60)
    print("🚀 Launching Streamlit Application...")
    print("=" * 60)
    
    subprocess.run(f"streamlit run app.py", shell=True)

if __name__ == "__main__":
    main()
