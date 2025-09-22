# Architecture Document
## Validation & Cleansing App - MVP

### Current Architecture (MVP)

```
Browser ──HTTP──> Streamlit (app.py, pandas)
                     │
                     └──HTTPS POST──> Microsoft Teams (Incoming Webhook)
```

**Key Characteristics:**
- **Stateless**: No database or persistent storage
- **Rules-driven**: Configuration via rules.json
- **Output**: CSVs + webhook messages
- **Processing**: In-memory pandas operations

### Components

#### 1. Frontend (Streamlit)
- **File Upload**: Excel (.xlsx) with sheet selection
- **Column Mapping**: Auto-detection + manual override
- **Validation UI**: Checkbox selection, results display
- **Download**: Issues CSV with proposed values
- **Notifications**: Teams webhook integration

#### 2. Backend (Python)
- **Data Processing**: pandas for Excel reading and validation
- **Validation Engine**: Rule-based checks (configurable)
- **Column Detection**: Fuzzy matching with fallbacks
- **Teams Integration**: HTTP POST to webhook

#### 3. Configuration (rules.json)
- **Validation Rules**: Field-specific logic and thresholds
- **Column Candidates**: Flexible column name matching
- **Business Logic**: Default values, limits, messages

### Data Flow

1. **Upload**: Excel file → pandas DataFrame
2. **Mapping**: Auto-detect columns → user override option
3. **Validation**: Apply rules → generate issues DataFrame
4. **Output**: Display results + CSV download
5. **Notification**: Send Teams message with summary

### Security & Compliance

- **File Processing**: In-memory only, no persistence
- **Secrets**: Streamlit secrets.toml
- **Data Handling**: No modification of source files
- **Access Control**: Basic (future: RBAC)

### Performance Considerations

- **Vectorized Operations**: pandas for efficiency
- **Memory Management**: Process files in chunks if needed
- **Caching**: Streamlit cache for rules loading
- **Scalability**: Stateless design for horizontal scaling

### Future Architecture (Phase 2+)

```
Browser ──HTTP──> Reverse Proxy (nginx)
                     │
                     └──HTTP──> FastAPI Backend
                                   │
                                   ├──PostgreSQL (audit logs)
                                   ├──Microsoft Graph (email)
                                   └──Redis (caching)
```

**Enhancements:**
- **FastAPI Backend**: Better performance, async support
- **Database**: Audit logging, user management
- **Email**: Microsoft Graph integration
- **Caching**: Redis for performance
- **Authentication**: OAuth2 + RBAC
- **API**: RESTful endpoints for integration

### ML Integration (Future)

**Phase 3: Machine Learning**
- **Anomaly Detection**: Isolation Forest for outliers
- **Dynamic Thresholds**: Per-project/role limits
- **Drift Detection**: Monitor data quality over time
- **Auto-suggestions**: Confidence-based recommendations

**Key Principle**: ML always suggests, never auto-changes

### Deployment Options

#### Development
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

#### Production
- **Docker**: Containerized deployment
- **Kubernetes**: Orchestration and scaling
- **Monitoring**: Prometheus + Grafana
- **CI/CD**: GitHub Actions or Azure DevOps

### Configuration Management

- **Environment Variables**: For deployment-specific settings
- **rules.json**: Business logic and validation rules
- **secrets.toml**: API keys and webhook URLs
- **Future**: Database-driven configuration with UI

### Testing Strategy

- **Unit Tests**: Validation logic, column detection
- **Integration Tests**: Excel processing, Teams webhook
- **Performance Tests**: Large file handling
- **User Acceptance**: End-to-end validation workflows
