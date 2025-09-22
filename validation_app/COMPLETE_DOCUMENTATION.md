# 📚 Complete End-to-End Documentation
## ML-Powered Validation & Cleansing Application

---

## 🎯 Table of Contents

1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Installation & Setup](#installation--setup)
4. [Configuration Guide](#configuration-guide)
5. [Data Model & Schema](#data-model--schema)
6. [Machine Learning Pipeline](#machine-learning-pipeline)
7. [User Interface Guide](#user-interface-guide)
8. [API Reference](#api-reference)
9. [Deployment Guide](#deployment-guide)
10. [Troubleshooting](#troubleshooting)
11. [Customization Guide](#customization-guide)
12. [Maintenance & Updates](#maintenance--updates)

---

## 🎯 Project Overview

### What This Application Does

The ML-Powered Validation & Cleansing Application is an advanced data quality solution that:

- **Validates Excel files** against configurable business rules
- **Uses Machine Learning** to predict missing or invalid values
- **Provides intelligent fallback strategies** when ML predictions aren't available
- **Generates comprehensive reports** with detailed issue tracking
- **Sends notifications** to stakeholders via Microsoft Teams
- **Never modifies your original data** - only suggests corrections

### Key Features

✅ **Smart Column Detection** - Automatically maps columns using fuzzy matching  
✅ **ML-Powered Predictions** - LightGBM model for effort value prediction  
✅ **Peer-Based Fallback** - Uses similar tasks for predictions when ML unavailable  
✅ **Comprehensive Validation** - Detects missing, over-limit, and invalid values  
✅ **Real-time Processing** - Handles large datasets efficiently  
✅ **Teams Integration** - Automated stakeholder notifications  
✅ **Multiple Export Formats** - Excel and CSV output options  
✅ **Audit Trail** - Complete tracking of all predictions and changes  

### Target Users

- **Data Analysts** - Need clean, validated data for analysis
- **Project Managers** - Require accurate effort tracking and reporting
- **Business Intelligence Teams** - Need reliable data for dashboards
- **Data Engineers** - Implementing data quality pipelines
- **Compliance Teams** - Ensuring data quality standards

---

## 🏗️ System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Frontend                       │
├─────────────────────────────────────────────────────────────┤
│  • File Upload Interface                                   │
│  • Column Mapping Controls                                 │
│  • ML Configuration Panel                                  │
│  • Real-time Results Display                               │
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

### Technology Stack

- **Frontend**: Streamlit 1.36.0
- **Backend**: Python 3.8+
- **ML Framework**: LightGBM 4.1.0
- **Data Processing**: pandas 2.2.2, NumPy
- **Excel Handling**: openpyxl 3.1.5
- **HTTP Requests**: requests 2.32.3
- **Configuration**: JSON-based rules engine

---

## 🚀 Installation & Setup

### Prerequisites

- **Python 3.8 or higher**
- **Windows, macOS, or Linux**
- **Minimum 4GB RAM** (8GB recommended for large files)
- **Internet connection** (for Teams notifications)

### Step 1: Download/Clone Project

```bash
# Navigate to your desired directory
cd /path/to/your/projects

# If using git
git clone <repository-url> validation_app
cd validation_app

# Or download and extract ZIP file
# Extract to: /path/to/your/projects/validation_app
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
python -c "import streamlit, pandas, lightgbm; print('✅ All dependencies installed successfully')"
```

### Step 5: Run Application

```bash
streamlit run app.py
```

The application will be available at: **http://localhost:8501**

---

## ⚙️ Configuration Guide

### 1. Basic Configuration (`rules.json`)

The main configuration file controls validation rules, column mapping, and ML parameters:

```json
{
  "validations": {
    "effortExpenses": {
      "column_candidates": [
        "effortExpenses",
        "Actual Efforts PD",
        "Actual Efforts (PD)",
        "Actual_Efforts_PD",
        "ActualEffortsPD",
        "Actual Efforts",
        "Effort per Day",
        "Daily Effort",
        "Hours per Day"
      ],
      "min_value": 0.25,
      "max_value": 30,
      "default_fallback": 7.5,
      "severity": "error",
      "message_on_missing": "Missing -> ML/peer prediction",
      "message_on_over_max": "Value > 30 -> capped and predicted",
      "message_on_under_min": "Value < 0.25 -> floored and predicted",
      "message_on_non_numeric": "Non-numeric -> replaced with prediction"
    }
  },
  "mapping_candidates": {
    "project": [
      "Project", "Project Name", "Project_ID", "Project Code", "Project ID",
      "Project Title", "Project Description"
    ],
    "project_no": [
      "Project No.", "Project Number", "Project_No", "ProjectCode",
      "Project Code", "PRJ_ID", "Project_ID"
    ],
    "pm": [
      "Project Manager", "Proj Manager", "PM", "Project_Manager",
      "Project Lead", "Program Manager"
    ],
    "manager": [
      "Manager", "People Manager", "Line Manager", "People_Manager",
      "Line_Manager", "Direct Manager"
    ],
    "task": [
      "Task Name", "Task", "Activity", "Task_Name", "Activity_Name",
      "Work Item", "Task Description"
    ],
    "first_name": [
      "First Name", "First_Name", "FirstName", "Given Name",
      "Given_Name", "Employee First Name"
    ],
    "last_name": [
      "Last Name", "Last_Name", "LastName", "Surname",
      "Family Name", "Employee Last Name"
    ],
    "function": [
      "Function", "Role", "Job Title", "Position", "Function_Name",
      "Employee Function", "Job_Role"
    ],
    "start_date": [
      "Start Date", "Start_Date", "StartDate", "Task Start",
      "Begin Date", "Task_Start_Date"
    ],
    "end_date": [
      "End Date", "End_Date", "EndDate", "Task End",
      "Finish Date", "Task_End_Date"
    ],
    "period": [
      "Period", "Time Period", "Month", "Year_Month",
      "Period_YYYY_MM", "Reporting Period"
    ],
    "cost_rate": [
      "Cost Rate", "Cost_Rate", "Rate", "Hourly Rate",
      "Daily Rate", "Cost_Per_Hour"
    ],
    "epr": [
      "EPR", "EPR (Employee Project Rate)", "Employee Project Rate",
      "Employee_Rate", "Project_Rate", "EPR_Rate"
    ],
    "effort_hours": [
      "Effort (H)", "Effort_Hours", "Total Hours", "Hours",
      "Effort Hours", "Total_Effort"
    ]
  },
  "ml_config": {
    "min_training_samples": 50,
    "confidence_threshold": 0.7,
    "fallback_methods": ["peer_based", "median", "fixed"],
    "peer_grouping_columns": ["Project", "Project Manager", "Function"],
    "feature_columns": [
      "Project", "Project Manager", "Function", "Project Category",
      "Start Date", "End Date", "Cost Rate", "EPR", "Effort (H)"
    ],
    "categorical_encoding": "label",
    "time_features": true,
    "outlier_detection": "iqr"
  },
  "output_columns": {
    "predicted_effort": "Predicted effortExpenses",
    "imputation_reason": "Imputation Reason",
    "flag": "Flag",
    "project_id": "Project ID",
    "normalized_period": "Normalized Period",
    "start_date_iso": "Start Date ISO",
    "end_date_iso": "End Date ISO"
  },
  "flag_values": {
    "ok": "OK",
    "imputed": "IMPUTED",
    "outlier": "OUTLIER"
  },
  "imputation_reasons": {
    "missing": "missing",
    "overlimit": "overlimit",
    "underlimit": "underlimit",
    "non_numeric": "non_numeric",
    "missing_required_fields": "missing_required_fields"
  }
}
```

### 2. Teams Integration (`.streamlit/secrets.toml`)

Configure Microsoft Teams notifications:

```toml
# Microsoft Teams Incoming Webhook URL
TEAMS_WEBHOOK = "https://outlook.office.com/webhook/your-webhook-url-here"

# Optional: Custom notification settings
NOTIFICATION_SETTINGS = {
    "default_recipients": ["project.managers@company.com"],
    "include_summary": true,
    "include_download_link": true
}
```

### 3. Customizing Validation Rules

To add new validation rules:

1. **Edit `rules.json`**:
```json
{
  "validations": {
    "effortExpenses": {
      // ... existing configuration
    },
    "your_new_field": {
      "column_candidates": ["Your Field", "Your_Field", "YourField"],
      "min_value": 0,
      "max_value": 100,
      "default_fallback": 50,
      "severity": "warning"
    }
  }
}
```

2. **Update the validation logic in `app.py`** (see Customization Guide)

3. **Add UI controls** for the new validation

### 4. ML Model Configuration

Adjust ML parameters in `rules.json`:

```json
{
  "ml_config": {
    "min_training_samples": 100,        // Minimum samples for training
    "confidence_threshold": 0.8,        // ML prediction confidence threshold
    "fallback_methods": ["peer_based", "median", "fixed"],
    "peer_grouping_columns": ["Project", "Project Manager", "Function"],
    "feature_columns": [
      // Add/remove features for ML training
      "Project", "Project Manager", "Function", "Project Category",
      "Start Date", "End Date", "Cost Rate", "EPR", "Effort (H)"
    ],
    "categorical_encoding": "label",    // or "onehot"
    "time_features": true,              // Extract time-based features
    "outlier_detection": "iqr"          // or "zscore"
  }
}
```

---

## 📊 Data Model & Schema

### Input Data Structure

The application expects Excel files with the following columns:

#### Required Columns
- **effortExpenses** (or similar): Target column for validation (0.25-30 range)

#### Identity & Context Columns
- **Country**: Project execution country
- **Business Unit (Project)**: Business unit or project type
- **Customer name**: Client or customer name
- **Project No.**: Unique project identifier
- **Project**: Project name or title
- **Project State**: Current project status
- **Project Country Manager**: Country-level manager
- **Project Manager**: Project manager responsible
- **Project Category**: Type of project (SAP, Cloud, etc.)

#### Task & Assignment Columns
- **SubProject Name**: Sub-project or module name
- **Task Name**: Specific task or activity
- **First Name**: Employee first name
- **Last Name**: Employee last name
- **Function**: Employee role or function

#### Financial Columns
- **Cost Rate**: Cost per hour/day
- **EPR (Employee Project Rate)**: Employee project rate
- **Effort (H)**: Total effort in hours (optional)

#### Time & Versioning Columns
- **Start Date**: Task start date (YYYY-MM-DD format)
- **End Date**: Task end date (YYYY-MM-DD format)
- **Period**: Time period (YYYY-MM format)
- **Version**: Version number

### Output Data Structure

The application generates enhanced datasets with additional columns:

#### ML Prediction Columns
- **Predicted effortExpenses**: ML/peer-based predictions
- **Imputation Reason**: Why prediction was needed (missing, overlimit, underlimit, non_numeric, missing_required_fields)
- **Flag**: Data quality status (OK, IMPUTED, OUTLIER)

#### Normalized Data Columns
- **Project ID**: Standardized project identifier
- **Normalized Period**: Standardized time format (YYYY-MM)
- **Start Date ISO**: ISO format start date
- **End Date ISO**: ISO format end date

### Data Quality Rules

#### effortExpenses Validation Rules
- **Valid Range**: 0.25 to 30
- **Missing Values**: Predicted using ML/peer analysis
- **Over-limit Values (>30)**: Capped at 30, then predicted
- **Under-limit Values (<0.25)**: Floored at 0.25, then predicted
- **Non-numeric Values**: Replaced with ML predictions
- **Missing Required Fields**: Flagged as outliers

#### Outlier Detection
- **IQR Method**: Interquartile range-based outlier detection
- **Required Field Validation**: Missing critical fields
- **Business Rule Validation**: Invalid combinations

---

## 🤖 Machine Learning Pipeline

### Feature Engineering

The ML pipeline automatically creates features from your data:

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

### Training Process

1. **Data Preparation**: Feature engineering and encoding
2. **Model Training**: LightGBM training with cross-validation
3. **Performance Evaluation**: MAE, RMSE, R² metrics
4. **Confidence Scoring**: Prediction reliability assessment
5. **Fallback Setup**: Peer-based prediction configuration

### Prediction Process

1. **Feature Extraction**: Create ML features from input data
2. **ML Prediction**: Use trained model for predictions
3. **Confidence Check**: Verify prediction reliability
4. **Fallback Application**: Use peer-based method if needed
5. **Result Validation**: Ensure predictions are within valid range

---

## 🖥️ User Interface Guide

### Main Interface

#### 1. File Upload Section
- **Upload Area**: Drag & drop or click to upload Excel files
- **File Type**: Supports .xlsx files only
- **Sheet Selection**: Choose specific worksheet from dropdown

#### 2. Column Mapping Section
- **Auto-Detection**: Automatically maps columns using fuzzy matching
- **Manual Override**: Select different columns if auto-detection fails
- **Required vs Optional**: Clear indication of required fields

#### 3. Validation Configuration
- **Validation Rules**: Toggle specific validations on/off
- **ML Settings**: Configure machine learning parameters
- **Output Options**: Choose export formats and settings

#### 4. Results Display
- **Real-time Processing**: See validation progress
- **Issue Summary**: Count of different issue types
- **Detailed Results**: Table with all validation results
- **Download Options**: Export results in various formats

#### 5. Teams Integration
- **Recipient Selection**: Choose notification recipients
- **Message Preview**: Review notification content
- **Send Notifications**: Send alerts to stakeholders

### Navigation Tips

- **Use the sidebar** for configuration options
- **Click column headers** to sort results
- **Use filters** to focus on specific issues
- **Download results** for further analysis
- **Check the logs** for detailed processing information

---

## 🔧 Customization Guide

### Adding New Validation Rules

#### Step 1: Update Configuration
Edit `rules.json` to add new validation rules:

```json
{
  "validations": {
    "effortExpenses": {
      // ... existing configuration
    },
    "cost_rate_validation": {
      "column_candidates": ["Cost Rate", "Cost_Rate", "Rate"],
      "min_value": 0,
      "max_value": 200,
      "default_fallback": 50,
      "severity": "warning"
    }
  }
}
```

#### Step 2: Implement Validation Logic
Add validation function in `app.py`:

```python
def validate_cost_rate(df, cost_col, min_val=0, max_val=200, default_val=50):
    """Validate cost rate column."""
    issues = []
    for idx, val in df[cost_col].items():
        reason = None
        suggested = None
        
        if pd.isna(val):
            reason = "missing"
            suggested = default_val
        else:
            try:
                v = float(val)
                if v < min_val:
                    reason = "underlimit"
                    suggested = min_val
                elif v > max_val:
                    reason = "overlimit"
                    suggested = max_val
            except:
                reason = "non_numeric"
                suggested = default_val
        
        if reason:
            issues.append({
                "row_index": idx,
                "OriginalValue": val,
                "SuggestedValue": suggested,
                "Reason": reason
            })
    
    return pd.DataFrame(issues)
```

#### Step 3: Add UI Controls
Add Streamlit controls for the new validation:

```python
# In the validation section
run_cost_rate = st.checkbox("Cost Rate Validation", value=True,
                           help="Validate cost rate values (0-200 range)")

if run_cost_rate:
    rules = CFG["validations"]["cost_rate_validation"]
    cost_issues = validate_cost_rate(
        df, cost_col, 
        min_val=rules["min_value"],
        max_val=rules["max_value"],
        default_val=rules["default_fallback"]
    )
    # Display results...
```

### Customizing ML Features

#### Add New Features
Update the feature engineering section:

```python
def create_custom_features(df):
    """Create custom features for ML training."""
    # Add your custom feature engineering here
    df['custom_feature_1'] = df['Cost Rate'] / df['EPR']
    df['custom_feature_2'] = df['Task Duration'] * df['Priority']
    return df
```

#### Modify ML Parameters
Update `ml_config` in `rules.json`:

```json
{
  "ml_config": {
    "min_training_samples": 100,
    "confidence_threshold": 0.8,
    "feature_columns": [
      "Project", "Project Manager", "Function",
      "custom_feature_1", "custom_feature_2"
    ]
  }
}
```

### Adding New Output Formats

#### Custom Export Function
```python
def export_to_custom_format(df, filename):
    """Export results in custom format."""
    # Implement your custom export logic
    with open(filename, 'w') as f:
        # Your custom formatting
        pass
```

#### Add Export Button
```python
if st.button("Export Custom Format"):
    custom_data = export_to_custom_format(issues_df, "custom_export.txt")
    st.download_button("Download Custom Format", custom_data, "custom_export.txt")
```

---

## 🚀 Deployment Guide

### Local Deployment

#### Development Environment
```bash
# Clone repository
git clone <repository-url> validation_app
cd validation_app

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

#### Production Environment
```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install python3-pip python3-venv

# Create application directory
sudo mkdir -p /opt/validation_app
sudo chown $USER:$USER /opt/validation_app

# Deploy application
cp -r validation_app/* /opt/validation_app/
cd /opt/validation_app

# Create systemd service
sudo nano /etc/systemd/system/validation-app.service
```

### Docker Deployment

#### Create Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

#### Build and Run
```bash
# Build image
docker build -t validation-app .

# Run container
docker run -p 8501:8501 validation-app
```

### Cloud Deployment

#### AWS EC2
1. **Launch EC2 instance** (t3.medium or larger)
2. **Install Docker** and dependencies
3. **Deploy application** using Docker
4. **Configure security groups** for port 8501
5. **Set up domain** and SSL certificate

#### Azure Container Instances
1. **Create container registry**
2. **Build and push** Docker image
3. **Deploy container instance**
4. **Configure networking** and security

#### Google Cloud Run
1. **Build and push** to Google Container Registry
2. **Deploy to Cloud Run**
3. **Configure domain** and authentication

### Environment Variables

Create `.env` file for production:

```env
# Application settings
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Teams integration
TEAMS_WEBHOOK_URL=https://outlook.office.com/webhook/...

# ML settings
ML_CONFIDENCE_THRESHOLD=0.7
ML_MIN_TRAINING_SAMPLES=50

# Logging
LOG_LEVEL=INFO
LOG_FILE=/var/log/validation_app.log
```

---

## 🔍 Troubleshooting

### Common Issues

#### 1. "Module not found" errors
**Problem**: Python modules not found
**Solution**:
```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt

# Check Python path
which python
```

#### 2. Excel file upload issues
**Problem**: Cannot read Excel files
**Solution**:
- Ensure file is .xlsx format (not .xls)
- Check file size (recommended < 10MB)
- Verify file is not corrupted
- Try with sample data first

#### 3. Teams notifications not working
**Problem**: Teams webhook not sending messages
**Solution**:
- Check webhook URL in `.streamlit/secrets.toml`
- Verify webhook is active in Teams
- Test webhook with curl:
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"text":"Test message"}' \
  YOUR_WEBHOOK_URL
```

#### 4. ML predictions not working
**Problem**: No ML predictions generated
**Solution**:
- Check minimum training samples (default: 50)
- Verify feature columns exist in data
- Check confidence threshold settings
- Review ML configuration in `rules.json`

#### 5. Performance issues
**Problem**: Slow processing or memory errors
**Solution**:
- Reduce file size (< 10,000 rows recommended)
- Increase system memory
- Close other applications
- Use smaller datasets for testing

### Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)

# Add to app.py
st.set_option('deprecation.showPyplotGlobalUse', False)
```

### Log Files

Check application logs:
- **Streamlit logs**: Console output
- **Error logs**: st.error() messages
- **Debug info**: st.write() for debugging

---

## 🔧 Maintenance & Updates

### Regular Maintenance Tasks

#### Weekly
- **Check application logs** for errors
- **Monitor performance** metrics
- **Review Teams notifications** success rate
- **Test with sample data** to ensure functionality

#### Monthly
- **Update dependencies**:
```bash
pip list --outdated
pip install --upgrade package_name
```
- **Review ML model performance**
- **Update validation rules** if needed
- **Backup configuration files**

#### Quarterly
- **Retrain ML models** with new data
- **Review and update** column mapping candidates
- **Performance optimization** review
- **Security updates** and patches

### Updating the Application

#### Code Updates
```bash
# Pull latest changes
git pull origin main

# Update dependencies
pip install -r requirements.txt

# Restart application
pkill -f streamlit
streamlit run app.py
```

#### Configuration Updates
1. **Edit `rules.json`** for new validation rules
2. **Update `.streamlit/secrets.toml`** for new settings
3. **Restart application** to apply changes

#### ML Model Updates
1. **Collect new training data**
2. **Retrain models** with updated data
3. **Validate performance** metrics
4. **Deploy updated models**

### Monitoring

#### Key Metrics to Track
- **Processing time** per file
- **Prediction accuracy** rates
- **Error rates** and types
- **User adoption** and usage
- **System performance** metrics

#### Alerting
Set up alerts for:
- **High error rates** (>5%)
- **Slow processing** (>60 seconds)
- **Memory usage** (>80%)
- **Failed Teams notifications**

### Backup Strategy

#### Configuration Backup
```bash
# Backup configuration files
cp rules.json rules.json.backup
cp .streamlit/secrets.toml .streamlit/secrets.toml.backup
```

#### Data Backup
- **No persistent data** stored (in-memory only)
- **Backup uploaded files** if needed
- **Export validation results** regularly

---

## 📞 Support & Resources

### Getting Help

1. **Check this documentation** first
2. **Review troubleshooting** section
3. **Check application logs** for errors
4. **Test with sample data** to isolate issues

### Additional Resources

- **Streamlit Documentation**: https://docs.streamlit.io/
- **LightGBM Documentation**: https://lightgbm.readthedocs.io/
- **pandas Documentation**: https://pandas.pydata.org/docs/
- **Microsoft Teams Webhooks**: https://docs.microsoft.com/en-us/microsoftteams/platform/webhooks-and-connectors

### Contributing

To contribute improvements:
1. **Fork the repository**
2. **Create feature branch**
3. **Make changes** and test thoroughly
4. **Submit pull request** with description
5. **Update documentation** as needed

---

## 📄 License & Legal

This project is provided as-is for internal use. Modify and extend according to your organization's needs.

### Data Privacy
- **No data persistence** - files processed in memory only
- **No external transmission** - data stays on your system
- **Secure processing** - temporary files cleaned up automatically
- **Audit trail** - complete logging of all operations

### Compliance
- **GDPR compliant** - no personal data stored
- **Data retention** - no data retention beyond processing
- **Access control** - implement as needed for your environment
- **Audit requirements** - complete operation logging

---

*This documentation is comprehensive and covers all aspects of the ML-Powered Validation & Cleansing Application. Keep it updated as you make changes to the system.*
