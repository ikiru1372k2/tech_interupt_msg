import io
import json
import pandas as pd
import numpy as np
import streamlit as st
import requests
from datetime import datetime

st.set_page_config(page_title="Simple Validation Tool", layout="wide", initial_sidebar_state="collapsed")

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

def validate_effort_values(df, effort_col, prediction_method="Fixed", fixed_value=7.5):
    """Simple and robust effort validation and imputation."""
    result_df = df.copy()
    
    # Add new columns
    result_df['Predicted effortExpenses'] = np.nan
    result_df['Imputation Reason'] = ''
    result_df['Flag'] = 'OK'
    result_df['Project ID'] = result_df.index.astype(str)  # Simple project ID
    
    # Process each row
    for idx, row in result_df.iterrows():
        effort_value = row[effort_col]
        
        # Check if value needs imputation
        is_missing = pd.isna(effort_value)
        is_overlimit = False
        is_underlimit = False
        is_invalid = False
        
        if not is_missing:
            try:
                effort_float = float(effort_value)
                is_overlimit = effort_float > 30
                is_underlimit = effort_float < 0.25
            except (ValueError, TypeError):
                is_invalid = True
        
        # Determine prediction value
        if prediction_method == "Median":
            # Use median of all valid values
            valid_values = df[effort_col].dropna()
            try:
                valid_nums = pd.to_numeric(valid_values, errors='coerce')
                valid_nums = valid_nums[(valid_nums >= 0.25) & (valid_nums <= 30)]
                predicted_value = valid_nums.median() if len(valid_nums) > 0 else fixed_value
            except:
                predicted_value = fixed_value
        else:  # Fixed value
            predicted_value = fixed_value
        
        # Cap prediction between 0.25 and 30
        predicted_value = max(0.25, min(30, predicted_value))
        
        # Apply imputation if needed
        if is_missing:
            result_df.at[idx, 'Predicted effortExpenses'] = round(predicted_value, 2)
            result_df.at[idx, 'Flag'] = 'IMPUTED'
            result_df.at[idx, 'Imputation Reason'] = 'missing'
        elif is_overlimit:
            result_df.at[idx, 'Predicted effortExpenses'] = round(predicted_value, 2)
            result_df.at[idx, 'Flag'] = 'IMPUTED'
            result_df.at[idx, 'Imputation Reason'] = 'overlimit'
        elif is_underlimit:
            result_df.at[idx, 'Predicted effortExpenses'] = round(predicted_value, 2)
            result_df.at[idx, 'Flag'] = 'IMPUTED'
            result_df.at[idx, 'Imputation Reason'] = 'underlimit'
        elif is_invalid:
            result_df.at[idx, 'Predicted effortExpenses'] = round(predicted_value, 2)
            result_df.at[idx, 'Flag'] = 'IMPUTED'
            result_df.at[idx, 'Imputation Reason'] = 'invalid'
    
    return result_df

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
    try:
        r = requests.post(webhook_url, json=payload, timeout=10)
        return {"ok": r.ok, "status": r.status_code, "text": r.text}
    except:
        return {"ok": False, "status": 0, "text": "Connection failed"}

# Main App
st.title("🔧 Simple Data Validation Tool")
st.caption("Easy effort validation and imputation - No complex ML, just reliable results")

# File upload
uploaded = st.file_uploader("📁 Upload Excel File (.xlsx)", type=["xlsx"])
df = None

if uploaded:
    try:
        xls = pd.ExcelFile(uploaded)
        sheet_name = st.selectbox("📋 Select Sheet", xls.sheet_names, index=0)
        df = xls.parse(sheet_name)
        st.success(f"✅ Loaded '{sheet_name}': {len(df)} rows, {len(df.columns)} columns")
        
        # Show data preview
        with st.expander("📊 Data Preview", expanded=True):
            st.dataframe(clean_dataframe_for_display(df.head(10)), use_container_width=True)
            
    except Exception as e:
        st.error(f"❌ Failed to read Excel: {e}")

