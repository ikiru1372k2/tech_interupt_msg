# 🤖 ML-Powered Validation & Imputation Tool

An advanced data quality solution that uses machine learning to predict and correct missing or invalid `effortExpenses` values in project management datasets. The tool combines LightGBM-based predictions with intelligent fallback strategies to ensure robust data quality and comprehensive validation.

## ✨ Key Features

### 🎯 ML-Powered Predictions
- **LightGBM Model**: Advanced gradient boosting for accurate predictions
- **Feature Engineering**: Automatic creation of time, categorical, and numeric features
- **Confidence Scoring**: Prediction reliability indicators
- **Fallback Strategy**: Peer-based prediction when ML unavailable

### 📊 Comprehensive Data Validation
- **Missing Value Detection**: Identify and predict missing effort values
- **Range Validation**: Detect and correct values outside 0.25-30 range
- **Type Validation**: Handle non-numeric values intelligently
- **Outlier Detection**: Flag rows with missing required fields

### 🔧 Smart Column Mapping
- **Fuzzy Matching**: Intelligent column detection and mapping
- **Flexible Input**: Support for various column naming conventions
- **Real-time Preview**: Live data preview with statistics
- **Validation Rules**: Configurable validation parameters

### 📈 Rich Output & Analytics
- **Enhanced Dataset**: Original data + new ML-generated columns
- **Validation Reports**: Detailed quality assessment and metrics
- **Interactive Visualizations**: Charts and graphs for data analysis
- **Export Options**: Excel and CSV download formats

### 🔔 Stakeholder Communication
- **Teams Integration**: Microsoft Teams notifications
- **Stakeholder Selection**: Choose notification recipients
- **Summary Reports**: Automated quality summaries
- **Audit Trail**: Complete action logging

## 🚀 Quick Start

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd validation_app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

### Basic Usage

1. **Upload Excel File**: Drag and drop your .xlsx file
2. **Map Columns**: Verify automatic column detection
3. **Configure ML**: Adjust ML and validation settings
4. **Run Validation**: Click "Run ML Validation & Imputation"
5. **Review Results**: Explore enhanced dataset and metrics
6. **Download Results**: Export cleaned data and reports
7. **Notify Stakeholders**: Send Teams notifications

## 📊 Data Model

### Input Columns (Original Dataset)

#### Identity & Context
- **Country**: Project execution country
- **Business Unit (Project)**: Business unit or project type
- **Customer name**: Client or customer name
- **Project No.**: Unique project identifier
- **Project**: Project name or title
- **Project State**: Current project status
- **Project Country Manager**: Country-level manager
- **Project Manager**: Project manager responsible
- **Project Category**: Type of project (SAP, Cloud, etc.)

#### Task & Assignment
- **SubProject Name**: Sub-project or module name
- **Task Name**: Specific task or activity
- **First Name**: Employee first name
- **Last Name**: Employee last name
- **Function**: Employee role or function

#### Financials
- **Cost Rate**: Cost per hour/day
- **EPR (Employee Project Rate)**: Employee project rate
- **Effort (H)**: Total effort in hours (optional)

#### Time & Versioning
- **Start Date**: Task start date
- **End Date**: Task end date
- **Period**: Time period (YYYY-MM)
- **Version**: Version number

#### Target Column
- **effortExpenses**: Actual efforts per day (0.25-30 range)

### Output Columns (Generated)

#### ML Predictions
- **Predicted effortExpenses**: ML/peer-based predictions
- **Imputation Reason**: Why prediction was needed
- **Flag**: Data quality status (OK/IMPUTED/OUTLIER)

#### Normalized Data
- **Project ID**: Standardized project identifier
- **Normalized Period**: Standardized time format (YYYY-MM)
- **Start Date ISO**: ISO format start date
- **End Date ISO**: ISO format end date

## 🤖 Machine Learning Pipeline

### Feature Engineering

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

## 🔧 Configuration

