# 🔧 Configuration Examples & Templates

## Complete Configuration Templates

### 1. Basic Configuration Template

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
    "pm": [
      "Project Manager", "Proj Manager", "PM", "Project_Manager",
      "Project Lead", "Program Manager"
    ],
    "manager": [
      "Manager", "People Manager", "Line Manager", "People_Manager",
      "Line_Manager", "Direct Manager"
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
  }
}
```

### 2. Advanced Multi-Field Configuration

```json
{
  "validations": {
    "effortExpenses": {
      "column_candidates": [
        "effortExpenses", "Actual Efforts PD", "Actual Efforts (PD)"
      ],
      "min_value": 0.25,
      "max_value": 30,
      "default_fallback": 7.5,
      "severity": "error"
    },
    "cost_rate": {
      "column_candidates": [
        "Cost Rate", "Cost_Rate", "Rate", "Hourly Rate", "Daily Rate"
      ],
      "min_value": 0,
      "max_value": 200,
      "default_fallback": 50,
      "severity": "warning"
    },
    "epr": {
      "column_candidates": [
        "EPR", "EPR (Employee Project Rate)", "Employee Project Rate"
      ],
      "min_value": 0,
      "max_value": 150,
      "default_fallback": 40,
      "severity": "warning"
    }
  },
  "mapping_candidates": {
    "project": ["Project", "Project Name", "Project_ID"],
    "pm": ["Project Manager", "Proj Manager", "PM"],
    "manager": ["Manager", "People Manager", "Line Manager"],
    "task": ["Task Name", "Task", "Activity"],
    "first_name": ["First Name", "First_Name", "FirstName"],
    "last_name": ["Last Name", "Last_Name", "LastName"],
    "function": ["Function", "Role", "Job Title"],
    "start_date": ["Start Date", "Start_Date", "StartDate"],
    "end_date": ["End Date", "End_Date", "EndDate"],
    "period": ["Period", "Time Period", "Month"],
    "cost_rate": ["Cost Rate", "Cost_Rate", "Rate"],
    "epr": ["EPR", "EPR (Employee Project Rate)", "Employee Project Rate"],
    "effort_hours": ["Effort (H)", "Effort_Hours", "Total Hours"]
  },
  "ml_config": {
    "min_training_samples": 100,
    "confidence_threshold": 0.8,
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
    "predicted_cost_rate": "Predicted Cost Rate",
    "predicted_epr": "Predicted EPR",
    "imputation_reason": "Imputation Reason",
    "flag": "Flag",
    "project_id": "Project ID",
    "normalized_period": "Normalized Period",
    "start_date_iso": "Start Date ISO",
    "end_date_iso": "End Date ISO"
  }
}
```

### 3. Industry-Specific Configurations

#### Healthcare Industry
```json
{
  "validations": {
    "patient_hours": {
      "column_candidates": [
        "Patient Hours", "Patient_Hours", "Hours per Patient", "Patient Time"
      ],
      "min_value": 0.5,
      "max_value": 24,
      "default_fallback": 8,
      "severity": "error"
    },
    "treatment_cost": {
      "column_candidates": [
        "Treatment Cost", "Treatment_Cost", "Cost per Treatment"
      ],
      "min_value": 0,
      "max_value": 10000,
      "default_fallback": 500,
      "severity": "warning"
    }
  },
  "mapping_candidates": {
    "patient_id": ["Patient ID", "Patient_ID", "PatientNumber"],
    "doctor": ["Doctor", "Physician", "Doctor Name"],
    "department": ["Department", "Dept", "Medical Department"],
    "treatment": ["Treatment", "Procedure", "Treatment Type"],
    "diagnosis": ["Diagnosis", "Diagnosis Code", "ICD Code"]
  }
}
```

#### Manufacturing Industry
```json
{
  "validations": {
    "production_hours": {
      "column_candidates": [
        "Production Hours", "Production_Hours", "Hours per Unit"
      ],
      "min_value": 0.1,
      "max_value": 48,
      "default_fallback": 8,
      "severity": "error"
    },
    "quality_score": {
      "column_candidates": [
        "Quality Score", "Quality_Score", "Quality Rating"
      ],
      "min_value": 0,
      "max_value": 100,
      "default_fallback": 85,
      "severity": "warning"
    }
  },
  "mapping_candidates": {
    "product_id": ["Product ID", "Product_ID", "SKU"],
    "line_manager": ["Line Manager", "Production Manager", "Supervisor"],
    "shift": ["Shift", "Shift Type", "Work Shift"],
    "machine": ["Machine", "Machine ID", "Equipment"],
    "batch": ["Batch", "Batch Number", "Lot Number"]
  }
}
```

#### Financial Services
```json
{
  "validations": {
    "processing_time": {
      "column_candidates": [
        "Processing Time", "Processing_Time", "Time per Transaction"
      ],
      "min_value": 0.1,
      "max_value": 60,
      "default_fallback": 5,
      "severity": "error"
    },
    "transaction_amount": {
      "column_candidates": [
        "Transaction Amount", "Amount", "Transaction_Amount"
      ],
      "min_value": 0,
      "max_value": 1000000,
      "default_fallback": 1000,
      "severity": "warning"
    }
  },
  "mapping_candidates": {
    "account_id": ["Account ID", "Account_ID", "Account Number"],
    "analyst": ["Analyst", "Financial Analyst", "Processor"],
    "department": ["Department", "Dept", "Business Unit"],
    "transaction_type": ["Transaction Type", "Type", "Transaction_Type"],
    "currency": ["Currency", "Currency Code", "CCY"]
  }
}
```

### 4. Teams Integration Templates

#### Basic Teams Configuration
```toml
# .streamlit/secrets.toml
TEAMS_WEBHOOK = "https://outlook.office.com/webhook/your-webhook-url-here"
```

#### Advanced Teams Configuration
```toml
# .streamlit/secrets.toml
TEAMS_WEBHOOK = "https://outlook.office.com/webhook/your-webhook-url-here"