if df is not None:
    st.subheader("🔧 Column Selection")
    
    # Auto-detect effort column
    effort_candidates = [col for col in df.columns if 'effort' in col.lower() or 'actual' in col.lower()]
    
    col1, col2 = st.columns(2)
    
    with col1:
        effort_col = st.selectbox("🎯 Effort Column", 
                                options=df.columns,
                                index=df.columns.get_loc(effort_candidates[0]) if effort_candidates else 0,
                                help="Column containing effort values to validate")
    
    with col2:
        prediction_method = st.selectbox("📊 Prediction Method", 
                                       ["Fixed Value (7.5)", "Median of Valid Values"],
                                       help="How to predict missing values")
        
        if prediction_method == "Fixed Value (7.5)":
            fixed_value = st.number_input("💡 Fixed Value", 
                                        min_value=0.25, max_value=30.0, value=7.5,
                                        help="Value to use for predictions")
        else:
            fixed_value = 7.5
    
    st.subheader("🚀 Run Validation")
    
    if st.button("▶️ Run Validation & Imputation", type="primary"):
        with st.spinner("Processing data..."):
            try:
                # Run validation
                result_df = validate_effort_values(df, effort_col, prediction_method, fixed_value)
                
                # Calculate statistics
                total_rows = len(result_df)
                imputed_count = (result_df['Flag'] == 'IMPUTED').sum()
                ok_count = (result_df['Flag'] == 'OK').sum()
                
                st.success("✅ Validation completed successfully!")
                
                # Show summary
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Total Rows", total_rows)
                with col2:
                    st.metric("Valid Rows", ok_count)
                with col3:
                    st.metric("Imputed Rows", imputed_count)
                with col4:
                    st.metric("Success Rate", f"{(ok_count/total_rows*100):.1f}%")
                
                # Show results
                with st.expander("📊 Detailed Results", expanded=True):
                    st.dataframe(clean_dataframe_for_display(result_df), use_container_width=True)
                
                # Show imputation breakdown
                if imputed_count > 0:
                    with st.expander("🔍 Imputation Details"):
                        imputed_df = result_df[result_df['Flag'] == 'IMPUTED']
                        reason_counts = imputed_df['Imputation Reason'].value_counts()
                        
                        st.write("**Imputation Reasons:**")
                        for reason, count in reason_counts.items():
                            st.write(f"- {reason}: {count} rows")
                        
                        # Show sample
                        st.write("**Sample of Imputed Values:**")
                        sample_cols = [effort_col, 'Predicted effortExpenses', 'Imputation Reason']
                        available_cols = [col for col in sample_cols if col in imputed_df.columns]
                        st.dataframe(clean_dataframe_for_display(imputed_df[available_cols].head(10)), use_container_width=True)
                
                # Download section
                st.subheader("💾 Download Results")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Download full results
                    buf_full = io.BytesIO()
                    result_df.to_excel(buf_full, index=False, engine='openpyxl')
                    st.download_button(
                        "📥 Download Full Results (Excel)",
                        buf_full.getvalue(),
                        "validation_results.xlsx",
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                
                with col2:
                    # Download issues only
                    issues_df = result_df[result_df['Flag'] == 'IMPUTED']
                    if not issues_df.empty:
                        buf_issues = io.BytesIO()
                        issues_df.to_csv(buf_issues, index=False)
                        st.download_button(
                            "📥 Download Issues Only (CSV)",
                            buf_issues.getvalue(),
                            "validation_issues.csv",
                            "text/csv"
                        )
                
                # Teams notification
                if imputed_count > 0:
                    st.subheader("📢 Notify Team")
                    
                    webhook_url = st.text_input("Teams Webhook URL (optional)", 
                                              placeholder="https://outlook.office.com/webhook/...")
                    
                    if st.button("📤 Send Teams Notification"):
                        if webhook_url:
                            summary = (
                                f"🔧 Data Validation Complete\n\n"
                                f"📊 Summary:\n"
                                f"• Total rows: {total_rows}\n"
                                f"• Valid rows: {ok_count}\n"
                                f"• Imputed rows: {imputed_count}\n"
                                f"• Success rate: {ok_count/total_rows*100:.1f}%\n\n"
                                f"📁 Files available for download in the app."
                            )
                            
                            resp = post_to_teams(webhook_url, "Data Validation Complete", summary)
                            
                            if resp["ok"]:
                                st.success("✅ Teams notification sent!")
                            else:
                                st.error(f"❌ Failed to send notification: {resp['text']}")
                        else:
                            st.warning("⚠️ Please enter a Teams webhook URL")
                
            except Exception as e:
                st.error(f"❌ Validation failed: {str(e)}")
                st.write("Please check your data and try again.")

# Footer
st.markdown("---")
st.markdown("**🔧 Simple Data Validation Tool** - Reliable, fast, and easy to use")
