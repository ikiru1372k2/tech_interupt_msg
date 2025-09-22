#!/usr/bin/env python3
"""
Enhanced Sample Data Generator for ML-Powered Validation App

This script creates comprehensive sample data with all the new columns
and various data quality scenarios to test the ML validation functionality.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def create_comprehensive_sample_data():
    """Create comprehensive sample data with all new columns and scenarios."""
    
    # Set random seed for reproducible results
    np.random.seed(42)
    random.seed(42)
    
    # Generate sample data
    n_rows = 100
    
    # Identity & Context data
    countries = ['India', 'USA', 'UK', 'Germany', 'Singapore']
    business_units = ['Digital Transformation', 'Cloud Migration', 'SAP Implementation', 'Data Analytics', 'AI/ML']
    customers = ['Tata Steel', 'Microsoft', 'Amazon', 'Google', 'IBM', 'Accenture', 'TCS', 'Infosys']
    project_categories = ['SAP Implementation', 'Cloud Migration', 'Data Analytics', 'AI/ML', 'DevOps']
    
    # Project data
    project_numbers = [f'PRJ-{1000+i}' for i in range(20)]
    projects = [
        'HR Analytics Platform', 'Customer Data Migration', 'ERP Modernization',
        'Cloud Infrastructure Setup', 'AI Chatbot Development', 'Data Lake Implementation',
        'Microservices Architecture', 'Mobile App Development', 'Security Enhancement',
        'Process Automation', 'BI Dashboard Creation', 'API Gateway Setup',
        'Database Optimization', 'Legacy System Migration', 'Real-time Analytics',
        'Machine Learning Pipeline', 'DevOps Implementation', 'Quality Assurance',
        'Performance Testing', 'User Experience Enhancement'
    ]
    
    project_states = ['Active', 'On Hold', 'Completed', 'Planning', 'In Review']
    project_managers = [
        'Ananya Sharma', 'Ravi Kumar', 'Priya Patel', 'Arjun Mehta', 'Sneha Singh',
        'Vikram Joshi', 'Deepika Agarwal', 'Rajesh Gupta', 'Kavya Reddy', 'Suresh Nair'
    ]
    project_country_managers = [
        'John Smith', 'Sarah Johnson', 'Michael Brown', 'Emily Davis', 'David Wilson',
        'Lisa Anderson', 'Robert Taylor', 'Jennifer Martinez', 'William Garcia', 'Ashley Rodriguez'
    ]
    
    # Task & Assignment data
    subprojects = [
        'Data Migration', 'API Development', 'UI/UX Design', 'Testing', 'Deployment',
        'Configuration', 'Integration', 'Documentation', 'Training', 'Support'
    ]
    
    task_names = [
        'ETL Pipeline Development', 'Database Schema Design', 'API Endpoint Creation',
        'Frontend Component Development', 'Unit Test Writing', 'Integration Testing',
        'Performance Optimization', 'Security Implementation', 'Code Review',
        'Documentation Writing', 'User Training', 'Bug Fixing', 'Feature Enhancement',
        'Data Validation', 'System Monitoring', 'Backup Configuration',
        'Load Testing', 'User Acceptance Testing', 'Deployment Scripting',
        'Environment Setup'
    ]
    
    first_names = [
        'Arjun', 'Priya', 'Rahul', 'Sneha', 'Vikram', 'Deepika', 'Rajesh', 'Kavya',
        'Suresh', 'Ananya', 'Ravi', 'Pooja', 'Amit', 'Shruti', 'Nikhil', 'Riya',
        'Karan', 'Neha', 'Siddharth', 'Pallavi', 'Rohit', 'Divya', 'Akshay', 'Meera'
    ]
    
    last_names = [
        'Mehta', 'Sharma', 'Patel', 'Singh', 'Joshi', 'Agarwal', 'Gupta', 'Reddy',
        'Nair', 'Kumar', 'Verma', 'Yadav', 'Mishra', 'Pandey', 'Tiwari', 'Chopra',
        'Malhotra', 'Bansal', 'Arora', 'Khanna', 'Saxena', 'Goyal', 'Bhatia', 'Kapoor'
    ]
    
    functions = [
        'Data Engineer', 'Software Developer', 'QA Engineer', 'DevOps Engineer',
        'Business Analyst', 'Project Manager', 'Solution Architect', 'UI/UX Designer',
        'Database Administrator', 'System Administrator', 'Technical Writer',
        'Scrum Master', 'Product Owner', 'Data Scientist', 'ML Engineer'
    ]
    
    # Generate the main dataframe
    data = {
        # Identity & Context
        'Country': np.random.choice(countries, n_rows),
        'Business Unit (Project)': np.random.choice(business_units, n_rows),
        'Customer name': np.random.choice(customers, n_rows),
        'Project No.': np.random.choice(project_numbers, n_rows),
        'Project': np.random.choice(projects, n_rows),
        'Project State': np.random.choice(project_states, n_rows),
        'Project Country Manager': np.random.choice(project_country_managers, n_rows),
        'Project Manager': np.random.choice(project_managers, n_rows),
        'Project Category': np.random.choice(project_categories, n_rows),
        
        # Task & Assignment
        'SubProject Name': np.random.choice(subprojects, n_rows),
        'Task Name': np.random.choice(task_names, n_rows),
        'First Name': np.random.choice(first_names, n_rows),
        'Last Name': np.random.choice(last_names, n_rows),
        'Function': np.random.choice(functions, n_rows),
        
        # Financials
        'Cost Rate': np.random.uniform(30, 100, n_rows).round(2),
        'EPR (Employee Project Rate)': np.random.uniform(25, 90, n_rows).round(1),
        'Effort (H)': np.random.uniform(40, 200, n_rows).round(0),
        
        # Time & Versioning
        'Start Date': [],
        'End Date': [],
        'Period': [],
        'Version': np.random.choice([1, 2, 3, 4, 5], n_rows),
        
        # Core Target Column - effortExpenses with various issues
        'effortExpenses': []
    }
    
    # Generate realistic date ranges
    base_date = datetime(2025, 1, 1)
    for i in range(n_rows):
        # Start date: random date in 2025
        start_days = random.randint(0, 300)
        start_date = base_date + timedelta(days=start_days)
        
        # End date: 1-30 days after start
        duration_days = random.randint(1, 30)
        end_date = start_date + timedelta(days=duration_days)
        
        data['Start Date'].append(start_date.strftime('%Y-%m-%d'))
        data['End Date'].append(end_date.strftime('%Y-%m-%d'))
        data['Period'].append(start_date.strftime('%Y-%m'))
    
    # Generate effortExpenses with various data quality issues
    for i in range(n_rows):
        rand = random.random()
        
        # 15% missing values
        if rand < 0.15:
            data['effortExpenses'].append(np.nan)
        # 10% over-limit values (>30)
        elif rand < 0.25:
            data['effortExpenses'].append(random.uniform(31, 50))
        # 5% under-limit values (<0.25)
        elif rand < 0.30:
            data['effortExpenses'].append(random.uniform(0.1, 0.24))
        # 5% non-numeric values
        elif rand < 0.35:
            data['effortExpenses'].append(random.choice(['Invalid', 'N/A', 'TBD', 'Error']))
        # 65% valid values (0.25 to 30)
        else:
            data['effortExpenses'].append(random.uniform(0.5, 25))
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Add some additional realistic columns
    df['Status'] = np.random.choice(['Active', 'Completed', 'On Hold', 'Planning'], n_rows)
    df['Priority'] = np.random.choice(['High', 'Medium', 'Low'], n_rows)
    df['Complexity'] = np.random.choice(['Simple', 'Medium', 'Complex'], n_rows)
    
    return df

def create_excel_file(filename='ml_validation_sample_data.xlsx'):
    """Create and save comprehensive sample Excel file."""
    
    df = create_comprehensive_sample_data()
    
    # Create Excel writer
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        # Main data sheet
        df.to_excel(writer, sheet_name='Project Data', index=False)
        
        # Summary sheet with statistics
        summary_data = {
            'Metric': [
                'Total Rows',
                'Missing effortExpenses',
                'Over-limit effortExpenses (>30)',
                'Under-limit effortExpenses (<0.25)',
                'Non-numeric effortExpenses',
                'Valid effortExpenses (0.25-30)',
                'Unique Projects',
                'Unique Project Managers',
                'Unique Functions',
                'Date Range (Start)',
                'Date Range (End)'
            ],
            'Count/Value': [
                len(df),
                df['effortExpenses'].isna().sum(),
                (df['effortExpenses'].apply(lambda x: isinstance(x, (int, float)) and x > 30)).sum(),
                (df['effortExpenses'].apply(lambda x: isinstance(x, (int, float)) and x < 0.25)).sum(),
                df['effortExpenses'].apply(lambda x: not isinstance(x, (int, float)) and pd.notna(x)).sum(),
                df['effortExpenses'].apply(lambda x: isinstance(x, (int, float)) and 0.25 <= x <= 30).sum(),
                df['Project'].nunique(),
                df['Project Manager'].nunique(),
                df['Function'].nunique(),
                df['Start Date'].min(),
                df['Start Date'].max()
            ]
        }
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # Data dictionary sheet
        dict_data = {
            'Column': [
                'Country', 'Business Unit (Project)', 'Customer name', 'Project No.', 'Project',
                'Project State', 'Project Country Manager', 'Project Manager', 'Project Category',
                'SubProject Name', 'Task Name', 'First Name', 'Last Name', 'Function',
                'Cost Rate', 'EPR (Employee Project Rate)', 'Effort (H)',
                'Start Date', 'End Date', 'Period', 'Version',
                'effortExpenses', 'Status', 'Priority', 'Complexity'
            ],
            'Description': [
                'Country where project is executed',
                'Business unit or project type',
                'Customer or client name',
                'Unique project number/code',
                'Project name or title',
                'Current project state/status',
                'Country manager responsible',
                'Project manager responsible',
                'Category of the project',
                'Sub-project or module name',
                'Specific task or activity name',
                'Employee first name',
                'Employee last name',
                'Employee function or role',
                'Cost rate per hour/day',
                'Employee project rate',
                'Total effort in hours (optional)',
                'Task start date',
                'Task end date',
                'Time period in YYYY-MM format',
                'Version number',
                'Actual efforts per day (TARGET COLUMN)',
                'Task status',
                'Task priority level',
                'Task complexity level'
            ],
            'Data Type': [
                'Text', 'Text', 'Text', 'Text', 'Text',
                'Text', 'Text', 'Text', 'Text',
                'Text', 'Text', 'Text', 'Text', 'Text',
                'Numeric', 'Numeric', 'Numeric',
                'Date', 'Date', 'Text', 'Numeric',
                'Numeric', 'Text', 'Text', 'Text'
            ],
            'Validation Rules': [
                'Required', 'Required', 'Required', 'Required', 'Required',
                'Must be: Active, On Hold, Completed, Planning, In Review',
                'Required', 'Required', 'Required',
                'Required', 'Required', 'Required', 'Required', 'Required',
                'Positive number', 'Positive number', 'Positive number',
                'Valid date format (YYYY-MM-DD)', 'Valid date format (YYYY-MM-DD)', 'YYYY-MM format', 'Positive integer',
                '0.25-30, missing/overlimit → ML prediction',
                'Must be: Active, Completed, On Hold, Planning',
                'Must be: High, Medium, Low',
                'Must be: Simple, Medium, Complex'
            ],
            'Example Values': [
                'India', 'Digital Transformation', 'Tata Steel', 'PRJ-1001', 'HR Analytics Platform',
                'Active', 'John Smith', 'Ananya Sharma', 'SAP Implementation',
                'Data Migration', 'ETL Pipeline Development', 'Arjun', 'Mehta', 'Data Engineer',
                '50.00', '45.5', '120',
                '2025-07-01', '2025-07-15', '2025-07', '2',
                '8.0', 'Active', 'High', 'Medium'
            ]
        }
        
        dict_df = pd.DataFrame(dict_data)
        dict_df.to_excel(writer, sheet_name='Data Dictionary', index=False)
        
        # Expected ML results sheet
        expected_results = {
            'Scenario': [
                'Valid Values (0.25-30)',
                'Missing Values',
                'Over-limit Values (>30)',
                'Under-limit Values (<0.25)',
                'Non-numeric Values',
                'Missing Required Fields',
                'Long Duration Tasks (>30 days)',
                'Weekend Tasks',
                'High Priority Tasks',
                'Complex Tasks'
            ],
            'Expected Flag': [
                'OK', 'IMPUTED', 'IMPUTED', 'IMPUTED', 'IMPUTED',
                'OUTLIER', 'OK', 'OK', 'OK', 'OK'
            ],
            'Expected Imputation Reason': [
                '', 'missing', 'overlimit', 'underlimit', 'non_numeric',
                'missing_required_fields', '', '', '', ''
            ],
            'Prediction Method': [
                'None', 'ML/Peer-based', 'ML/Peer-based', 'ML/Peer-based', 'ML/Peer-based',
                'None', 'None', 'None', 'None', 'None'
            ],
            'Notes': [
                'No action needed',
                'ML model predicts based on similar tasks',
                'Value capped at 30, then ML prediction',
                'Value floored at 0.25, then ML prediction',
                'Invalid value replaced with ML prediction',
                'Row flagged as outlier, no prediction',
                'May have different effort patterns',
                'May have different effort patterns',
                'May have higher effort requirements',
                'May have higher effort requirements'
            ]
        }
        
        expected_df = pd.DataFrame(expected_results)
        expected_df.to_excel(writer, sheet_name='Expected ML Results', index=False)
    
    print(f"✅ Comprehensive sample Excel file created: {filename}")
    print(f"📊 File contains {len(df)} rows with realistic project data")
    print(f"🎯 Target column 'effortExpenses' has various data quality issues")
    print(f"🤖 Ready for ML validation and imputation testing")
    
    print("\n📋 Expected validation results:")
    print("- Missing effortExpenses: Will be predicted using ML/peer analysis")
    print("- Over-limit values (>30): Will be capped and predicted")
    print("- Under-limit values (<0.25): Will be floored and predicted")
    print("- Non-numeric values: Will be replaced with predictions")
    print("- Valid values (0.25-30): Will remain unchanged")
    print("- Missing required fields: Will be flagged as outliers")
    
    print("\n🔧 New columns that will be added by the ML tool:")
    print("- Predicted effortExpenses: ML/peer-based predictions")
    print("- Imputation Reason: Why prediction was needed")
    print("- Flag: OK/IMPUTED/OUTLIER status")
    print("- Project ID: Normalized project identifier")
    print("- Normalized Period: Standardized time format")
    print("- Start Date ISO / End Date ISO: Standardized date formats")
    
    return filename

def create_test_scenarios():
    """Create specific test scenarios for validation."""
    
    scenarios = {
        'Perfect Data': {
            'effortExpenses': [8.0, 12.5, 6.0, 15.0, 9.5],
            'expected_flag': ['OK'] * 5,
            'expected_reason': [''] * 5
        },
        'Missing Values': {
            'effortExpenses': [np.nan, np.nan, 8.0, np.nan, 12.0],
            'expected_flag': ['IMPUTED', 'IMPUTED', 'OK', 'IMPUTED', 'OK'],
            'expected_reason': ['missing', 'missing', '', 'missing', '']
        },
        'Over-limit Values': {
            'effortExpenses': [35.0, 45.0, 8.0, 50.0, 12.0],
            'expected_flag': ['IMPUTED', 'IMPUTED', 'OK', 'IMPUTED', 'OK'],
            'expected_reason': ['overlimit', 'overlimit', '', 'overlimit', '']
        },
        'Mixed Issues': {
            'effortExpenses': [np.nan, 35.0, 8.0, 'Invalid', 0.1],
            'expected_flag': ['IMPUTED', 'IMPUTED', 'OK', 'IMPUTED', 'IMPUTED'],
            'expected_reason': ['missing', 'overlimit', '', 'non_numeric', 'underlimit']
        }
    }
    
    return scenarios

if __name__ == "__main__":
    # Create comprehensive sample data file
    filename = create_excel_file()
    
    print(f"\n🎉 File '{filename}' is ready for ML validation testing!")
    print("📤 Upload this file to test all ML prediction scenarios.")
    print("🔍 The tool will automatically detect issues and apply ML-based imputation.")
    
    # Show test scenarios
    print("\n🧪 Test Scenarios Included:")
    scenarios = create_test_scenarios()
    for scenario_name, data in scenarios.items():
        print(f"\n{scenario_name}:")
        for i, (effort, flag, reason) in enumerate(zip(data['effortExpenses'], data['expected_flag'], data['expected_reason'])):
            print(f"  Row {i+1}: effortExpenses={effort} → Flag={flag}, Reason={reason}")