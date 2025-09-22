#!/usr/bin/env python3
"""
Sample Data Generator for Validation App Testing

This script creates a sample Excel file with various data quality issues
to test the validation functionality.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_sample_data():
    """Create sample data with various validation issues."""
    
    # Set random seed for reproducible results
    np.random.seed(42)
    
    # Generate sample data
    n_rows = 50
    
    # Project data
    projects = ['Project Alpha', 'Project Beta', 'Project Gamma', 'Project Delta', 'Project Epsilon']
    
    # Manager data
    managers = ['John Smith', 'Jane Doe', 'Bob Johnson', 'Alice Brown', 'Charlie Wilson']
    
    # PM data
    pms = ['Sarah Lee', 'Mike Chen', 'Emily Davis', 'David Kim', 'Lisa Wang']
    
    # Generate the dataframe
    data = {
        'Project': np.random.choice(projects, n_rows),
        'Project Manager': np.random.choice(pms, n_rows),
        'Manager': np.random.choice(managers, n_rows),
        'Actual Efforts PD': []
    }
    
    # Generate Actual Efforts PD with various issues
    for i in range(n_rows):
        # 20% missing values
        if np.random.random() < 0.2:
            data['Actual Efforts PD'].append(np.nan)
        # 10% over limit values
        elif np.random.random() < 0.1:
            data['Actual Efforts PD'].append(np.random.randint(31, 50))
        # 5% non-numeric values
        elif np.random.random() < 0.05:
            data['Actual Efforts PD'].append('Invalid')
        # 65% valid values
        else:
            data['Actual Efforts PD'].append(np.random.randint(1, 30))
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Add some additional columns for testing
    df['Status'] = np.random.choice(['Active', 'On Hold', 'Completed'], n_rows)
    df['Start Date'] = pd.date_range(start='2024-01-01', periods=n_rows, freq='D')
    df['Budget'] = np.random.randint(10000, 100000, n_rows)
    
    return df

def create_excel_file(filename='sample_validation_data.xlsx'):
    """Create and save sample Excel file."""
    
    df = create_sample_data()
    
    # Create Excel writer
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        # Main data sheet
        df.to_excel(writer, sheet_name='Project Data', index=False)
        
        # Summary sheet
        summary_data = {
            'Metric': ['Total Rows', 'Missing PD Values', 'Over Limit Values', 'Non-numeric Values', 'Valid Values'],
            'Count': [
                len(df),
                df['Actual Efforts PD'].isna().sum(),
                (df['Actual Efforts PD'].apply(lambda x: isinstance(x, (int, float)) and x > 30)).sum(),
                df['Actual Efforts PD'].apply(lambda x: not isinstance(x, (int, float)) and pd.notna(x)).sum(),
                df['Actual Efforts PD'].apply(lambda x: isinstance(x, (int, float)) and 0 <= x <= 30).sum()
            ]
        }
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # Data dictionary sheet
        dict_data = {
            'Column': ['Project', 'Project Manager', 'Manager', 'Actual Efforts PD', 'Status', 'Start Date', 'Budget'],
            'Description': [
                'Project name or identifier',
                'Project manager responsible for the project',
                'Line manager or people manager',
                'Actual effort in person-days (should be 1-30, missing values suggest 22)',
                'Current project status',
                'Project start date',
                'Project budget in dollars'
            ],
            'Data Type': ['Text', 'Text', 'Text', 'Numeric', 'Text', 'Date', 'Numeric'],
            'Validation Rules': [
                'Required',
                'Required',
                'Required',
                '1-30, missing → suggest 22',
                'Must be: Active, On Hold, or Completed',
                'Valid date',
                'Positive number'
            ]
        }
        
        dict_df = pd.DataFrame(dict_data)
        dict_df.to_excel(writer, sheet_name='Data Dictionary', index=False)
    
    print(f"Sample Excel file created: {filename}")
    print(f"File contains {len(df)} rows with various validation issues")
    print("\nExpected validation results:")
    print("- Missing PD values: Will suggest default value of 22")
    print("- Over limit values (>30): Will be flagged as OverLimit")
    print("- Non-numeric values: Will be flagged as NonNumeric")
    print("- Valid values (1-30): Will pass validation")
    
    return filename

if __name__ == "__main__":
    # Create sample data file
    filename = create_excel_file()
    
    print(f"\nFile '{filename}' is ready for testing the validation app!")
    print("Upload this file to test all validation scenarios.")
