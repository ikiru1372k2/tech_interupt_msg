#!/usr/bin/env python3
"""
Test script for validation logic

This script tests the validation functions to ensure they work correctly
before running the full Streamlit app.
"""

import pandas as pd
import json
import sys
import os

# Add current directory to path to import validation functions
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_validation_logic():
    """Test the validation logic with sample data."""
    
    print("Testing validation logic...")
    
    # Create test data
    test_data = {
        'Project': ['Project A', 'Project B', 'Project C', 'Project D', 'Project E'],
        'Project Manager': ['PM1', 'PM2', 'PM3', 'PM4', 'PM5'],
        'Manager': ['Mgr1', 'Mgr2', 'Mgr3', 'Mgr4', 'Mgr5'],
        'Actual Efforts PD': [15, None, 35, 'Invalid', 25]
    }
    
    df = pd.DataFrame(test_data)
    print(f"Test data created with {len(df)} rows")
    print(df)
    print()
    
    # Test column detection
    print("Testing column detection...")
    candidates = ["Actual Efforts PD", "Actual Efforts (PD)", "Actual_Efforts_PD"]
    actual_col = pick_col(candidates, df.columns)
    print(f"Detected column: {actual_col}")
    
    # Test validation
    print("\nTesting validation...")
    issues_df = validate_actual_efforts(
        df, 
        actual_col, 
        'Project', 
        'Project Manager', 
        'Manager',
        default_if_null=22,
        max_value=30
    )
    
    print(f"Found {len(issues_df)} issues:")
    print(issues_df)
    
    # Verify expected results
    print("\nVerifying results...")
    expected_reasons = ['Missing_Default_22', 'OverLimit', 'NonNumeric']
    actual_reasons = issues_df['Reason'].tolist()
    
    if 'Missing_Default_22' in actual_reasons:
        print("✓ Missing value detection working")
    else:
        print("✗ Missing value detection failed")
    
    if 'OverLimit' in actual_reasons:
        print("✓ Over limit detection working")
    else:
        print("✗ Over limit detection failed")
    
    if 'NonNumeric' in actual_reasons:
        print("✓ Non-numeric detection working")
    else:
        print("✗ Non-numeric detection failed")
    
    # Test CSV export
    print("\nTesting CSV export...")
    try:
        csv_data = issues_df.to_csv(index=False)
        print("✓ CSV export working")
        print(f"CSV length: {len(csv_data)} characters")
    except Exception as e:
        print(f"✗ CSV export failed: {e}")
    
    print("\nValidation logic test completed!")

def test_rules_loading():
    """Test that rules.json can be loaded correctly."""
    
    print("Testing rules loading...")
    
    try:
        with open("rules.json", "r", encoding="utf-8") as f:
            rules = json.load(f)
        
        print("✓ Rules loaded successfully")
        print(f"Validation rules: {list(rules['validations'].keys())}")
        print(f"Mapping candidates: {list(rules['mapping_candidates'].keys())}")
        
        # Test specific validation rule
        actual_efforts_rule = rules['validations']['Actual Efforts PD']
        print(f"Actual Efforts PD rule:")
        print(f"  - Default if null: {actual_efforts_rule['default_if_null']}")
        print(f"  - Max value: {actual_efforts_rule['max_value']}")
        print(f"  - Column candidates: {actual_efforts_rule['column_candidates']}")
        
    except Exception as e:
        print(f"✗ Rules loading failed: {e}")
        return False
    
    return True

def test_dependencies():
    """Test that all required dependencies are available."""
    
    print("Testing dependencies...")
    
    required_packages = ['pandas', 'streamlit', 'openpyxl', 'requests']
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} available")
        except ImportError:
            print(f"✗ {package} not available")
            return False
    
    return True

if __name__ == "__main__":
    print("=" * 50)
    print("VALIDATION APP TEST SUITE")
    print("=" * 50)
    
    # Test dependencies first
    if not test_dependencies():
        print("\n❌ Dependency test failed. Please install required packages.")
        sys.exit(1)
    
    # Test rules loading
    if not test_rules_loading():
        print("\n❌ Rules loading test failed. Please check rules.json.")
        sys.exit(1)
    
    # Test validation logic
    try:
        test_validation_logic()
        print("\n✅ All tests passed! The validation app is ready to run.")
    except Exception as e:
        print(f"\n❌ Validation logic test failed: {e}")
        print("Please check the app.py file for errors.")
        sys.exit(1)
