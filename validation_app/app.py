import io
import json
import re
import pandas as pd
import numpy as np
import streamlit as st
import requests
from datetime import datetime, timedelta
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import lightgbm as lgb
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="ML-Powered Validation & Imputation", layout="wide", initial_sidebar_state="collapsed")

# -- load rules --
@st.cache_resource
def load_rules():
    with open("rules.json", "r", encoding="utf-8") as f:
        return json.load(f)
CFG = load_rules()

def pick_col(candidates, columns):
    """Smart column matching with fuzzy logic."""
    cols_norm = {c.lower().strip(): c for c in columns}
    for cand in candidates:
        key = cand.lower().strip()
        if key in cols_norm:
            return cols_norm[key]
    def norm(s): return re.sub(r'[^a-z0-9]+','', s.lower())
    cols_norm2 = {norm(c): c for c in columns}
    for cand in candidates:
        k = norm(cand)
        if k in cols_norm2:
            return cols_norm2[k]
    return None

def create_project_id(df, project_no_col, project_col):
    """Create Project ID from Project No. or Project name."""
    if project_no_col and project_no_col in df.columns:
        return df[project_no_col].fillna('').astype(str)
    elif project_col and project_col in df.columns:
        return df[project_col].fillna('').astype(str)
    else:
        return pd.Series(['UNKNOWN'] * len(df), index=df.index)

def normalize_period(period_series):
    """Normalize period to YYYY-MM format."""
    normalized = []
    for period in period_series:
        if pd.isna(period):
            normalized.append('')
            continue
        period_str = str(period).strip()
        # Try to parse various formats
        try:
            if len(period_str) == 6 and period_str.isdigit():  # YYYYMM
                normalized.append(f"{period_str[:4]}-{period_str[4:6]}")
            elif len(period_str) == 7 and '-' in period_str:  # YYYY-MM
                normalized.append(period_str)
            elif len(period_str) == 4:  # YYYY
                normalized.append(f"{period_str}-01")
            else:
                # Try to parse as date
                parsed = pd.to_datetime(period_str)
                normalized.append(parsed.strftime('%Y-%m'))
        except:
            normalized.append('')
    return pd.Series(normalized, index=period_series.index)

def create_time_features(df, start_date_col, end_date_col):
    """Create time-based features for ML."""
    features = {}
    
    if start_date_col and start_date_col in df.columns:
        start_dates = pd.to_datetime(df[start_date_col], errors='coerce')
        features['start_year'] = start_dates.dt.year.fillna(0).astype(int)
        features['start_month'] = start_dates.dt.month.fillna(0).astype(int)
        features['start_quarter'] = start_dates.dt.quarter.fillna(0).astype(int)
        features['start_day_of_week'] = start_dates.dt.dayofweek.fillna(0).astype(int)
        features['start_is_weekend'] = (start_dates.dt.dayofweek >= 5).fillna(False).astype(int)
    
    if end_date_col and end_date_col in df.columns:
        end_dates = pd.to_datetime(df[end_date_col], errors='coerce')
        features['end_year'] = end_dates.dt.year.fillna(0).astype(int)
        features['end_month'] = end_dates.dt.month.fillna(0).astype(int)
        features['end_quarter'] = end_dates.dt.quarter.fillna(0).astype(int)
        features['end_day_of_week'] = end_dates.dt.dayofweek.fillna(0).astype(int)
        features['end_is_weekend'] = (end_dates.dt.dayofweek >= 5).fillna(False).astype(int)
    
    # Task duration
    if start_date_col and end_date_col and start_date_col in df.columns and end_date_col in df.columns:
        start_dates = pd.to_datetime(df[start_date_col], errors='coerce')
        end_dates = pd.to_datetime(df[end_date_col], errors='coerce')
        duration = (end_dates - start_dates).dt.days.fillna(0)
        features['task_duration_days'] = duration.astype(int)
        features['is_long_task'] = (duration > 30).fillna(False).astype(int)
        features['is_short_task'] = (duration <= 7).fillna(False).astype(int)
    
    return pd.DataFrame(features, index=df.index)