# Notification settings
NOTIFICATION_SETTINGS = {
    "default_recipients": ["project.managers@company.com"],
    "include_summary": true,
    "include_download_link": true,
    "notification_frequency": "immediate"
}

# Message templates
MESSAGE_TEMPLATES = {
    "data_quality_alert": "🚨 Data Quality Alert: {project_name}",
    "validation_complete": "✅ Validation Complete: {issues_count} issues found",
    "ml_prediction_summary": "🤖 ML Predictions: {prediction_count} values predicted"
}
```

### 5. ML Configuration Examples

#### High-Accuracy Configuration
```json
{
  "ml_config": {
    "min_training_samples": 200,
    "confidence_threshold": 0.9,
    "fallback_methods": ["peer_based", "median", "fixed"],
    "peer_grouping_columns": ["Project", "Project Manager", "Function", "Project Category"],
    "feature_columns": [
      "Project", "Project Manager", "Function", "Project Category",
      "Start Date", "End Date", "Cost Rate", "EPR", "Effort (H)",
      "Business Unit", "Customer name", "Task Name"
    ],
    "categorical_encoding": "onehot",
    "time_features": true,
    "outlier_detection": "iqr",
    "cross_validation_folds": 5,
    "early_stopping_rounds": 50
  }
}
```

#### Fast-Processing Configuration
```json
{
  "ml_config": {
    "min_training_samples": 30,
    "confidence_threshold": 0.6,
    "fallback_methods": ["peer_based", "fixed"],
    "peer_grouping_columns": ["Project", "Project Manager"],
    "feature_columns": [
      "Project", "Project Manager", "Function",
      "Start Date", "End Date", "Cost Rate"
    ],
    "categorical_encoding": "label",
    "time_features": false,
    "outlier_detection": "zscore",
    "cross_validation_folds": 3,
    "early_stopping_rounds": 20
  }
}
```

#### Balanced Configuration
```json
{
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
    "outlier_detection": "iqr",
    "cross_validation_folds": 4,
    "early_stopping_rounds": 30
  }
}
```

### 6. Environment-Specific Configurations

#### Development Environment
```toml
# .streamlit/config.toml
[server]
port = 8501
address = "localhost"
headless = false

[logger]
level = "debug"

[browser]
gatherUsageStats = false
```

#### Production Environment
```toml
# .streamlit/config.toml
[server]
port = 8501
address = "0.0.0.0"
headless = true
maxUploadSize = 50

[logger]
level = "info"

[browser]
gatherUsageStats = false
```

#### Testing Environment
```toml
# .streamlit/config.toml
[server]
port = 8502
address = "localhost"
headless = true

[logger]
level = "debug"

