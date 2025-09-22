#!/usr/bin/env python3
"""
Simple test for the validation function
"""

import pandas as pd
import numpy as np
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the validation function
from app import validate_and_impute_effort_expenses_simple

def test_validation():
    """Test the validation function."""
    print("🧪 Testing validation function...")
    
    # Create test data
    test_data = pd.DataFrame({
        'Project': ['A', 'A', 'B', 'B', 'C'],
        'Manager': ['John', 'John', 'Jane', 'Jane', 'Bob'],
        'effortExpenses': [8.0, np.nan, 35.0, 0.1, 'invalid']
    })
    
    print("📊 Test data:")
    print(test_data)
    
    # Test different prediction methods
    methods = ["Fixed Value (7.5)", "Median of Valid Values", "Peer-based (by Project/Manager)"]
    
    for method in methods:
        print(f"\n🔧 Testing method: {method}")
        try:
            result = validate_and_impute_effort_expenses_simple(
                test_data, 'effortExpenses', method, 7.5, 'Project', 'Manager', None
            )
            
            print("✅ Validation completed successfully!")
            print("📈 Results:")
            print(f"  - Total rows: {len(result)}")
            print(f"  - Imputed rows: {(result['Flag'] == 'IMPUTED').sum()}")
            print(f"  - Valid rows: {(result['Flag'] == 'OK').sum()}")
            
            # Show sample results
            print("\n📋 Sample results:")
            sample_cols = ['effortExpenses', 'Predicted effortExpenses', 'Flag', 'Imputation Reason']
            print(result[sample_cols].head())
            
        except Exception as e:
            print(f"❌ Error with method {method}: {str(e)}")
    
    print("\n🎉 All tests completed!")

if __name__ == "__main__":
    test_validation()