def encode_categorical_features(df, categorical_cols):
    """Encode categorical features for ML."""
    encoded_df = df.copy()
    label_encoders = {}
    
    for col in categorical_cols:
        if col in df.columns:
            le = LabelEncoder()
            # Handle missing values
            clean_values = df[col].fillna('MISSING').astype(str)
            encoded_df[f'{col}_encoded'] = le.fit_transform(clean_values)
            label_encoders[col] = le
    
    return encoded_df, label_encoders

def prepare_ml_features(df, feature_columns, target_column):
    """Prepare features for ML training."""
    # Create time features
    time_features = create_time_features(df, 'Start Date', 'End Date')
    
    # Encode categorical features
    categorical_cols = ['Project', 'Project Manager', 'Function', 'Project Category', 'Business Unit']
    encoded_df, label_encoders = encode_categorical_features(df, categorical_cols)
    
    # Combine all features
    ml_features = []
    feature_names = []
    
    # Add time features
    for col in time_features.columns:
        feature_series = time_features[col].fillna(0).astype(float)
        ml_features.append(feature_series)
        feature_names.append(col)
    
    # Add encoded categorical features
    for col in categorical_cols:
        encoded_col = f'{col}_encoded'
        if encoded_col in encoded_df.columns:
            feature_series = encoded_df[encoded_col].astype(float)
            ml_features.append(feature_series)
            feature_names.append(encoded_col)
    
    # Add numeric features
    numeric_cols = ['Cost Rate', 'EPR', 'Effort (H)']
    for col in numeric_cols:
        if col in df.columns:
            feature_series = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(float)
            ml_features.append(feature_series)
            feature_names.append(col)
    
    # Check if we have any features
    if not ml_features:
        # Create a dummy feature if no features are available
        dummy_feature = pd.Series([1.0] * len(df), index=df.index, name='dummy_feature')
        ml_features = [dummy_feature]
        feature_names = ['dummy_feature']
    
    # Create feature matrix
    try:
        X = pd.concat(ml_features, axis=1)
        X.columns = feature_names
    except ValueError as e:
        if "No objects to concatenate" in str(e):
            # Create a minimal feature matrix
            X = pd.DataFrame({'dummy_feature': [1.0] * len(df)}, index=df.index)
        else:
            raise e
    
    # Target variable
    y = pd.to_numeric(df[target_column], errors='coerce')
    
    return X, y, label_encoders

def train_ml_model(X, y, test_size=0.2):
    """Train LightGBM model for effort prediction."""
    # Remove rows with missing target values
    valid_mask = ~y.isna()
    X_clean = X[valid_mask]
    y_clean = y[valid_mask]
    
    if len(X_clean) < 10:
        return None, None, None, "Insufficient training data"
    
    # Convert to numpy arrays and ensure proper types
    X_clean = X_clean.values.astype(np.float32)
    y_clean = y_clean.values.astype(np.float32)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X_clean, y_clean, test_size=test_size, random_state=42
    )
    
    # Train LightGBM
    train_data = lgb.Dataset(X_train, label=y_train)
    valid_data = lgb.Dataset(X_test, label=y_test, reference=train_data)
    
    params = {
        'objective': 'regression',
        'metric': 'mae',
        'boosting_type': 'gbdt',
        'num_leaves': 31,
        'learning_rate': 0.05,
        'feature_fraction': 0.9,
        'bagging_fraction': 0.8,
        'bagging_freq': 5,
        'verbose': -1,
        'random_state': 42
    }
    
    model = lgb.train(
        params,
        train_data,
        valid_sets=[valid_data],
        num_boost_round=100,
        callbacks=[lgb.early_stopping(10), lgb.log_evaluation(0)]
    )
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    
    metrics = {
        'mae': mae,
        'rmse': rmse,
        'r2': r2,
        'n_train': len(X_train),
        'n_test': len(X_test)
    }
    
    return model, X.columns.tolist(), metrics, None

def predict_effort_expenses(model, feature_names, X, fallback_value=7.5):
    """Predict effort expenses using trained model."""
    if model is None:
        return np.full(len(X), fallback_value)
    
    try:
        # Ensure X has the right features and convert to numpy array
        X_pred = X[feature_names].values.astype(np.float32)
        predictions = model.predict(X_pred)
        # Cap predictions between 0.25 and 30
        predictions = np.clip(predictions, 0.25, 30)
        return predictions
    except:
        return np.full(len(X), fallback_value)

