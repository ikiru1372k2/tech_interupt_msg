# 🚀 Complete Setup & Deployment Guide

## Table of Contents
1. [Quick Start (5 minutes)](#quick-start-5-minutes)
2. [Detailed Installation](#detailed-installation)
3. [Configuration Setup](#configuration-setup)
4. [Testing & Validation](#testing--validation)
5. [Production Deployment](#production-deployment)
6. [Docker Deployment](#docker-deployment)
7. [Cloud Deployment](#cloud-deployment)
8. [Monitoring & Maintenance](#monitoring--maintenance)
9. [Troubleshooting](#troubleshooting)
10. [Advanced Configuration](#advanced-configuration)

---

## 🚀 Quick Start (5 minutes)

### Prerequisites Check
```bash
# Check Python version (3.8+ required)
python --version

# Check if pip is available
pip --version

# Check available disk space (at least 1GB)
df -h  # Linux/Mac
dir C:\  # Windows
```

### One-Command Setup
```bash
# Clone or download the project
git clone <repository-url> validation_app
cd validation_app

# Create virtual environment and install dependencies
python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt

# Run the application
streamlit run app.py
```

**That's it!** Your application should be running at `http://localhost:8501`

---

## 📋 Detailed Installation

### Step 1: System Requirements

#### Minimum Requirements
- **OS**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 1GB free space
- **Network**: Internet connection (for Teams notifications)

#### Recommended Requirements
- **OS**: Windows 11, macOS 12+, or Linux (Ubuntu 20.04+)
- **Python**: 3.9 or higher
- **RAM**: 8GB or more
- **Storage**: 5GB free space
- **Network**: Stable internet connection

### Step 2: Download Project

#### Option A: Git Clone
```bash
# Clone repository
git clone <repository-url> validation_app
cd validation_app

# Verify files
ls -la
```

#### Option B: Download ZIP
```bash
# Download ZIP file
wget <download-url> -O validation_app.zip

# Extract ZIP
unzip validation_app.zip
cd validation_app

# Verify files
ls -la
```

#### Option C: Manual Download
1. Download the project ZIP file
2. Extract to your desired location
3. Navigate to the extracted folder
4. Verify all files are present

### Step 3: Python Environment Setup

#### Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

#### Verify Virtual Environment
```bash
# Check Python path
which python  # Should point to .venv/bin/python

# Check pip path
which pip     # Should point to .venv/bin/pip
```

### Step 4: Install Dependencies

#### Install Required Packages
```bash
# Install all dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

#### Expected Dependencies
```
streamlit==1.36.0
pandas==2.2.2
openpyxl==3.1.5
requests==2.32.3
lightgbm==4.1.0
scikit-learn==1.3.0
numpy==1.24.0
```

#### Troubleshoot Installation Issues
```bash
# If pip install fails, try upgrading pip
python -m pip install --upgrade pip

# If specific package fails, install individually
pip install streamlit
pip install pandas
pip install openpyxl
pip install requests
pip install lightgbm
pip install scikit-learn
```

### Step 5: Verify Installation

#### Test Python Imports
```bash
python -c "
import streamlit as st
import pandas as pd
import openpyxl
import requests
import lightgbm as lgb
import sklearn
print('✅ All dependencies installed successfully')
"
```

#### Test Application Startup
```bash
# Start application in background
streamlit run app.py &

# Check if application is running
curl http://localhost:8501

# Stop application
pkill -f streamlit
```

---

## ⚙️ Configuration Setup

### Step 1: Basic Configuration

#### Create Configuration Directory
```bash
# Create .streamlit directory
mkdir -p .streamlit

# Set proper permissions
chmod 755 .streamlit
```

#### Configure Streamlit Settings
```bash
# Create config.toml
cat > .streamlit/config.toml << EOF
[server]
port = 8501
address = "localhost"
headless = false

[logger]
level = "info"

[browser]
gatherUsageStats = false
EOF
```

#### Configure Secrets
```bash
# Create secrets.toml
cat > .streamlit/secrets.toml << EOF
# Microsoft Teams Incoming Webhook URL
TEAMS_WEBHOOK = ""

# Optional: Additional configuration
NOTIFICATION_SETTINGS = {
    "default_recipients": [],
    "include_summary": true,
    "include_download_link": true
}
EOF
```

### Step 2: Validation Rules Configuration

#### Review Default Rules
```bash
# View current rules
cat rules.json | jq .
```

#### Customize Rules for Your Data
```bash
# Backup original rules
cp rules.json rules.json.backup

# Edit rules (use your preferred editor)
nano rules.json
# or
code rules.json
# or
vim rules.json
```

#### Test Configuration
```bash
# Validate JSON syntax
python -c "import json; json.load(open('rules.json')); print('✅ JSON syntax valid')"
```

### Step 3: Teams Integration (Optional)

#### Get Teams Webhook URL
1. Go to your Microsoft Teams channel
2. Click the three dots (...) next to the channel name
3. Select "Connectors"
4. Find "Incoming Webhook" and click "Configure"
5. Fill in the details and click "Create"
6. Copy the webhook URL

#### Configure Teams Integration
```bash
# Edit secrets.toml
nano .streamlit/secrets.toml

# Add your webhook URL
TEAMS_WEBHOOK = "https://outlook.office.com/webhook/your-webhook-url-here"
```

#### Test Teams Integration
```bash
# Test webhook with curl
curl -X POST -H "Content-Type: application/json" \
  -d '{"text":"Test message from validation app"}' \
  YOUR_WEBHOOK_URL
```

---

## 🧪 Testing & Validation

### Step 1: Create Test Data

#### Generate Sample Data
```bash
# Run sample data generator
python sample_data.py

# Verify sample file was created
ls -la *.xlsx
```

#### Expected Output
```
✅ Comprehensive sample Excel file created: ml_validation_sample_data.xlsx
📊 File contains 100 rows with realistic project data
🎯 Target column 'effortExpenses' has various data quality issues
🤖 Ready for ML validation and imputation testing
```

### Step 2: Test Application

#### Start Application
```bash
# Start in foreground to see logs
streamlit run app.py
```

#### Test File Upload
1. Open browser to `http://localhost:8501`
2. Click "Browse files" and select `ml_validation_sample_data.xlsx`
3. Select "Project Data" sheet
4. Review column mapping
5. Click "Run Validation"
6. Check results and download CSV

#### Expected Results
- **Missing Values**: Should be predicted using ML/peer analysis
- **Over-limit Values**: Should be capped and predicted
- **Under-limit Values**: Should be floored and predicted
- **Non-numeric Values**: Should be replaced with predictions
- **Valid Values**: Should remain unchanged

### Step 3: Test Teams Integration

#### Test Notification
1. In the application, go to "Notify stakeholders" section
2. Select some recipients
3. Click "Send Teams Notification"
4. Check Teams channel for message

#### Expected Teams Message
```
Data Quality Alert: Actual Efforts PD
PMs: John Doe, Jane Smith
Managers: Manager A, Manager B

Missing (suggest 22): 15
Over 30: 10
Projects affected: 5

Download the issues CSV from the app.
```

### Step 4: Performance Testing

#### Test with Large Files
```bash
# Create larger test file
python -c "
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Generate 1000 rows of test data
n_rows = 1000
data = {
    'Project': [f'Project_{i}' for i in range(n_rows)],
    'Project Manager': [f'PM_{i%10}' for i in range(n_rows)],
    'Function': [f'Function_{i%5}' for i in range(n_rows)],
    'effortExpenses': [random.uniform(0.5, 25) if random.random() > 0.1 else np.nan for _ in range(n_rows)],
    'Start Date': [(datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(n_rows)],
    'End Date': [(datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(n_rows)]
}

df = pd.DataFrame(data)
df.to_excel('large_test_data.xlsx', index=False)
print('✅ Large test file created: large_test_data.xlsx')
"
```

#### Test Performance
1. Upload `large_test_data.xlsx`
2. Run validation
3. Monitor processing time
4. Check memory usage

---

## 🏭 Production Deployment

### Step 1: Production Environment Setup

#### Create Production Directory
```bash
# Create production directory
sudo mkdir -p /opt/validation_app
sudo chown $USER:$USER /opt/validation_app

# Copy application files
cp -r . /opt/validation_app/
cd /opt/validation_app
```

#### Install Production Dependencies
```bash
# Create production virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install production-specific packages
pip install gunicorn
pip install supervisor
```

### Step 2: Production Configuration

#### Configure Streamlit for Production
```bash
# Create production config
cat > .streamlit/config.toml << EOF
[server]
port = 8501
address = "0.0.0.0"
headless = true
maxUploadSize = 50

[logger]
level = "info"

[browser]
gatherUsageStats = false
EOF
```

#### Configure Secrets
```bash
# Create production secrets
cat > .streamlit/secrets.toml << EOF
TEAMS_WEBHOOK = "https://outlook.office.com/webhook/your-production-webhook-url"
EOF

# Set secure permissions
chmod 600 .streamlit/secrets.toml
```

### Step 3: System Service Setup

#### Create Systemd Service
```bash
# Create service file
sudo cat > /etc/systemd/system/validation-app.service << EOF
[Unit]
Description=Validation & Cleansing App
After=network.target

[Service]
Type=simple
User=www-data
Group=www-data
WorkingDirectory=/opt/validation_app
Environment=PATH=/opt/validation_app/.venv/bin
ExecStart=/opt/validation_app/.venv/bin/streamlit run app.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF
```

#### Enable and Start Service
```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service
sudo systemctl enable validation-app

# Start service
sudo systemctl start validation-app

# Check status
sudo systemctl status validation-app
```

### Step 4: Reverse Proxy Setup (Nginx)

#### Install Nginx
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install nginx

# CentOS/RHEL
sudo yum install nginx
```

#### Configure Nginx
```bash
# Create Nginx configuration
sudo cat > /etc/nginx/sites-available/validation-app << EOF
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_read_timeout 86400;
    }
}
EOF

# Enable site
sudo ln -s /etc/nginx/sites-available/validation-app /etc/nginx/sites-enabled/

# Test configuration
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
```

### Step 5: SSL Certificate Setup

#### Install Certbot
```bash
# Ubuntu/Debian
sudo apt install certbot python3-certbot-nginx

# CentOS/RHEL
sudo yum install certbot python3-certbot-nginx
```

#### Obtain SSL Certificate
```bash
# Get certificate
sudo certbot --nginx -d your-domain.com

# Test renewal
sudo certbot renew --dry-run
```

---

## 🐳 Docker Deployment

### Step 1: Create Dockerfile

#### Basic Dockerfile
```dockerfile
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Run application
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

#### Multi-stage Dockerfile (Optimized)
```dockerfile
# Build stage
FROM python:3.9-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Runtime stage
FROM python:3.9-slim

WORKDIR /app

# Copy Python packages from builder
COPY --from=builder /root/.local /root/.local

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8501

# Run application
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

### Step 2: Create Docker Compose

#### docker-compose.yml
```yaml
version: '3.8'

services:
  validation-app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - TEAMS_WEBHOOK=${TEAMS_WEBHOOK}
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - validation-app
    restart: unless-stopped
```

#### nginx.conf
```nginx
events {
    worker_connections 1024;
}

http {
    upstream validation_app {
        server validation-app:8501;
    }

    server {
        listen 80;
        server_name your-domain.com;

        location / {
            proxy_pass http://validation_app;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "upgrade";
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_read_timeout 86400;
        }
    }
}
```

### Step 3: Build and Deploy

#### Build Docker Image
```bash
# Build image
docker build -t validation-app .

# Tag for registry
docker tag validation-app your-registry/validation-app:latest

# Push to registry
docker push your-registry/validation-app:latest
```

#### Deploy with Docker Compose
```bash
# Create environment file
cat > .env << EOF
TEAMS_WEBHOOK=https://outlook.office.com/webhook/your-webhook-url
EOF

# Deploy
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f validation-app
```

---

## ☁️ Cloud Deployment

### AWS Deployment

#### EC2 Instance Setup
```bash
# Launch EC2 instance (t3.medium or larger)
# Connect to instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Update system
sudo yum update -y

# Install Docker
sudo yum install -y docker
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -a -G docker ec2-user

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/1.29.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

#### Deploy Application
```bash
# Clone repository
git clone <repository-url> validation_app
cd validation_app

# Deploy with Docker Compose
docker-compose up -d

# Check status
docker-compose ps
```

#### Configure Security Groups
- **Inbound Rules**:
  - Port 80 (HTTP) from 0.0.0.0/0
  - Port 443 (HTTPS) from 0.0.0.0/0
  - Port 22 (SSH) from your IP

### Azure Deployment

#### Container Instances
```bash
# Create resource group
az group create --name validation-app-rg --location eastus

# Create container instance
az container create \
  --resource-group validation-app-rg \
  --name validation-app \
  --image your-registry/validation-app:latest \
  --ports 8501 \
  --environment-variables TEAMS_WEBHOOK=your-webhook-url
```

### Google Cloud Deployment

#### Cloud Run
```bash
# Set project
gcloud config set project your-project-id

# Deploy to Cloud Run
gcloud run deploy validation-app \
  --image your-registry/validation-app:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars TEAMS_WEBHOOK=your-webhook-url
```

---

## 📊 Monitoring & Maintenance

### Step 1: Logging Setup

#### Application Logs
```bash
# Create log directory
mkdir -p logs

# Configure log rotation
sudo cat > /etc/logrotate.d/validation-app << EOF
/opt/validation_app/logs/*.log {
    daily
    missingok
    rotate 7
    compress
    delaycompress
    notifempty
    create 644 www-data www-data
}
EOF
```

#### System Logs
```bash
# View application logs
sudo journalctl -u validation-app -f

# View Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Step 2: Monitoring Setup

#### Health Check Script
```bash
# Create health check script
cat > health_check.sh << 'EOF'
#!/bin/bash

# Check if application is running
if curl -f http://localhost:8501/_stcore/health > /dev/null 2>&1; then
    echo "✅ Application is healthy"
    exit 0
else
    echo "❌ Application is not responding"
    exit 1
fi
EOF

chmod +x health_check.sh
```

#### Monitoring with Prometheus (Optional)
```yaml
# prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'validation-app'
    static_configs:
      - targets: ['localhost:8501']
```

### Step 3: Backup Strategy

#### Configuration Backup
```bash
# Create backup script
cat > backup.sh << 'EOF'
#!/bin/bash

BACKUP_DIR="/opt/backups/validation-app"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup configuration files
tar -czf $BACKUP_DIR/config_$DATE.tar.gz \
    /opt/validation_app/.streamlit/ \
    /opt/validation_app/rules.json

# Keep only last 7 days of backups
find $BACKUP_DIR -name "config_*.tar.gz" -mtime +7 -delete

echo "Backup completed: $BACKUP_DIR/config_$DATE.tar.gz"
EOF

chmod +x backup.sh
```

#### Automated Backup
```bash
# Add to crontab
crontab -e

# Add this line for daily backups at 2 AM
0 2 * * * /opt/validation_app/backup.sh
```

### Step 4: Update Process

#### Update Script
```bash
# Create update script
cat > update.sh << 'EOF'
#!/bin/bash

# Stop application
sudo systemctl stop validation-app

# Backup current version
cp -r /opt/validation_app /opt/validation_app.backup.$(date +%Y%m%d_%H%M%S)

# Update code
cd /opt/validation_app
git pull origin main

# Update dependencies
source .venv/bin/activate
pip install -r requirements.txt

# Start application
sudo systemctl start validation-app

# Check status
sudo systemctl status validation-app
EOF

chmod +x update.sh
```

---

## 🔧 Troubleshooting

### Common Issues

#### 1. Application Won't Start
```bash
# Check logs
sudo journalctl -u validation-app -n 50

# Check port availability
netstat -tlnp | grep 8501

# Check Python environment
source .venv/bin/activate
python -c "import streamlit; print('Streamlit OK')"
```

#### 2. File Upload Issues
```bash
# Check file permissions
ls -la uploaded_files/

# Check disk space
df -h

# Check file size limits
grep maxUploadSize .streamlit/config.toml
```

#### 3. Teams Notifications Not Working
```bash
# Test webhook
curl -X POST -H "Content-Type: application/json" \
  -d '{"text":"Test message"}' \
  YOUR_WEBHOOK_URL

# Check secrets file
cat .streamlit/secrets.toml
```

#### 4. Performance Issues
```bash
# Check memory usage
free -h

# Check CPU usage
top

# Check disk I/O
iostat -x 1
```

### Debug Mode

#### Enable Debug Logging
```bash
# Edit config.toml
cat >> .streamlit/config.toml << EOF
[logger]
level = "debug"
EOF

# Restart application
sudo systemctl restart validation-app
```

#### Debug Python Code
```python
# Add to app.py
import logging
logging.basicConfig(level=logging.DEBUG)

# Add debug statements
st.write("Debug: Current data shape:", df.shape)
st.write("Debug: Column names:", df.columns.tolist())
```

---

## 🔧 Advanced Configuration

### Custom Validation Rules

#### Add New Validation
```python
# Add to app.py
def validate_custom_field(df, field_col, min_val=0, max_val=100):
    """Custom validation function."""
    issues = []
    for idx, val in df[field_col].items():
        if pd.isna(val):
            issues.append({
                "row_index": idx,
                "OriginalValue": val,
                "SuggestedValue": min_val,
                "Reason": "missing"
            })
        elif val < min_val or val > max_val:
            issues.append({
                "row_index": idx,
                "OriginalValue": val,
                "SuggestedValue": max(min_val, min(max_val, val)),
                "Reason": "out_of_range"
            })
    return pd.DataFrame(issues)
```

### Custom ML Models

#### Add Custom Model
```python
# Add to app.py
from sklearn.ensemble import RandomForestRegressor

def train_custom_model(X, y):
    """Train custom ML model."""
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model
```

### Custom Output Formats

#### Add Custom Export
```python
# Add to app.py
def export_to_json(df, filename):
    """Export results to JSON format."""
    return df.to_json(orient='records', indent=2)

# Add export button
if st.button("Export JSON"):
    json_data = export_to_json(issues_df, "results.json")
    st.download_button("Download JSON", json_data, "results.json", "application/json")
```

---

## 📞 Support & Resources

### Getting Help

1. **Check this documentation** first
2. **Review troubleshooting** section
3. **Check application logs** for errors
4. **Test with sample data** to isolate issues

### Additional Resources

- **Streamlit Documentation**: https://docs.streamlit.io/
- **LightGBM Documentation**: https://lightgbm.readthedocs.io/
- **pandas Documentation**: https://pandas.pydata.org/docs/
- **Docker Documentation**: https://docs.docker.com/
- **Nginx Documentation**: https://nginx.org/en/docs/

### Community Support

- **GitHub Issues**: Report bugs and request features
- **Stack Overflow**: Ask technical questions
- **Discord/Slack**: Join community discussions

---

*This guide provides comprehensive setup and deployment instructions for the ML-Powered Validation & Cleansing Application. Follow the steps in order for a successful deployment.*