[browser]
gatherUsageStats = false
```

### 7. Custom Validation Rules

#### Date Range Validation
```json
{
  "validations": {
    "date_range": {
      "column_candidates": ["Start Date", "End Date"],
      "min_date": "2020-01-01",
      "max_date": "2030-12-31",
      "default_fallback": "2025-01-01",
      "severity": "error"
    }
  }
}
```

#### Text Length Validation
```json
{
  "validations": {
    "project_name_length": {
      "column_candidates": ["Project", "Project Name"],
      "min_length": 3,
      "max_length": 100,
      "default_fallback": "Unnamed Project",
      "severity": "warning"
    }
  }
}
```

#### Numeric Range Validation
```json
{
  "validations": {
    "version_number": {
      "column_candidates": ["Version", "Version Number"],
      "min_value": 1,
      "max_value": 999,
      "default_fallback": 1,
      "severity": "warning"
    }
  }
}
```

### 8. Output Format Templates

#### CSV Export Configuration
```json
{
  "output_formats": {
    "csv": {
      "include_original_data": true,
      "include_predictions": true,
      "include_flags": true,
      "include_reasons": true,
      "separator": ",",
      "encoding": "utf-8"
    }
  }
}
```

#### Excel Export Configuration
```json
{
  "output_formats": {
    "excel": {
      "include_original_data": true,
      "include_predictions": true,
      "include_flags": true,
      "include_reasons": true,
      "multiple_sheets": true,
      "sheet_names": {
        "original": "Original Data",
        "predictions": "ML Predictions",
        "issues": "Validation Issues",
        "summary": "Summary Report"
      }
    }
  }
}
```

### 9. Performance Tuning Configurations

#### Memory-Optimized
```json
{
  "performance": {
    "max_rows": 5000,
    "chunk_size": 1000,
    "memory_limit": "2GB",
    "processing_timeout": 300
  }
}
```

#### Speed-Optimized
```json
{
  "performance": {
    "max_rows": 10000,
    "chunk_size": 2000,
    "memory_limit": "4GB",
    "processing_timeout": 600,
    "parallel_processing": true,
    "max_workers": 4
  }
}
```

#### Accuracy-Optimized
```json
{
  "performance": {
    "max_rows": 2000,
    "chunk_size": 500,
    "memory_limit": "8GB",
    "processing_timeout": 1200,
    "parallel_processing": false,
    "max_workers": 1
  }
}
```

### 10. Security Configurations

#### Basic Security
```toml
# .streamlit/secrets.toml
TEAMS_WEBHOOK = "https://outlook.office.com/webhook/your-webhook-url-here"

# Security settings
SECURITY = {
    "enable_authentication": false,
    "allowed_file_types": [".xlsx"],
    "max_file_size": "10MB",
    "enable_audit_logging": true
}
```

#### Advanced Security
```toml
# .streamlit/secrets.toml
TEAMS_WEBHOOK = "https://outlook.office.com/webhook/your-webhook-url-here"

# Security settings
SECURITY = {
    "enable_authentication": true,
    "auth_provider": "ldap",
    "ldap_server": "ldap://company.com",
    "allowed_file_types": [".xlsx"],
    "max_file_size": "5MB",
    "enable_audit_logging": true,
    "log_retention_days": 90,
    "enable_encryption": true
}
```

---

## 🚀 Quick Start Templates

### Template 1: Minimal Setup
```bash
# 1. Copy minimal configuration
cp rules.json rules.json.backup
# Edit rules.json with basic settings

# 2. Set up Teams (optional)
echo 'TEAMS_WEBHOOK = ""' > .streamlit/secrets.toml

# 3. Run application
streamlit run app.py
```

### Template 2: Full Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure Teams webhook
nano .streamlit/secrets.toml
# Add your Teams webhook URL

# 3. Customize validation rules
nano rules.json
# Update validation rules for your data

# 4. Test with sample data
python sample_data.py

# 5. Run application
streamlit run app.py
```

### Template 3: Production Setup
```bash
# 1. Create production environment
python -m venv .venv
source .venv/bin/activate

# 2. Install production dependencies
pip install -r requirements.txt

# 3. Configure production settings
cp .streamlit/config.toml.example .streamlit/config.toml
nano .streamlit/config.toml

# 4. Set up monitoring
# Add monitoring scripts here

# 5. Deploy application
# Add deployment scripts here
```

---

*Use these templates as starting points and customize them for your specific needs.*