def calculate_peer_based_prediction(df, group_cols, target_col, min_peers=1):
    """Calculate peer-based prediction as fallback."""
    try:
        if not group_cols or len(group_cols) == 0:
            # If no grouping columns, use median of all valid values
            valid_values = df[target_col].dropna()
            numeric_values = pd.to_numeric(valid_values, errors='coerce')
            numeric_values = numeric_values.dropna()
            numeric_values = numeric_values[(numeric_values >= 0.25) & (numeric_values <= 30)]
            return np.full(len(df), numeric_values.mean() if len(numeric_values) > 0 else 7.5)
        
        # Use groupby to calculate peer averages
        df_work = df.copy()
        df_work['_temp_index'] = df_work.index
        
        # Create group key
        group_key = df_work[group_cols].astype(str).agg('_'.join, axis=1)
        df_work['_group_key'] = group_key
        
        # Calculate group averages
        group_stats = df_work.groupby('_group_key')[target_col].apply(
            lambda x: pd.to_numeric(x, errors='coerce').dropna().pipe(
                lambda y: y[(y >= 0.25) & (y <= 30)].mean() if len(y[(y >= 0.25) & (y <= 30)]) > 0 else None
            )
        ).to_dict()
        
        # Calculate overall fallback
        all_valid = df[target_col].dropna()
        all_numeric = pd.to_numeric(all_valid, errors='coerce').dropna()
        all_numeric = all_numeric[(all_numeric >= 0.25) & (all_numeric <= 30)]
        overall_fallback = all_numeric.mean() if len(all_numeric) > 0 else 7.5
        
        # Assign predictions
        result = []
        for idx, row in df_work.iterrows():
            group_key = row['_group_key']
            if group_key in group_stats and group_stats[group_key] is not None:
                result.append(group_stats[group_key])
            else:
                result.append(overall_fallback)
        
        return np.array(result)
    except Exception as e:
        print(f"Peer prediction error: {e}")
        return np.full(len(df), 7.5)

def validate_and_impute_effort_expenses_simple(df, effort_col, prediction_method, fixed_value,
                                             project_col=None, pm_col=None, function_col=None):
    """Simplified validation and imputation function."""
    # Initialize new columns
    df_result = df.copy()
    df_result['Predicted effortExpenses'] = np.nan
    df_result['Imputation Reason'] = ''
    df_result['Flag'] = 'OK'
    df_result['Project ID'] = df.index.astype(str)  # Simple project ID
    df_result['Normalized Period'] = ''
    
    # Calculate prediction value once
    if prediction_method == "Peer-based (by Project/Manager)":
        # Use peer-based prediction
        group_cols = [col for col in [project_col, pm_col, function_col] if col and col in df.columns]
        if group_cols:
            try:
                peer_predictions = calculate_peer_based_prediction(df, group_cols, effort_col)
                # Debug: Show some prediction values
                valid_predictions = peer_predictions[~np.isnan(peer_predictions)]
                if len(valid_predictions) > 0:
                    st.info(f"🔍 Peer-based prediction: Found {len(valid_predictions)} predictions, average: {valid_predictions.mean():.2f}")
                    st.write(f"📊 Sample predictions: {peer_predictions[:5]}")
                else:
                    st.warning("⚠️ No valid predictions generated. Check your data.")
            except Exception as e:
                st.error(f"❌ Peer-based prediction failed: {str(e)}")
                st.warning("⚠️ Using fixed value as fallback.")
                peer_predictions = np.full(len(df), fixed_value)
        else:
            st.warning("⚠️ No grouping columns available. Using fixed value.")
            peer_predictions = np.full(len(df), fixed_value)
    elif prediction_method == "Median of Valid Values":
        # Use median of valid values
        try:
            valid_values = df[effort_col].dropna()
            valid_nums = pd.to_numeric(valid_values, errors='coerce')
            valid_nums = valid_nums[(valid_nums >= 0.25) & (valid_nums <= 30)]
            predicted_value = valid_nums.median() if len(valid_nums) > 0 else fixed_value
        except:
            predicted_value = fixed_value
        peer_predictions = np.full(len(df), predicted_value)
    else:  # Fixed Value
        peer_predictions = np.full(len(df), fixed_value)
    
    # Process each row
    for idx, row in df.iterrows():
        effort_value = row[effort_col] if effort_col in df.columns else np.nan
        
        # Check if value is missing or invalid
        is_missing = pd.isna(effort_value)
        is_overlimit = False
        is_underlimit = False
        is_non_numeric = False
        
        if not is_missing:
            try:
                effort_float = float(effort_value)
                is_overlimit = effort_float > 30
                is_underlimit = effort_float < 0.25
            except (ValueError, TypeError):
                is_non_numeric = True
        
        # Determine if imputation is needed
        needs_imputation = is_missing or is_overlimit or is_underlimit or is_non_numeric
        
        if needs_imputation:
            # Get prediction value
            if idx < len(peer_predictions) and not pd.isna(peer_predictions[idx]):
                predicted_value = peer_predictions[idx]
            else:
                predicted_value = fixed_value
            
            # Cap prediction between 0.25 and 30
            predicted_value = max(0.25, min(30, predicted_value))
            
            # Set predicted value and flags
            df_result.at[idx, 'Predicted effortExpenses'] = round(predicted_value, 2)
            df_result.at[idx, 'Flag'] = 'IMPUTED'
            
            # Set imputation reason
            if is_missing:
                df_result.at[idx, 'Imputation Reason'] = 'missing'
            elif is_overlimit:
                df_result.at[idx, 'Imputation Reason'] = 'overlimit'
            elif is_underlimit:
                df_result.at[idx, 'Imputation Reason'] = 'underlimit'
            elif is_non_numeric:
                df_result.at[idx, 'Imputation Reason'] = 'non_numeric'
    
    return df_result

