# Product Requirements Document (PRD)
## Validation & Cleansing App - MVP

### 1) Summary
A lightweight web app to validate uploaded Excel files against clear, rule-based checks. It never modifies data. When a field is missing, the tool suggests a default (e.g., 22 for Actual Efforts PD), generates issue lists, and (optionally) notifies PMs/managers to fix data in source systems. Users re-upload after fixing.

### 2) Goals & Non-Goals

**Goals**
- Consistent validations with transparent rules.
- Human-in-the-loop: produce issues & suggestions, not edits.
- One-click notifications to PMs/managers (Teams webhook).
- Extensible rules via rules.json.

**Non-Goals (MVP)**
- Editing files, auto-fixing, or writing back to SAP/BCS/GSC/warehouse.
- Heavy workflow engine; we keep it simple.
- ML is future phase only.

### 3) Users
- **Contributors**: upload, validate, download issues, notify.
- **Data Stewards**: manage rule config.
- **Recipients**: PMs/managers receiving notifications.

### 4) Scope (MVP validations)
**Actual Efforts PD**
- Missing ⇒ Suggest 22 (reason: Missing_Default_22).
- > 30 ⇒ Invalid (reason: OverLimit).
- Do not alter uploaded file.

**Output columns for issues:**
- row_index, Project, Project Manager, Manager, OriginalValue, SuggestedValue, Reason.

### 5) Input & Mapping
- **Input**: .xlsx (sheet selectable).
- **Auto-detect columns** with tolerant names (spaces/underscores); user can override mapping in UI.
- **Candidate lists** are in rules.json.

### 6) UX Flow
1. Upload file → choose sheet.
2. Review/override column mapping.
3. Select validations (checkbox).
4. Run Validation → see issue table + "Select All".
5. Download Issues CSV (with proposed value column).
6. Pick recipients (PMs/managers from failing rows or custom) → Send Teams Notification.
7. Fix at source, re-upload, re-validate.

### 7) Notifications
- **Teams Incoming Webhook** (easiest now). Message includes counts and a small summary. CSV is downloaded from the app (no attachments in MVP).
- **Email via Microsoft Graph** = Phase 2.

### 8) Security & Compliance
- Process files in memory; no persistent storage in MVP.
- Store secrets in env/Streamlit Secrets.
- Optional audit log later (SQLite/postgres).

### 9) Performance Targets
- <3s for ≤10k rows; vectorized pandas ops.
- Stateless horizontal scaling behind reverse proxy if needed.

### 10) Acceptance Criteria
- Upload + sheet selection works.
- Mapping auto-detection & manual override.
- Running Actual Efforts PD produces issues with OriginalValue, SuggestedValue, Reason.
- Downloadable CSVs.
- Teams notification works when webhook is configured.
- Tool never modifies the uploaded file.

### 11) Test Cases
- Null PD → flagged with Missing_Default_22, SuggestedValue=22.
- PD=31 → OverLimit.
- No Actual Efforts-like column → mapping UI + error until mapped.
- Large file → completes under target time.
- No webhook set → graceful error on send.

### 12) Risks & Mitigations
- **Column drift** → generous candidates + manual mapping.
- **Different PD caps per project** → future per-project thresholds.
- **Missing PM/Manager** → manual recipient selection fallback.

### 13) Roadmap (ML later)
- Additional rules catalog.
- Email (Graph), audit logs, RBAC.
- **ML**: anomaly detection for spikes, drift detection, auto-suggestions with confidence; all as suggestions only, never silent edits.
