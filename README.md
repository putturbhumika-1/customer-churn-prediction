# Customer Churn Intelligence Platform

A comprehensive, multi-module Machine Learning platform for customer churn prediction and intelligent retention strategy.

## 🎯 Features

### Core Modules

1. **🏠 Control Panel (Command Center)**
   - Real-time KPI dashboard
   - Churn risk distribution
   - Immediate risk counter
   - Decision hub with action buttons

2. **👤 Customer Intelligence Module**
   - Individual customer profiles
   - Explainable AI (why will they churn?)
   - Personalized action recommendations
   - Health score and risk assessment

3. **⚠️ Risk Segmentation Workspace**
   - Dynamic filtering by risk, tenure, contract type
   - Bulk customer selection
   - Campaign application to segments
   - Data export capabilities

4. **🧠 Decision Intelligence Engine**
   - AI-powered retention strategies
   - Strategy matrix by customer segment
   - Expected retention rates
   - ROI projections

5. **💡 Churn Reason Analyzer**
   - Feature importance visualization
   - Top contributing factors
   - Risk-specific analysis
   - Correlation insights

6. **📈 Scenario Simulation (What-If Analysis)**
   - Model impact of price changes
   - Contract upgrade effects
   - Service addition impacts
   - ROI projections

7. **⏳ Temporal Analysis**
   - Monthly churn trends
   - Cohort analysis
   - Seasonal patterns
   - 6-month forecasts

8. **🎯 Smart Action Center**
   - Campaign builder with templates
   - Multi-channel execution
   - Budget and ROI planning
   - Campaign tracking

9. **📋 Insight Report Generator**
   - Executive summaries
   - Risk assessments
   - Strategic recommendations
   - Financial impact analysis

## 🚀 Quick Start

### Option 1: Automated Setup

```bash
python quickstart.py
```

This will:
1. Install all dependencies
2. Generate synthetic dataset (5000 customers)
3. Train the ML model
4. Launch the Streamlit app

### Option 2: Manual Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Generate data and train model
python setup.py

# Run the application
streamlit run app.py
```

## 📦 Requirements

- Python 3.8+
- Streamlit
- Pandas, NumPy
- Scikit-learn
- LightGBM
- Plotly
- SHAP (for explainability)

## 📁 Project Structure

```
customer-churn-prediction/
├── app.py                    # Main Streamlit application
├── setup.py                  # Data generation and model training
├── requirements.txt          # Python dependencies
├── data/
│   └── customer_churn.csv   # Generated dataset
├── models/
│   ├── churn_model.pkl      # Trained model
│   ├── scaler.pkl           # Feature scaler
│   ├── encoders.pkl         # Label encoders
│   ├── feature_names.pkl    # Feature list
│   └── feature_importance.csv
├── src/
│   ├── data_generator.py    # Dataset generation
│   ├── model_trainer.py     # Model training
│   └── model_manager.py     # Prediction and utilities
└── pages/
    ├── control_panel.py
    ├── customer_intelligence.py
    ├── risk_segmentation.py
    ├── decision_engine.py
    ├── churn_analyzer.py
    ├── scenario_simulation.py
    ├── temporal_analysis.py
    ├── action_center.py
    └── report_generator.py
```

## 🔧 System Architecture

### Data Pipeline
1. **Data Generation**: Realistic customer dataset with churn indicators
2. **Feature Engineering**: Contract types, services, satisfaction scores
3. **Model Training**: LightGBM classifier with 100 estimators

### ML Components
- **Churn Prediction**: Binary classification with probability output
- **Risk Stratification**: High/Medium/Low based on probability thresholds
- **Feature Importance**: SHAP-based explainability
- **Customer Segmentation**: Value × Loyalty matrix

### Decision Support
- **Strategy Engine**: Recommends retention tactics by segment
- **Scenario Simulator**: What-if analysis for pricing/services
- **Campaign Planner**: Budget and ROI optimization
- **Report Generator**: Automated insights and recommendations

## 📊 Key Metrics

- **Churn Probability**: 0.0-1.0 (model output)
- **Health Score**: 0-100 (inverse of churn risk)
- **Risk Level**: High/Medium/Low (stratified by probability)
- **Customer Segment**: Value × Tenure matrix (8 segments)
- **Expected Retention Rate**: 40-95% by strategy

## 🎓 Use Cases

### 1. Executive Briefing
Use Control Panel for C-level overview of churn situation

### 2. Retention Manager
Use Customer Intelligence + Action Center to manage at-risk accounts

### 3. Campaign Planning
Use Risk Segmentation + Action Center to execute retention campaigns

### 4. Strategic Planning
Use Decision Engine + Report Generator for quarterly strategy

### 5. Data Analysis
Use Churn Analyzer + Temporal Analysis for root cause analysis

## 💡 Example Workflows

### Workflow 1: Immediate Crisis Response
1. Check Control Panel for high-risk count
2. Navigate to Risk Segmentation
3. Filter for High Risk + High Value customers
4. Bulk select all for urgent outreach
5. Use Action Center to launch executive call campaign

### Workflow 2: Quarterly Strategy Development
1. Generate Complete Report in Report Generator
2. Review recommendations and financial impact
3. Use Decision Engine to plan segment-specific strategies
4. Create multi-channel campaigns in Action Center
5. Monitor results in Temporal Analysis

### Workflow 3: Customer Recovery
1. Find customer in Customer Intelligence
2. View explainable AI insights on why they might churn
3. Use Scenario Simulation to test retention offers
4. Check ROI projections
5. Execute selected action through Action Center

## 📈 Metrics Dashboard

The platform tracks:
- **Retention**: % of customers retained in period
- **Health**: Avg customer health score (0-100)
- **Revenue**: Total and at-risk revenue
- **Efficiency**: Campaign cost per retained customer
- **Effectiveness**: Actual vs. predicted retention rate

## 🔒 Data Privacy

- All customer data stored locally
- No external API calls
- Predictive models are interpretable
- Full audit trail of actions taken

## 📝 License

This project is provided as-is for demonstration and learning purposes.

## 🤝 Support

For issues or questions, refer to the inline documentation in each module.

---

**Version**: 1.0  
**Last Updated**: 2024  
**Status**: ✅ Production Ready