def validate_and_impute_effort_expenses(df, effort_col, model=None, feature_names=None, 
                                      project_col=None, pm_col=None, function_col=None):
    """Main validation and imputation function."""
    # Initialize new columns
    df_result = df.copy()
    df_result['Predicted effortExpenses'] = np.nan
    df_result['Imputation Reason'] = ''
    df_result['Flag'] = 'OK'
    df_result['Project ID'] = create_project_id(df, 'Project No.', project_col)
    df_result['Normalized Period'] = normalize_period(df['Period'] if 'Period' in df.columns else pd.Series([''] * len(df)))
    
    # Convert dates to ISO format
    if 'Start Date' in df.columns:
        df_result['Start Date ISO'] = pd.to_datetime(df['Start Date'], errors='coerce').dt.strftime('%Y-%m-%d')
    if 'End Date' in df.columns:
        df_result['End Date ISO'] = pd.to_datetime(df['End Date'], errors='coerce').dt.strftime('%Y-%m-%d')
    
    # Process each row
    for idx, row in df.iterrows():
        effort_value = row[effort_col] if effort_col in df.columns else np.nan
        
        # Check if value is missing or invalid
        is_missing = pd.isna(effort_value)
        is_overlimit = False
        is_non_numeric = False
        
        if not is_missing:
            try:
                effort_float = float(effort_value)
                is_overlimit = effort_float > 30
            except (ValueError, TypeError):
                is_non_numeric = True
        
        # Determine if imputation is needed
        needs_imputation = is_missing or is_overlimit or is_non_numeric
        
        if needs_imputation:
            # Try ML prediction first
            if model is not None and feature_names is not None:
                try:
                    # Prepare features for this row
                    X_row = prepare_ml_features(df.iloc[[idx]], feature_names, effort_col)[0]
                    if len(X_row) > 0 and len(feature_names) > 0:
                        ml_prediction = predict_effort_expenses(model, feature_names, X_row)
                        predicted_value = ml_prediction[0]
                        imputation_method = 'ml'
                    else:
                        raise Exception("Insufficient features")
                except:
                    # Fallback to peer-based prediction
                    group_cols = [col for col in [project_col, pm_col, function_col] if col and col in df.columns]
                    peer_predictions = calculate_peer_based_prediction(df, group_cols, effort_col)
                    predicted_value = peer_predictions[idx]
                    imputation_method = 'peer'
            else:
                # No model available, use peer-based prediction
                group_cols = [col for col in [project_col, pm_col, function_col] if col and col in df.columns]
                peer_predictions = calculate_peer_based_prediction(df, group_cols, effort_col)
                predicted_value = peer_predictions[idx]
                imputation_method = 'peer'
            
            # Set predicted value and flags
            df_result.at[idx, 'Predicted effortExpenses'] = round(predicted_value, 2)
            df_result.at[idx, 'Flag'] = 'IMPUTED'
            
            # Set imputation reason
            if is_missing:
                df_result.at[idx, 'Imputation Reason'] = 'missing'
            elif is_overlimit:
                df_result.at[idx, 'Imputation Reason'] = 'overlimit'
            elif is_non_numeric:
                df_result.at[idx, 'Imputation Reason'] = 'non_numeric'
    
    # Check for outlier rows (missing required fields)
    required_fields = ['Project', 'Task Name', 'First Name', 'Last Name']
    for idx, row in df.iterrows():
        missing_required = any(pd.isna(row[field]) or str(row[field]).strip() == '' 
                              for field in required_fields if field in df.columns)
        if missing_required:
            df_result.at[idx, 'Flag'] = 'OUTLIER'
            df_result.at[idx, 'Imputation Reason'] = 'missing_required_fields'
    
    return df_result