### ML Configuration (`rules.json`)
```json
{
  "ml_config": {
    "min_training_samples": 50,
    "confidence_threshold": 0.7,
    "fallback_methods": ["peer_based", "median", "fixed"],
    "peer_grouping_columns": ["Project", "Project Manager", "Function"],
    "feature_columns": [...],
    "categorical_encoding": "label",
    "time_features": true,
    "outlier_detection": "iqr"
  }
}
```

### Validation Rules
```json
{
  "validations": {
    "effortExpenses": {
      "min_value": 0.25,
      "max_value": 30,
      "default_fallback": 7.5,
      "severity": "error"
    }
  }
}
```

## 📈 Performance Metrics

### Model Performance
- **MAE (Mean Absolute Error)**: Average prediction error
- **RMSE (Root Mean Square Error)**: Prediction error magnitude
- **R² Score**: Model fit quality
- **Confidence Score**: Prediction reliability

### Business Metrics
- **Imputation Rate**: Percentage of values predicted
- **Accuracy Rate**: Percentage of correct predictions
- **Coverage Rate**: Percentage of data processed
- **Outlier Rate**: Percentage of invalid rows

## 🧪 Testing

### Run Test Suite
```bash
python test_validation.py
```

### Generate Sample Data
```bash
python sample_data.py
```

### Test Scenarios
- **Valid Data**: Normal effort values (0.25-30)
- **Missing Values**: Empty or null effort values
- **Over-limit Values**: Values > 30
- **Under-limit Values**: Values < 0.25
- **Non-numeric Values**: Invalid data types
- **Missing Required Fields**: Incomplete records

## 📚 Documentation

- **[Architecture Guide](docs/ARCHITECTURE.md)**: Technical architecture and design
- **[Product Requirements](docs/PRD.md)**: Detailed requirements and specifications
- **[API Reference](docs/API.md)**: Function and class documentation

## 🔒 Security & Compliance

### Data Privacy
- **No Data Persistence**: All processing in memory
- **Secure File Handling**: Temporary file processing only
- **No External Transmission**: Data stays local
- **Audit Trail**: Complete action logging

### Compliance
- **GDPR Compliance**: Data protection standards
- **Audit Requirements**: Complete action logging
- **Access Control**: Secure file handling
- **Data Retention**: No data persistence

## 🚀 Deployment

### Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

### Production Deployment
```bash
# Install with production dependencies
pip install -r requirements.txt

# Configure environment variables
export TEAMS_WEBHOOK="your_teams_webhook_url"

# Run with production settings
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
```

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/new-feature`
3. **Make your changes**: Implement and test your changes
4. **Run tests**: `python test_validation.py`
5. **Commit changes**: `git commit -m "Add new feature"`
6. **Push to branch**: `git push origin feature/new-feature`
7. **Create Pull Request**: Submit your changes for review

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Getting Help
- **Documentation**: Check the docs folder for detailed guides
- **Issues**: Create an issue for bugs or feature requests
- **Discussions**: Use GitHub discussions for questions

### Common Issues
- **Memory Issues**: Reduce dataset size or increase system memory
- **Performance**: Check ML model configuration and feature selection
- **Data Quality**: Verify input data format and column mapping

## 🔮 Roadmap

### Short-term (3-6 months)
- Advanced visualization features
- Enhanced ML model performance
- Additional export formats
- Improved user interface

### Medium-term (6-12 months)
- Real-time data processing
- API integration capabilities
- Advanced analytics features
- Cloud deployment options

### Long-term (12+ months)
- Deep learning integration
- Automated model retraining
- Enterprise features
- Multi-tenant architecture

## 🙏 Acknowledgments

- **LightGBM**: Microsoft's gradient boosting framework
- **Streamlit**: Rapid web app development
- **scikit-learn**: Machine learning utilities
- **pandas**: Data manipulation and analysis

---

**Built with ❤️ for data quality and machine learning**