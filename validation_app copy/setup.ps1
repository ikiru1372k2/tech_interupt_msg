# Validation App Setup Script for PowerShell
# Run this script in PowerShell with: .\setup.ps1

Write-Host "========================================" -ForegroundColor Green
Write-Host "Validation App Setup Script" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from https://python.org" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Create virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
try {
    python -m venv .venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Failed to create virtual environment" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
try {
    & .\.venv\Scripts\Activate.ps1
    Write-Host "✓ Virtual environment activated" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Failed to activate virtual environment" -ForegroundColor Red
    Write-Host "You may need to run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
try {
    pip install -r requirements.txt
    Write-Host "✓ Dependencies installed" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Failed to install dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Setup completed successfully!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Configure your Teams webhook in .streamlit\secrets.toml (optional)" -ForegroundColor White
Write-Host "2. Run the app with: streamlit run app.py" -ForegroundColor White
Write-Host "3. Open your browser to http://localhost:8501" -ForegroundColor White
Write-Host ""

# Ask if user wants to run the app now
$runNow = Read-Host "Do you want to run the app now? (y/n)"
if ($runNow -eq "y" -or $runNow -eq "Y") {
    Write-Host "Starting the validation app..." -ForegroundColor Yellow
    streamlit run app.py
} else {
    Write-Host "Setup complete! Run 'streamlit run app.py' when ready." -ForegroundColor Green
    Read-Host "Press Enter to exit"
}
