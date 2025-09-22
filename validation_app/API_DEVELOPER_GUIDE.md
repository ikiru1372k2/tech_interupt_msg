# 🔌 API Reference & Developer Guide

## Table of Contents
1. [API Overview](#api-overview)
2. [Core Functions](#core-functions)
3. [Data Processing Functions](#data-processing-functions)
4. [Machine Learning Functions](#machine-learning-functions)
5. [Validation Functions](#validation-functions)
6. [Utility Functions](#utility-functions)
7. [Configuration Management](#configuration-management)
8. [Error Handling](#error-handling)
9. [Testing Framework](#testing-framework)
10. [Extension Points](#extension-points)

---

## 🔌 API Overview

### Architecture
The application is built with a modular architecture that separates concerns:

```
app.py (Main Application)
├── Configuration Management
├── Data Processing Pipeline
├── Machine Learning Pipeline
├── Validation Engine
├── User Interface (Streamlit)
└── Output Generation
```

### Key Components

- **Configuration Manager**: Handles `rules.json` and secrets
- **Data Processor**: Excel file handling and column mapping
- **ML Engine**: LightGBM model training and prediction
- **Validation Engine**: Rule-based data quality checks
- **UI Controller**: Streamlit interface management
- **Output Generator**: Report and export functionality

---

## 🔧 Core Functions

### Configuration Management

#### `load_rules()`
```python
@st.cache_resource
def load_rules():
    """Load validation rules from rules.json file.
    
    Returns:
        dict: Configuration dictionary with validation rules,
              mapping candidates, and ML configuration.
    
    Raises:
        FileNotFoundError: If rules.json file is not found.
        json.JSONDecodeError: If JSON syntax is invalid.
    """
    with open("rules.json", "r", encoding="utf-8") as f:
        return json.load(f)
```

**Usage:**
```python
# Load configuration
CFG = load_rules()

# Access validation rules
effort_rules = CFG["validations"]["effortExpenses"]
min_value = effort_rules["min_value"]
max_value = effort_rules["max_value"]
```

#### `pick_col(candidates, columns)`
```python
def pick_col(candidates, columns):
    """Smart column detection using fuzzy matching.
    
    Args:
        candidates (list): List of possible column names to match.
        columns (list): List of actual column names in the dataset.
    
    Returns:
        str or None: Best matching column name, or None if no match found.
    
    Examples:
        >>> candidates = ["Project", "Project Name", "Project_ID"]
        >>> columns = ["project_name", "Project Manager", "Cost Rate"]
        >>> pick_col(candidates, columns)
        "project_name"
    """
    # Normalize column names for exact matching
    cols_norm = {c.lower().strip(): c for c in columns}
    for cand in candidates:
        key = cand.lower().strip()
        if key in cols_norm:
            return cols_norm[key]
    
    # Fuzzy matching using regex normalization
    def norm(s): return re.sub(r'[^a-z0-9]+','', s.lower())
    cols_norm2 = {norm(c): c for c in columns}
    for cand in candidates:
        k = norm(cand)
        if k in cols_norm2:
            return cols_norm2[k]
    
    return None
```

**Usage:**
```python
# Auto-detect effort column
effort_candidates = CFG["validations"]["effortExpenses"]["column_candidates"]
effort_col = pick_col(effort_candidates, df.columns)

# Auto-detect project column
project_candidates = CFG["mapping_candidates"]["project"]
project_col = pick_col(project_candidates, df.columns)
```

---

## 📊 Data Processing Functions

### Excel File Handling

#### `load_excel_file(uploaded_file, sheet_name=None)`
```python
def load_excel_file(uploaded_file, sheet_name=None):
    """Load Excel file and return DataFrame.
    
    Args:
        uploaded_file: Streamlit uploaded file object.
        sheet_name (str, optional): Specific sheet to load. If None, loads first sheet.
    
    Returns:
        tuple: (DataFrame, list of sheet names, selected sheet name)
    
    Raises:
        Exception: If file cannot be read or parsed.
    """
    try:
        xls = pd.ExcelFile(uploaded_file)
        available_sheets = xls.sheet_names
        
        if sheet_name is None:
            sheet_name = available_sheets[0]
        
        df = xls.parse(sheet_name)
        return df, available_sheets, sheet_name
        
    except Exception as e:
        raise Exception(f"Failed to read Excel file: {e}")
```

**Usage:**
```python
# Load Excel file
df, sheets, selected_sheet = load_excel_file(uploaded_file)

# Load specific sheet
df, sheets, selected_sheet = load_excel_file(uploaded_file, "Project Data")
```

### Column Mapping

#### `map_columns(df, config)`
```python
def map_columns(df, config):
    """Map dataset columns to expected field names.
    
    Args:
        df (DataFrame): Input dataset.
        config (dict): Configuration dictionary with mapping candidates.
    
    Returns:
        dict: Mapping of field names to actual column names.
    
    Example:
        >>> mapping = map_columns(df, CFG["mapping_candidates"])
        >>> print(mapping)
        {
            "project": "Project Name",
            "pm": "Project Manager",
            "effort": "Actual Efforts PD"
        }
    """
    mapping = {}
    
    for field, candidates in config.items():
        mapped_col = pick_col(candidates, df.columns)
        mapping[field] = mapped_col
    
    return mapping
```

**Usage:**
```python
# Map all columns
column_mapping = map_columns(df, CFG["mapping_candidates"])

# Access specific mappings
project_col = column_mapping.get("project")
pm_col = column_mapping.get("pm")
```

### Data Validation

#### `validate_data_types(df, column_mapping)`
```python
def validate_data_types(df, column_mapping):
    """Validate data types for mapped columns.
    
    Args:
        df (DataFrame): Input dataset.
        column_mapping (dict): Column mapping dictionary.
    
    Returns:
        dict: Validation results for each column.
    """
    validation_results = {}
    
    for field, col_name in column_mapping.items():
        if col_name and col_name in df.columns:
            validation_results[field] = {
                "column": col_name,
                "dtype": str(df[col_name].dtype),
                "null_count": df[col_name].isnull().sum(),
                "unique_count": df[col_name].nunique()
            }
    
    return validation_results
```

**Usage:**
```python
# Validate data types
validation_results = validate_data_types(df, column_mapping)

# Check specific field
effort_validation = validation_results.get("effort")
if effort_validation:
    print(f"Effort column: {effort_validation['column']}")
    print(f"Data type: {effort_validation['dtype']}")
    print(f"Null values: {effort_validation['null_count']}")
```

---

## 🤖 Machine Learning Functions

### Feature Engineering

#### `create_features(df, column_mapping)`
```python
def create_features(df, column_mapping):
    """Create ML features from raw data.
    
    Args:
        df (DataFrame): Input dataset.
        column_mapping (dict): Column mapping dictionary.
    
    Returns:
        DataFrame: Dataset with engineered features.
    """
    df_features = df.copy()
    
    # Time features
    if "start_date" in column_mapping and column_mapping["start_date"]:
        start_col = column_mapping["start_date"]
        df_features["start_date"] = pd.to_datetime(df_features[start_col])
        df_features["start_year"] = df_features["start_date"].dt.year
        df_features["start_month"] = df_features["start_date"].dt.month
        df_features["start_quarter"] = df_features["start_date"].dt.quarter
        df_features["start_dayofweek"] = df_features["start_date"].dt.dayofweek
        df_features["is_weekend"] = df_features["start_dayofweek"].isin([5, 6])
    
    if "end_date" in column_mapping and column_mapping["end_date"]:
        end_col = column_mapping["end_date"]
        df_features["end_date"] = pd.to_datetime(df_features[end_col])
        df_features["task_duration"] = (df_features["end_date"] - df_features["start_date"]).dt.days
    
    # Categorical features
    categorical_cols = ["project", "pm", "function", "project_category"]
    for col in categorical_cols:
        if col in column_mapping and column_mapping[col]:
            df_features[f"{col}_encoded"] = pd.Categorical(df_features[column_mapping[col]]).codes
    
    # Numeric features
    numeric_cols = ["cost_rate", "epr", "effort_hours"]
    for col in numeric_cols:
        if col in column_mapping and column_mapping[col]:
            df_features[f"{col}_normalized"] = (df_features[column_mapping[col]] - df_features[column_mapping[col]].mean()) / df_features[column_mapping[col]].std()
    
    return df_features
```

**Usage:**
```python
# Create features
df_features = create_features(df, column_mapping)

# Access specific features
print("Available features:", df_features.columns.tolist())
print("Time features:", [col for col in df_features.columns if 'start_' in col or 'end_' in col])
```

### Model Training

#### `train_ml_model(X, y, config)`
```python
def train_ml_model(X, y, config):
    """Train LightGBM model for effort prediction.
    
    Args:
        X (DataFrame): Feature matrix.
        y (Series): Target values.
        config (dict): ML configuration.
    
    Returns:
        tuple: (trained_model, feature_importance, performance_metrics)
    """
    import lightgbm as lgb
    from sklearn.model_selection import cross_val_score
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    
    # Prepare data
    X_train = X.fillna(0)  # Handle missing values
    y_train = y.fillna(y.median())  # Handle missing targets
    
    # LightGBM parameters
    params = {
        'objective': 'regression',
        'metric': 'mae',
        'boosting_type': 'gbdt',
        'num_leaves': 31,
        'learning_rate': 0.05,
        'feature_fraction': 0.9,
        'bagging_fraction': 0.8,
        'bagging_freq': 5,
        'random_state': 42,
        'verbose': -1
    }
    
    # Train model
    model = lgb.LGBMRegressor(**params)
    model.fit(X_train, y_train)
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='neg_mean_absolute_error')
    
    # Performance metrics
    y_pred = model.predict(X_train)
    mae = mean_absolute_error(y_train, y_pred)
    mse = mean_squared_error(y_train, y_pred)
    r2 = r2_score(y_train, y_pred)
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': X_train.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    metrics = {
        'mae': mae,
        'mse': mse,
        'rmse': np.sqrt(mse),
        'r2': r2,
        'cv_mae_mean': -cv_scores.mean(),
        'cv_mae_std': cv_scores.std()
    }
    
    return model, feature_importance, metrics
```

**Usage:**
```python
# Prepare training data
X = df_features[feature_columns]
y = df_features[target_column]

# Train model
model, importance, metrics = train_ml_model(X, y, CFG["ml_config"])

# Check performance
print(f"MAE: {metrics['mae']:.2f}")
print(f"R²: {metrics['r2']:.2f}")
print(f"CV MAE: {metrics['cv_mae_mean']:.2f} ± {metrics['cv_mae_std']:.2f}")
```

### Prediction

#### `predict_effort(model, X, config)`
```python
def predict_effort(model, X, config):
    """Predict effort values using trained model.
    
    Args:
        model: Trained LightGBM model.
        X (DataFrame): Feature matrix.
        config (dict): ML configuration.
    
    Returns:
        tuple: (predictions, confidence_scores)
    """
    # Prepare features
    X_pred = X.fillna(0)
    
    # Make predictions
    predictions = model.predict(X_pred)
    
    # Calculate confidence scores (simplified)
    # In practice, you might use prediction intervals or uncertainty quantification
    confidence_scores = np.ones(len(predictions)) * 0.8  # Placeholder
    
    return predictions, confidence_scores
```

**Usage:**
```python
# Make predictions
predictions, confidence = predict_effort(model, X_new, CFG["ml_config"])

# Apply confidence threshold
confident_predictions = predictions[confidence > CFG["ml_config"]["confidence_threshold"]]
```

---

## ✅ Validation Functions

### Core Validation

#### `validate_actual_efforts(df, actual_col, proj_col=None, pm_col=None, mgr_col=None, default_if_null=22, max_value=30)`
```python
def validate_actual_efforts(df, actual_col, proj_col=None, pm_col=None, mgr_col=None,
                            default_if_null=22, max_value=30):
    """Validate effort values and generate issue reports.
    
    Args:
        df (DataFrame): Input dataset.
        actual_col (str): Name of the effort column.
        proj_col (str, optional): Project column name.
        pm_col (str, optional): Project manager column name.
        mgr_col (str, optional): Manager column name.
        default_if_null (float): Default value for missing data.
        max_value (float): Maximum allowed value.
    
    Returns:
        DataFrame: Issues dataframe with validation results.
    """
    issues = []
    
    for idx, val in df[actual_col].items():
        reason = None
        suggested = None
        
        # Check for missing values
        try:
            is_null = pd.isna(val)
        except Exception:
            is_null = False
            
        if is_null:
            reason = "Missing_Default_22"
            suggested = default_if_null
        else:
            try:
                v = float(val)
                if v > max_value:
                    reason = "OverLimit"
                    suggested = max_value
                elif v < 0.25:
                    reason = "UnderLimit"
                    suggested = 0.25
            except Exception:
                reason = "NonNumeric"
                suggested = default_if_null
        
        if reason:
            row = {
                "row_index": idx,
                "OriginalValue": val,
                "SuggestedValue": suggested,
                "Reason": reason
            }
            
            # Add context columns if available
            if proj_col: 
                row["Project"] = df.at[idx, proj_col]
            if pm_col: 
                row["Project Manager"] = df.at[idx, pm_col]
            if mgr_col: 
                row["Manager"] = df.at[idx, mgr_col]
                
            issues.append(row)
    
    # Create issues dataframe
    cols = ["row_index", "Project", "Project Manager", "Manager", 
            "OriginalValue", "SuggestedValue", "Reason"]
    return pd.DataFrame(issues, columns=cols)
```

**Usage:**
```python
# Validate effort values
issues_df = validate_actual_efforts(
    df, 
    actual_col="effortExpenses",
    proj_col="Project",
    pm_col="Project Manager",
    mgr_col="Manager",
    default_if_null=22,
    max_value=30
)

# Check results
print(f"Found {len(issues_df)} issues")
print(issues_df.head())
```

### Custom Validation

#### `validate_custom_field(df, field_col, min_val=0, max_val=100, default_val=50)`
```python
def validate_custom_field(df, field_col, min_val=0, max_val=100, default_val=50):
    """Validate custom field with configurable rules.
    
    Args:
        df (DataFrame): Input dataset.
        field_col (str): Field column name.
        min_val (float): Minimum allowed value.
        max_val (float): Maximum allowed value.
        default_val (float): Default value for missing data.
    
    Returns:
        DataFrame: Issues dataframe with validation results.
    """
    issues = []
    
    for idx, val in df[field_col].items():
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
            except Exception:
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

**Usage:**
```python
# Validate cost rate
cost_issues = validate_custom_field(
    df, 
    field_col="Cost Rate",
    min_val=0,
    max_val=200,
    default_val=50
)

# Validate EPR
epr_issues = validate_custom_field(
    df, 
    field_col="EPR",
    min_val=0,
    max_val=150,
    default_val=40
)
```

---

## 🛠️ Utility Functions

### Data Export

#### `export_to_csv(df, filename)`
```python
def export_to_csv(df, filename):
    """Export DataFrame to CSV format.
    
    Args:
        df (DataFrame): Data to export.
        filename (str): Output filename.
    
    Returns:
        bytes: CSV data as bytes.
    """
    import io
    
    buffer = io.BytesIO()
    df.to_csv(buffer, index=False)
    buffer.seek(0)
    return buffer.getvalue()
```

**Usage:**
```python
# Export issues to CSV
csv_data = export_to_csv(issues_df, "issues.csv")

# Use with Streamlit download button
st.download_button(
    "Download Issues CSV",
    csv_data,
    "issues.csv",
    "text/csv"
)
```

#### `export_to_excel(df, filename, sheet_name="Data")`
```python
def export_to_excel(df, filename, sheet_name="Data"):
    """Export DataFrame to Excel format.
    
    Args:
        df (DataFrame): Data to export.
        filename (str): Output filename.
        sheet_name (str): Sheet name.
    
    Returns:
        bytes: Excel data as bytes.
    """
    import io
    
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name=sheet_name, index=False)
    buffer.seek(0)
    return buffer.getvalue()
```

**Usage:**
```python
# Export to Excel
excel_data = export_to_excel(issues_df, "issues.xlsx", "Validation Issues")

# Use with Streamlit download button
st.download_button(
    "Download Issues Excel",
    excel_data,
    "issues.xlsx",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
```

### Teams Integration

#### `post_to_teams(webhook_url, title, text)`
```python
def post_to_teams(webhook_url, title, text):
    """Send message to Microsoft Teams webhook.
    
    Args:
        webhook_url (str): Teams webhook URL.
        title (str): Message title.
        text (str): Message text.
    
    Returns:
        dict: Response status and details.
    """
    if not webhook_url:
        return {"ok": False, "status": 0, "text": "Webhook not configured"}
    
    payload = {
        "@type": "MessageCard",
        "@context": "https://schema.org/extensions",
        "summary": title,
        "themeColor": "0078D7",
        "title": title,
        "text": text
    }
    
    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        return {
            "ok": response.ok, 
            "status": response.status_code, 
            "text": response.text
        }
    except Exception as e:
        return {"ok": False, "status": 0, "text": str(e)}
```

**Usage:**
```python
# Send Teams notification
webhook_url = st.secrets.get("TEAMS_WEBHOOK", "")
response = post_to_teams(
    webhook_url,
    "Data Quality Alert",
    "Found 15 issues in the uploaded data."
)

if response["ok"]:
    st.success("Teams notification sent successfully!")
else:
    st.error(f"Failed to send notification: {response['text']}")
```

---

## ⚙️ Configuration Management

### Configuration Schema

#### Validation Rules Schema
```json
{
  "validations": {
    "field_name": {
      "column_candidates": ["list", "of", "possible", "column", "names"],
      "min_value": 0.25,
      "max_value": 30,
      "default_fallback": 7.5,
      "severity": "error",
      "message_on_missing": "Custom message for missing values",
      "message_on_over_max": "Custom message for over-limit values",
      "message_on_under_min": "Custom message for under-limit values",
      "message_on_non_numeric": "Custom message for non-numeric values"
    }
  }
}
```

#### ML Configuration Schema
```json
{
  "ml_config": {
    "min_training_samples": 50,
    "confidence_threshold": 0.7,
    "fallback_methods": ["peer_based", "median", "fixed"],
    "peer_grouping_columns": ["Project", "Project Manager", "Function"],
    "feature_columns": ["list", "of", "feature", "columns"],
    "categorical_encoding": "label",
    "time_features": true,
    "outlier_detection": "iqr"
  }
}
```

### Configuration Validation

#### `validate_config(config)`
```python
def validate_config(config):
    """Validate configuration schema.
    
    Args:
        config (dict): Configuration dictionary.
    
    Returns:
        tuple: (is_valid, errors)
    """
    errors = []
    
    # Check required sections
    required_sections = ["validations", "mapping_candidates", "ml_config"]
    for section in required_sections:
        if section not in config:
            errors.append(f"Missing required section: {section}")
    
    # Validate validation rules
    if "validations" in config:
        for field_name, rules in config["validations"].items():
            required_fields = ["column_candidates", "min_value", "max_value", "default_fallback"]
            for field in required_fields:
                if field not in rules:
                    errors.append(f"Missing required field '{field}' in validation '{field_name}'")
    
    # Validate ML config
    if "ml_config" in config:
        ml_config = config["ml_config"]
        if "min_training_samples" not in ml_config:
            errors.append("Missing 'min_training_samples' in ml_config")
        if "confidence_threshold" not in ml_config:
            errors.append("Missing 'confidence_threshold' in ml_config")
    
    return len(errors) == 0, errors
```

**Usage:**
```python
# Validate configuration
is_valid, errors = validate_config(CFG)

if not is_valid:
    print("Configuration errors:")
    for error in errors:
        print(f"- {error}")
else:
    print("Configuration is valid!")
```

---

## 🚨 Error Handling

### Custom Exceptions

#### `ValidationError`
```python
class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass

class MLTrainingError(Exception):
    """Custom exception for ML training errors."""
    pass

class ConfigurationError(Exception):
    """Custom exception for configuration errors."""
    pass
```

### Error Handling Patterns

#### `safe_validate(func, *args, **kwargs)`
```python
def safe_validate(func, *args, **kwargs):
    """Safely execute validation function with error handling.
    
    Args:
        func: Validation function to execute.
        *args: Function arguments.
        **kwargs: Function keyword arguments.
    
    Returns:
        tuple: (result, error_message)
    """
    try:
        result = func(*args, **kwargs)
        return result, None
    except Exception as e:
        return None, str(e)
```

**Usage:**
```python
# Safe validation
issues_df, error = safe_validate(
    validate_actual_efforts,
    df, "effortExpenses", "Project", "Project Manager"
)

if error:
    st.error(f"Validation failed: {error}")
else:
    st.success(f"Validation completed: {len(issues_df)} issues found")
```

### Logging

#### `setup_logging(level=logging.INFO)`
```python
import logging

def setup_logging(level=logging.INFO):
    """Setup application logging.
    
    Args:
        level: Logging level.
    """
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('validation_app.log'),
            logging.StreamHandler()
        ]
    )
    
    return logging.getLogger(__name__)
```

**Usage:**
```python
# Setup logging
logger = setup_logging(logging.DEBUG)

# Log messages
logger.info("Starting validation process")
logger.warning("Low confidence prediction detected")
logger.error("Validation failed: Invalid data format")
```

---

## 🧪 Testing Framework

### Unit Tests

#### `test_validation_functions()`
```python
import unittest
import pandas as pd
import numpy as np

class TestValidationFunctions(unittest.TestCase):
    def setUp(self):
        """Set up test data."""
        self.test_data = pd.DataFrame({
            'effortExpenses': [8.0, np.nan, 35.0, 0.1, 'Invalid'],
            'Project': ['Project A', 'Project B', 'Project C', 'Project D', 'Project E'],
            'Project Manager': ['PM1', 'PM2', 'PM3', 'PM4', 'PM5']
        })
    
    def test_validate_actual_efforts(self):
        """Test effort validation function."""
        issues = validate_actual_efforts(
            self.test_data, 
            'effortExpenses', 
            'Project', 
            'Project Manager'
        )
        
        # Should find 4 issues (missing, over-limit, under-limit, non-numeric)
        self.assertEqual(len(issues), 4)
        
        # Check specific issues
        reasons = issues['Reason'].tolist()
        self.assertIn('Missing_Default_22', reasons)
        self.assertIn('OverLimit', reasons)
        self.assertIn('UnderLimit', reasons)
        self.assertIn('NonNumeric', reasons)
    
    def test_pick_col(self):
        """Test column detection function."""
        candidates = ['Project', 'Project Name', 'Project_ID']
        columns = ['project_name', 'Project Manager', 'Cost Rate']
        
        result = pick_col(candidates, columns)
        self.assertIsNone(result)  # No exact match
        
        # Test with exact match
        candidates = ['Project', 'Project Name', 'Project_ID']
        columns = ['Project', 'Project Manager', 'Cost Rate']
        
        result = pick_col(candidates, columns)
        self.assertEqual(result, 'Project')

if __name__ == '__main__':
    unittest.main()
```

### Integration Tests

#### `test_end_to_end_validation()`
```python
def test_end_to_end_validation():
    """Test complete validation pipeline."""
    # Create test data
    test_data = pd.DataFrame({
        'effortExpenses': [8.0, np.nan, 35.0, 0.1, 'Invalid'],
        'Project': ['Project A', 'Project B', 'Project C', 'Project D', 'Project E'],
        'Project Manager': ['PM1', 'PM2', 'PM3', 'PM4', 'PM5'],
        'Function': ['Dev', 'QA', 'Dev', 'QA', 'Dev']
    })
    
    # Load configuration
    config = load_rules()
    
    # Map columns
    column_mapping = map_columns(test_data, config["mapping_candidates"])
    
    # Validate data
    issues_df = validate_actual_efforts(
        test_data,
        column_mapping.get('effort'),
        column_mapping.get('project'),
        column_mapping.get('pm')
    )
    
    # Assertions
    assert len(issues_df) > 0, "Should find validation issues"
    assert 'OriginalValue' in issues_df.columns, "Should have OriginalValue column"
    assert 'SuggestedValue' in issues_df.columns, "Should have SuggestedValue column"
    assert 'Reason' in issues_df.columns, "Should have Reason column"
    
    print("✅ End-to-end validation test passed!")
```

### Performance Tests

#### `test_performance_large_dataset()`
```python
def test_performance_large_dataset():
    """Test performance with large dataset."""
    import time
    
    # Create large dataset
    n_rows = 10000
    large_data = pd.DataFrame({
        'effortExpenses': np.random.uniform(0.5, 25, n_rows),
        'Project': [f'Project_{i%100}' for i in range(n_rows)],
        'Project Manager': [f'PM_{i%50}' for i in range(n_rows)],
        'Function': [f'Function_{i%10}' for i in range(n_rows)]
    })
    
    # Introduce some issues
    large_data.loc[::100, 'effortExpenses'] = np.nan  # 1% missing
    large_data.loc[::200, 'effortExpenses'] = 35.0    # 0.5% over-limit
    
    # Measure performance
    start_time = time.time()
    issues_df = validate_actual_efforts(
        large_data, 
        'effortExpenses', 
        'Project', 
        'Project Manager'
    )
    end_time = time.time()
    
    processing_time = end_time - start_time
    
    # Assertions
    assert processing_time < 30, f"Processing took {processing_time:.2f}s, should be < 30s"
    assert len(issues_df) > 0, "Should find validation issues"
    
    print(f"✅ Performance test passed! Processed {n_rows} rows in {processing_time:.2f}s")
```

---

## 🔌 Extension Points

### Custom Validators

#### `create_custom_validator(field_name, rules)`
```python
def create_custom_validator(field_name, rules):
    """Create custom validation function from rules.
    
    Args:
        field_name (str): Name of the field to validate.
        rules (dict): Validation rules.
    
    Returns:
        function: Custom validation function.
    """
    def validator(df, col_name):
        issues = []
        
        for idx, val in df[col_name].items():
            reason = None
            suggested = None
            
            if pd.isna(val):
                reason = "missing"
                suggested = rules.get("default_fallback", 0)
            else:
                try:
                    v = float(val)
                    if v < rules.get("min_value", 0):
                        reason = "underlimit"
                        suggested = rules.get("min_value", 0)
                    elif v > rules.get("max_value", 100):
                        reason = "overlimit"
                        suggested = rules.get("max_value", 100)
                except Exception:
                    reason = "non_numeric"
                    suggested = rules.get("default_fallback", 0)
            
            if reason:
                issues.append({
                    "row_index": idx,
                    "OriginalValue": val,
                    "SuggestedValue": suggested,
                    "Reason": reason
                })
        
        return pd.DataFrame(issues)
    
    return validator
```

**Usage:**
```python
# Create custom validator
cost_rate_rules = {
    "min_value": 0,
    "max_value": 200,
    "default_fallback": 50
}

cost_rate_validator = create_custom_validator("cost_rate", cost_rate_rules)

# Use validator
cost_issues = cost_rate_validator(df, "Cost Rate")
```

### Custom ML Models

#### `create_custom_ml_model(model_type="random_forest")`
```python
def create_custom_ml_model(model_type="random_forest"):
    """Create custom ML model.
    
    Args:
        model_type (str): Type of model to create.
    
    Returns:
        model: Custom ML model.
    """
    if model_type == "random_forest":
        from sklearn.ensemble import RandomForestRegressor
        return RandomForestRegressor(n_estimators=100, random_state=42)
    
    elif model_type == "linear_regression":
        from sklearn.linear_model import LinearRegression
        return LinearRegression()
    
    elif model_type == "svr":
        from sklearn.svm import SVR
        return SVR(kernel='rbf', C=1.0, gamma='scale')
    
    else:
        raise ValueError(f"Unsupported model type: {model_type}")
```

**Usage:**
```python
# Create custom model
custom_model = create_custom_ml_model("random_forest")

# Train model
custom_model.fit(X_train, y_train)

# Make predictions
predictions = custom_model.predict(X_test)
```

### Custom Output Formats

#### `create_custom_exporter(format_type="json")`
```python
def create_custom_exporter(format_type="json"):
    """Create custom data exporter.
    
    Args:
        format_type (str): Export format type.
    
    Returns:
        function: Custom export function.
    """
    def json_exporter(df, filename):
        import json
        return df.to_json(orient='records', indent=2)
    
    def xml_exporter(df, filename):
        import xml.etree.ElementTree as ET
        root = ET.Element("data")
        for _, row in df.iterrows():
            item = ET.SubElement(root, "item")
            for col, val in row.items():
                elem = ET.SubElement(item, col)
                elem.text = str(val)
        return ET.tostring(root, encoding='unicode')
    
    exporters = {
        "json": json_exporter,
        "xml": xml_exporter
    }
    
    if format_type not in exporters:
        raise ValueError(f"Unsupported format: {format_type}")
    
    return exporters[format_type]
```

**Usage:**
```python
# Create custom exporter
json_exporter = create_custom_exporter("json")

# Export data
json_data = json_exporter(issues_df, "issues.json")

# Use with Streamlit
st.download_button(
    "Download JSON",
    json_data,
    "issues.json",
    "application/json"
)
```

---

## 📚 Best Practices

### Code Organization

1. **Separate concerns**: Keep validation, ML, and UI logic separate
2. **Use type hints**: Add type annotations for better code clarity
3. **Document functions**: Include docstrings for all public functions
4. **Handle errors gracefully**: Use try-catch blocks and custom exceptions
5. **Test thoroughly**: Write unit tests for all functions

### Performance Optimization

1. **Use caching**: Leverage `@st.cache_resource` for expensive operations
2. **Optimize data types**: Use appropriate pandas data types
3. **Batch processing**: Process large datasets in chunks
4. **Memory management**: Clean up large objects when done
5. **Async operations**: Use async/await for I/O operations

### Security Considerations

1. **Validate inputs**: Always validate user inputs
2. **Sanitize data**: Clean data before processing
3. **Secure secrets**: Use environment variables for sensitive data
4. **Access control**: Implement proper authentication if needed
5. **Audit logging**: Log all important operations

---

*This API reference provides comprehensive documentation for extending and customizing the ML-Powered Validation & Cleansing Application. Use these patterns and examples to build your own custom functionality.*