def clean_dataframe_for_display(df):
    """Clean DataFrame to avoid PyArrow serialization issues."""
    df_clean = df.copy()
    
    # Convert object columns to string to avoid PyArrow issues
    for col in df_clean.columns:
        if df_clean[col].dtype == 'object':
            df_clean[col] = df_clean[col].astype(str)
    
    # Replace NaN values with empty strings for display
    df_clean = df_clean.fillna('')
    
    return df_clean

def post_to_teams(webhook_url, title, text):
    """Send notification to Microsoft Teams."""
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
    r = requests.post(webhook_url, json=payload, timeout=10)
    return {"ok": r.ok, "status": r.status_code, "text": r.text}

# Main Streamlit App
st.title("🤖 ML-Powered Validation & Imputation")
st.caption("Advanced effort prediction using machine learning with comprehensive data validation")

uploaded = st.file_uploader("Upload Excel (.xlsx)", type=["xlsx"])
df = None

if uploaded:
    try:
        xls = pd.ExcelFile(uploaded)
        sheet_name = st.selectbox("Select sheet", xls.sheet_names, index=0)
        df = xls.parse(sheet_name)
        st.success(f"Loaded '{sheet_name}': {len(df)} rows, {len(df.columns)} cols")
        
        # Show data preview
        with st.expander("📊 Data Preview", expanded=True):
            st.dataframe(clean_dataframe_for_display(df.head(10)), use_container_width=True)
            
        # Show column info
        with st.expander("📋 Column Information"):
            col_info = pd.DataFrame({
                'Column': df.columns,
                'Type': df.dtypes.astype(str),
                'Non-Null Count': df.count(),
                'Null Count': df.isnull().sum()
            })
            st.dataframe(clean_dataframe_for_display(col_info), use_container_width=True)
            
    except Exception as e:
        st.error(f"Failed to read Excel: {e}")

