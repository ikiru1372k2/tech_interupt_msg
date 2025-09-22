# Validation & Cleansing App

A lightweight web application to validate uploaded Excel files against clear, rule-based checks. The app never modifies your data - it only suggests values and creates issue lists for data quality problems.

## Features

- **Excel File Upload**: Support for .xlsx files with sheet selection
- **Smart Column Mapping**: Auto-detects columns with flexible name matching
- **Rule-based Validation**: Configurable validation rules via `rules.json`
- **Issue Reporting**: Generates detailed issue lists with suggested fixes
- **CSV Export**: Download validation results for further processing
- **Teams Integration**: Send notifications to stakeholders via Microsoft Teams webhook
- **Non-destructive**: Never modifies your uploaded files

## Current Validations

### Actual Efforts PD
- **Missing Values**: Suggests default value of 22
- **Over Limit**: Flags values greater than 30
- **Non-numeric**: Identifies invalid data types

## Quick Start

### Prerequisites
- Python 3.8 or higher
- Windows, macOS, or Linux

### Installation

1. **Clone or download the project**
   ```bash
   # Navigate to your desired directory
   cd validation_app
   ```

2. **Create virtual environment**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   
   # macOS/Linux
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Teams webhook** (optional)
   - Edit `.streamlit/secrets.toml`
   - Add your Teams Incoming Webhook URL:
     ```toml
     TEAMS_WEBHOOK = "https://outlook.office.com/webhook/..."
     ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser**
   - Navigate to `http://localhost:8501`
   - The app will open automatically

## Usage

### 1. Upload Excel File
- Click "Browse files" to select your .xlsx file
- Choose the appropriate sheet from the dropdown

### 2. Review Column Mapping
- The app automatically detects columns based on common names
- Review and override mappings if needed
- Map optional columns like Project, Project Manager, and Manager

### 3. Run Validation
- Select which validations to run
- Click "Run Validation" to process your data
- Review the results table

### 4. Download Results
- Download the issues CSV for further analysis
- The CSV includes original values, suggested values, and reasons

### 5. Send Notifications (Optional)
- Select recipients from the validation results
- Send Teams notifications with issue summaries
- Recipients can download the CSV from the app

## Configuration

### rules.json
Configure validation rules and column mapping candidates:

```json
{
  "validations": {
    "Actual Efforts PD": {
      "column_candidates": ["Actual Efforts PD", "Actual Efforts (PD)"],
      "default_if_null": 22,
      "max_value": 30,
      "severity": "error"
    }
  },
  "mapping_candidates": {
    "project": ["Project", "Project Name", "Project_ID"],
    "pm": ["Project Manager", "Proj Manager", "PM"],
    "manager": ["Manager", "People Manager", "Line Manager"]
  }
}
```

### Adding New Validations
1. Edit `rules.json` to add new validation rules
2. Update the validation logic in `app.py`
3. Add UI controls for the new validation

## Architecture

- **Frontend**: Streamlit web interface
- **Backend**: Python with pandas for data processing
- **Configuration**: JSON-based rules engine
- **Notifications**: Microsoft Teams webhook integration
- **Storage**: In-memory processing (no file persistence)

## Development

### Project Structure
```
validation_app/
├── app.py                 # Main Streamlit application
├── rules.json            # Validation rules configuration
├── requirements.txt      # Python dependencies
├── .streamlit/
│   └── secrets.toml     # Configuration secrets
├── docs/
│   ├── PRD.md           # Product Requirements Document
│   └── ARCHITECTURE.md  # Technical architecture
└── README.md            # This file
```

### Adding Features
- **New Validations**: Extend the validation engine in `app.py`
- **UI Improvements**: Modify the Streamlit interface
- **Integration**: Add new notification channels or data sources

## Troubleshooting

### Common Issues

1. **"Module not found" errors**
   - Ensure your virtual environment is activated
   - Run `pip install -r requirements.txt`

2. **Teams notifications not working**
   - Check your webhook URL in `.streamlit/secrets.toml`
   - Verify the webhook is active in Teams

3. **Excel file upload issues**
   - Ensure the file is a valid .xlsx format
   - Check file size (recommended < 10MB for performance)

4. **Column mapping problems**
   - Review the column names in your Excel file
   - Add new candidates to `rules.json` if needed

### Performance Tips

- **Large files**: Process files with < 10,000 rows for optimal performance
- **Memory usage**: The app processes files in memory, so ensure sufficient RAM
- **Column count**: Limit to essential columns for better performance

## Security & Compliance

- **Data Privacy**: Files are processed in memory only, never stored
- **Secrets Management**: Use Streamlit secrets for sensitive configuration
- **Access Control**: Basic access control (enhance with authentication in production)

## Future Enhancements

- **Additional Validation Rules**: Date ranges, code lists, format checks
- **Email Notifications**: Microsoft Graph integration
- **Audit Logging**: Database-backed activity tracking
- **Machine Learning**: Anomaly detection and smart suggestions
- **API Endpoints**: RESTful API for integration
- **User Management**: Authentication and role-based access control

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the documentation in the `docs/` folder
3. Check the Streamlit logs for error details

## License

This project is provided as-is for internal use. Modify and extend according to your organization's needs.
