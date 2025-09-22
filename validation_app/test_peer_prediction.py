#!/usr/bin/env python3
"""
Test peer-based prediction specifically
"""

import pandas as pd
import numpy as np
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the validation function
from app import calculate_peer_based_prediction, validate_and_impute_effort_expenses_simple

def test_peer_prediction():
    """Test peer-based prediction specifically."""
    print("🧪 Testing peer-based prediction...")
    
    # Create test data with clear groups
    test_data = pd.DataFrame({
        'Project': ['Project A', 'Project A', 'Project A', 'Project B', 'Project B', 'Project C'],
        'Manager': ['John', 'John', 'John', 'Jane', 'Jane', 'Bob'],
        'effortExpenses': [8.0, np.nan, 9.0, 12.0, np.nan, np.nan]
    })
    
    print("📊 Test data:")
    print(test_data)
    print()
    
    # Test peer-based prediction
    print("🔍 Testing peer-based prediction by Project and Manager...")
    
    group_cols = ['Project', 'Manager']
    target_col = 'effortExpenses'
    
    try:
        predictions = calculate_peer_based_prediction(test_data, group_cols, target_col)
        print("✅ Peer-based prediction completed!")
        print(f"📈 Predictions: {predictions}")
        print()
        
        # Test full validation
        print("🔧 Testing full validation with peer-based method...")
        result = validate_and_impute_effort_expenses_simple(
            test_data, 'effortExpenses', "Peer-based (by Project/Manager)", 7.5, 
            'Project', 'Manager', None
        )
        
        print("✅ Full validation completed!")
        print("📋 Results:")
        result_cols = ['Project', 'Manager', 'effortExpenses', 'Predicted effortExpenses', 'Flag', 'Imputation Reason']
        print(result[result_cols])
        
        # Check imputed rows
        imputed_count = (result['Flag'] == 'IMPUTED').sum()
        print(f"\n📊 Summary:")
        print(f"  - Total rows: {len(result)}")
        print(f"  - Imputed rows: {imputed_count}")
        print(f"  - Valid rows: {len(result) - imputed_count}")
        
        if imputed_count > 0:
            print("✅ Peer-based prediction is working! Rows are being imputed.")
        else:
            print("❌ No rows were imputed. There might be an issue.")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_peer_prediction()