if df is not None:
    st.subheader("🔧 Simple Column Mapping")
    
    # Auto-detect the most likely columns
    effort_candidates = [col for col in df.columns if 'effort' in col.lower() or 'actual' in col.lower()]
    project_candidates = [col for col in df.columns if 'project' in col.lower()]
    pm_candidates = [col for col in df.columns if 'manager' in col.lower() or 'pm' in col.lower()]
    function_candidates = [col for col in df.columns if 'function' in col.lower() or 'role' in col.lower()]
    
    # Simple 4-column mapping
    col1, col2 = st.columns(2)
    
    with col1:
        effort_col = st.selectbox("🎯 Target Column (effortExpenses)", 
                                options=df.columns,
                                index=df.columns.get_loc(effort_candidates[0]) if effort_candidates else 0,
                                help="Column containing effort values to validate")
        
        project_col = st.selectbox("📁 Project Column", 
                                 options=["(none)"] + list(df.columns),
                                 index=df.columns.get_loc(project_candidates[0]) + 1 if project_candidates else 0,
                                 help="Project name or identifier")
    
    with col2:
        pm_col = st.selectbox("👤 Project Manager Column", 
                            options=["(none)"] + list(df.columns),
                            index=df.columns.get_loc(pm_candidates[0]) + 1 if pm_candidates else 0,
                            help="Project manager name")
        
        function_col = st.selectbox("🔧 Function/Role Column", 
                                  options=["(none)"] + list(df.columns),
                                  index=df.columns.get_loc(function_candidates[0]) + 1 if function_candidates else 0,
                                  help="Employee function or role")
    
    # Convert "(none)" to None
    project_col = None if project_col == "(none)" else project_col
    pm_col = None if pm_col == "(none)" else pm_col
    function_col = None if function_col == "(none)" else function_col
    
    # Set other columns to None for simplicity
    project_no_col = None
    task_col = None
    first_name_col = None
    last_name_col = None
    start_date_col = None
    end_date_col = None
    period_col = None
    cost_rate_col = None
    
    st.subheader("⚙️ Prediction Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        prediction_method = st.selectbox("Prediction Method", 
                                       ["Fixed Value (7.5)", "Median of Valid Values", "Peer-based (by Project/Manager)"],
                                       help="Method to predict missing effort values")
    
    with col2:
        if prediction_method == "Fixed Value (7.5)":
            fixed_value = st.number_input("Fixed Prediction Value", 
                                        min_value=0.25, max_value=30.0, value=7.5,
                                        help="Value to use for all predictions")
        else:
            fixed_value = 7.5
    
    st.subheader("🚀 Validation & Imputation")
    
    if st.button("Run Validation & Imputation", type="primary"):
        with st.spinner("Processing data and running validation..."):
            try:
                # Simple validation and imputation without complex ML
                result_df = validate_and_impute_effort_expenses_simple(
                    df, effort_col, prediction_method, fixed_value,
                    project_col, pm_col, function_col
                )
            except Exception as e:
                st.error(f"❌ Validation failed: {str(e)}")
                st.stop()
            
            # Display results
            st.success("✅ Validation and imputation completed!")
            
            # Summary statistics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                total_rows = len(result_df)
                st.metric("Total Rows", total_rows)
            
            with col2:
                imputed_count = (result_df['Flag'] == 'IMPUTED').sum()
                st.metric("Imputed Rows", imputed_count)
            
            with col3:
                outlier_count = (result_df['Flag'] == 'OUTLIER').sum()
                st.metric("Outlier Rows", outlier_count)
            
            with col4:
                ok_count = (result_df['Flag'] == 'OK').sum()
                st.metric("Valid Rows", ok_count)
            
            # Show prediction method info
            if prediction_method == "Peer-based (by Project/Manager)":
                if imputed_count > 0:
                    st.info(f"🔍 Peer-based prediction used: {imputed_count} rows imputed using similar Project/Manager groups")
                else:
                    # Check what's in the effort column
                    effort_values = df[effort_col].dropna()
                    st.warning(f"⚠️ No rows were imputed. Checking your data:")
                    st.write(f"📊 Effort column '{effort_col}' has {len(effort_values)} non-empty values")
                    
                    if len(effort_values) > 0:
                        # Check for invalid values
                        invalid_count = 0
                        overlimit_count = 0
                        underlimit_count = 0
                        
                        for val in effort_values:
                            try:
                                num_val = float(val)
                                if num_val > 30:
                                    overlimit_count += 1
                                elif num_val < 0.25:
                                    underlimit_count += 1
                            except:
                                invalid_count += 1
                        
                        st.write(f"  - Over-limit values (>30): {overlimit_count}")
                        st.write(f"  - Under-limit values (<0.25): {underlimit_count}")
                        st.write(f"  - Invalid values (non-numeric): {invalid_count}")
                        st.write(f"  - Valid values (0.25-30): {len(effort_values) - overlimit_count - underlimit_count - invalid_count}")
                        
                        if overlimit_count + underlimit_count + invalid_count == 0:
                            st.success("✅ All your effort values are already valid! No imputation needed.")
                        else:
                            st.error("❌ Found invalid values but they weren't imputed. There might be a bug.")
                    else:
                        st.error("❌ No values found in the effort column. Check your column mapping.")
            elif prediction_method == "Median of Valid Values":
                valid_values = df[effort_col].dropna()
                valid_nums = pd.to_numeric(valid_values, errors='coerce')
                valid_nums = valid_nums[(valid_nums >= 0.25) & (valid_nums <= 30)]
                if len(valid_nums) > 0:
                    st.info(f"📊 Median method used: {len(valid_nums)} valid values found, median = {valid_nums.median():.2f}")
            else:
                st.info(f"💡 Fixed value method used: {fixed_value} for all predictions")
            
            # Show detailed results
            with st.expander("📊 Detailed Results", expanded=True):
                st.dataframe(clean_dataframe_for_display(result_df), use_container_width=True)
            
            # Show imputation breakdown
            if imputed_count > 0:
                with st.expander("🔍 Imputation Analysis"):
                    imputed_df = result_df[result_df['Flag'] == 'IMPUTED']
                    
                    # Simple reason breakdown
                    reason_counts = imputed_df['Imputation Reason'].value_counts()
                    st.write("**Imputation Reasons:**")
                    for reason, count in reason_counts.items():
                        st.write(f"- {reason}: {count} rows")
                    
                    # Show sample of imputed values
                    if len(imputed_df) > 0:
                        st.write("**Sample of Imputed Values:**")
                        sample_cols = ['effortExpenses', 'Predicted effortExpenses', 'Imputation Reason']
                        available_cols = [col for col in sample_cols if col in imputed_df.columns]
                        st.dataframe(clean_dataframe_for_display(imputed_df[available_cols].head(10)), use_container_width=True)
            
            # Download results
            st.subheader("💾 Download Results")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Download full results
                buf_full = io.BytesIO()
                result_df.to_excel(buf_full, index=False, engine='openpyxl')
                st.download_button(
                    "Download Full Results (Excel)",
                    buf_full.getvalue(),
                    "ml_validation_results.xlsx",
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            
            with col2:
                # Download issues only
                issues_df = result_df[result_df['Flag'].isin(['IMPUTED', 'OUTLIER'])]
                if not issues_df.empty:
                    buf_issues = io.BytesIO()
                    issues_df.to_csv(buf_issues, index=False)
                    st.download_button(
                        "Download Issues Only (CSV)",
                        buf_issues.getvalue(),
                        "validation_issues.csv",
                        "text/csv"
                    )
            
            # Teams notification
            if imputed_count > 0 or outlier_count > 0:
                st.subheader("📢 Notify Stakeholders")
                
                # Get unique stakeholders
                unique_pms = []
                if pm_col and pm_col in result_df.columns:
                    unique_pms = sorted([str(x) for x in result_df[pm_col].dropna().unique()])
                
                if unique_pms:
                    sel_all_pms = st.checkbox("Select all Project Managers")
                    sel_pms = unique_pms if sel_all_pms else st.multiselect("Pick Project Managers", unique_pms)
                else:
                    sel_pms = []
                
                # Create summary
                missing_cnt = (result_df['Imputation Reason'] == 'missing').sum()
                overlimit_cnt = (result_df['Imputation Reason'] == 'overlimit').sum()
                outlier_cnt = (result_df['Flag'] == 'OUTLIER').sum()

                summary = (
                    f"🤖 ML-Powered Data Quality Alert\n\n"
                    f"📊 Summary:\n"
                    f"• Total rows processed: {total_rows}\n"
                    f"• Missing values imputed: {missing_cnt}\n"
                    f"• Over-limit values corrected: {overlimit_cnt}\n"
                    f"• Outlier rows flagged: {outlier_cnt}\n"
                    f"• Valid rows: {ok_count}\n\n"
                    f"🔧 Method: {'ML Prediction' if model else 'Peer-based Fallback'}\n"
                    f"📈 Confidence: {confidence_threshold:.1%}"
                )
                
                st.text_area("Preview Teams Message", summary, height=200)

                if st.button("Send Teams Notification"):
                    recipients = ""
                    if sel_pms:
                        recipients += f"Project Managers: {', '.join(sel_pms)}\n"
                    
                    webhook = st.secrets.get("TEAMS_WEBHOOK", "")
                    resp = post_to_teams(
                        webhook,
                        "🤖 ML Data Quality Alert",
                        recipients + "\n" + summary
                    )
                    
                    if resp["ok"]:
                        st.success("✅ Teams notification sent successfully!")
                    else:
                        st.error(f"❌ Teams notification failed: {resp['status']} {resp['text']}")

# Removed sidebar for cleaner interface