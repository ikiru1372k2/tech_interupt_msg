# 🤖 ML-Powered Validation & Imputation Architecture

## Overview

This application provides advanced data validation and imputation capabilities using machine learning to predict missing or invalid `effortExpenses` values. The system combines LightGBM-based predictions with intelligent fallback strategies to ensure robust data quality.

## 🏗️ System Architecture

### Core Components

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Frontend                       │
├─────────────────────────────────────────────────────────────┤
│  • Column Mapping Interface                                │
│  • ML Configuration Panel                                  │
│  • Real-time Validation Results                            │
│  • Interactive Visualizations                              │
│  • Teams Notification System                               │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│                 Data Processing Layer                       │
├─────────────────────────────────────────────────────────────┤
│  • Smart Column Detection                                  │
│  • Data Type Validation                                    │
│  • Feature Engineering                                     │
│  • Time Feature Extraction                                 │
│  • Categorical Encoding                                    │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│                Machine Learning Pipeline                    │
├─────────────────────────────────────────────────────────────┤
│  • LightGBM Model Training                                 │
│  • Feature Selection & Engineering                         │
│  • Cross-validation & Metrics                              │
│  • Prediction Confidence Scoring                           │
│  • Fallback Strategy Management                            │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│                Validation & Imputation Engine               │
├─────────────────────────────────────────────────────────────┤
│  • Data Quality Assessment                                 │
│  • ML-based Predictions                                    │
│  • Peer-based Fallback                                     │
│  • Outlier Detection                                       │
│  • Result Flagging & Reasoning                             │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│                  Output Generation                          │
├─────────────────────────────────────────────────────────────┤
│  • Enhanced Dataset with New Columns                       │
│  • Validation Reports                                      │
│  • Performance Metrics                                     │
│  • Stakeholder Notifications                               │
└─────────────────────────────────────────────────────────────┘
```

## 📊 Data Model

### Input Columns (Original Dataset)

#### Identity & Context
- **Country**: Project execution country
- **Business Unit (Project)**: Business unit or project type
- **Customer name**: Client or customer name
- **Project No.**: Unique project identifier
- **Project**: Project name or title
- **Project State**: Current project status
- **Project Country Manager**: Country-level manager
- **Project Manager**: Project manager responsible
- **Project Category**: Type of project (SAP, Cloud, etc.)

#### Task & Assignment
- **SubProject Name**: Sub-project or module name
- **Task Name**: Specific task or activity
- **First Name**: Employee first name
- **Last Name**: Employee last name
- **Function**: Employee role or function

#### Financials
- **Cost Rate**: Cost per hour/day
- **EPR (Employee Project Rate)**: Employee project rate
- **Effort (H)**: Total effort in hours (optional)

#### Time & Versioning
- **Start Date**: Task start date
- **End Date**: Task end date
- **Period**: Time period (YYYY-MM)
- **Version**: Version number

#### Target Column
- **effortExpenses**: Actual efforts per day (0.25-30 range)

### Output Columns (Generated)

#### ML Predictions
- **Predicted effortExpenses**: ML/peer-based predictions
- **Imputation Reason**: Why prediction was needed
- **Flag**: Data quality status (OK/IMPUTED/OUTLIER)

#### Normalized Data
- **Project ID**: Standardized project identifier
- **Normalized Period**: Standardized time format (YYYY-MM)
- **Start Date ISO**: ISO format start date
- **End Date ISO**: ISO format end date

## 🤖 Machine Learning Pipeline

### Feature Engineering

#### Categorical Features
- **Project**: Label encoded
- **Project Manager**: Label encoded
- **Function**: Label encoded
- **Project Category**: Label encoded
- **Business Unit**: Label encoded

#### Time Features
- **Start/End Year, Month, Quarter**: Cyclical encoding
- **Day of Week**: Weekend flags
- **Task Duration**: Days between start and end
- **Task Type Flags**: Long/short task indicators

#### Numeric Features
- **Cost Rate**: Standardized
- **EPR**: Standardized
- **Effort (H)**: Standardized (if available)

### Model Architecture

#### Primary Model: LightGBM
```python
params = {
    'objective': 'regression',
    'metric': 'mae',
    'boosting_type': 'gbdt',
    'num_leaves': 31,
    'learning_rate': 0.05,
    'feature_fraction': 0.9,
    'bagging_fraction': 0.8,
    'bagging_freq': 5,
    'random_state': 42
}
```

#### Fallback Strategy
1. **ML Prediction**: When model confidence > threshold
2. **Peer-based**: Trimmed mean by Project/Manager/Function
3. **Default**: Fixed value (7.5)

### Validation Strategy

#### Data Quality Checks
- **Missing Values**: Detected and flagged
- **Over-limit Values**: Values > 30 capped and predicted
- **Under-limit Values**: Values < 0.25 floored and predicted
- **Non-numeric Values**: Replaced with predictions
- **Missing Required Fields**: Flagged as outliers

#### Outlier Detection
- **IQR Method**: Interquartile range-based outlier detection
- **Required Field Validation**: Missing critical fields
- **Business Rule Validation**: Invalid combinations

## 🔧 Configuration

### ML Configuration (`rules.json`)
```json
{
  "ml_config": {
    "min_training_samples": 50,
    "confidence_threshold": 0.7,
    "fallback_methods": ["peer_based", "median", "fixed"],
    "peer_grouping_columns": ["Project", "Project Manager", "Function"],
    "feature_columns": [...],
    "categorical_encoding": "label",
    "time_features": true,
    "outlier_detection": "iqr"
  }
}
```

### Validation Rules
```json
{
  "validations": {
    "effortExpenses": {
      "min_value": 0.25,
      "max_value": 30,
      "default_fallback": 7.5,
      "severity": "error"
    }
  }
}
```

## 📈 Performance Metrics

### Model Performance
- **MAE (Mean Absolute Error)**: Average prediction error
- **RMSE (Root Mean Square Error)**: Prediction error magnitude
- **R² Score**: Model fit quality
- **Confidence Score**: Prediction reliability

### Business Metrics
- **Imputation Rate**: Percentage of values predicted
- **Accuracy Rate**: Percentage of correct predictions
- **Coverage Rate**: Percentage of data processed
- **Outlier Rate**: Percentage of invalid rows

## 🔄 Workflow

### 1. Data Ingestion
- Excel file upload
- Sheet selection
- Column detection and mapping

### 2. Feature Preparation
- Data type validation
- Missing value detection
- Feature engineering
- Categorical encoding

### 3. Model Training
- Training data preparation
- LightGBM model training
- Cross-validation
- Performance evaluation

### 4. Prediction & Imputation
- ML prediction for missing/invalid values
- Fallback strategy application
- Result validation and flagging

### 5. Output Generation
- Enhanced dataset creation
- Validation report generation
- Stakeholder notification
- Downloadable results

## 🚀 Deployment

### Requirements
- Python 3.8+
- Streamlit 1.36.0+
- LightGBM 4.1.0+
- scikit-learn 1.3.0+
- pandas 2.2.2+

### Installation
```bash
pip install -r requirements.txt
streamlit run app.py
```

### Configuration
- Update `rules.json` for validation rules
- Configure Teams webhook in Streamlit secrets
- Adjust ML parameters as needed

## 🔍 Monitoring & Maintenance

### Model Monitoring
- Performance metrics tracking
- Prediction accuracy monitoring
- Feature importance analysis
- Drift detection

### Data Quality Monitoring
- Validation failure rates
- Imputation frequency
- Outlier detection rates
- Business rule compliance

### Maintenance Tasks
- Regular model retraining
- Feature engineering updates
- Validation rule refinement
- Performance optimization

## 🛡️ Security & Compliance

### Data Privacy
- No data persistence
- In-memory processing only
- Secure file handling
- No external data transmission

### Audit Trail
- Complete prediction logging
- Imputation reason tracking
- Model performance records
- User action logging

### Compliance
- GDPR compliance
- Data retention policies
- Access control
- Audit requirements

## 🔮 Future Enhancements

### Advanced ML Features
- Deep learning models
- Ensemble methods
- AutoML integration
- Real-time learning

### Enhanced Analytics
- SHAP value explanations
- Feature importance visualization
- Prediction confidence intervals
- What-if analysis

### Integration Capabilities
- API endpoints
- Database connectivity
- Real-time processing
- Cloud deployment

### Business Intelligence
- Advanced reporting
- Dashboard integration
- Trend analysis
- Predictive analytics