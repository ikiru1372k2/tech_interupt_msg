import io
import json
import re
import pandas as pd
import streamlit as st
import requests

st.set_page_config(page_title="Validation & Cleansing ", layout="wide")

# -- load rules --
@st.cache_resource
def load_rules():
    with open("rules.json", "r", encoding="utf-8") as f:
        return json.load(f)
CFG = load_rules()

def pick_col(candidates, columns):
    cols_norm = {c.lower().strip(): c for c in columns}
    for cand in candidates:
        key = cand.lower().strip()
        if key in cols_norm:
            return cols_norm[key]
    def norm(s): return re.sub(r'[^a-z0-9]+','', s.lower())
    cols_norm2 = {norm(c): c for c in columns}
    for cand in candidates:
        k = norm(cand)
        if k in cols_norm2:
            return cols_norm2[k]
    return None

def validate_actual_efforts(df, actual_col, proj_col=None, pm_col=None, mgr_col=None,
                            default_if_null=22, max_value=30):
    # We DO NOT override df; we only generate an issues dataframe with proposed values
    issues = []
    for idx, val in df[actual_col].items():
        reason = None
        suggested = None
        try:
            is_null = pd.isna(val)
        except Exception:
            is_null = False
        if is_null:
            reason = "Missing_Default_22"
            suggested = default_if_null
        else:
            try:
                v = float(val)
                if v > max_value:
                    reason = "OverLimit"
            except Exception:
                reason = "NonNumeric"
        if reason:
            row = {
                "row_index": idx,
                "OriginalValue": val,
                "SuggestedValue": suggested,
                "Reason": reason
            }
            if proj_col: row["Project"] = df.at[idx, proj_col]
            if pm_col: row["Project Manager"] = df.at[idx, pm_col]
            if mgr_col: row["Manager"] = df.at[idx, mgr_col]
            issues.append(row)
    cols = ["row_index","Project","Project Manager","Manager","OriginalValue","SuggestedValue","Reason"]
    return pd.DataFrame(issues, columns=cols)

def post_to_teams(webhook_url, title, text):
    if not webhook_url:
        return {"ok": False, "status": 0, "text": "Webhook not configured"}
    payload = {
        "@type": "MessageCard",
        "@context": "https://schema.org/extensions",
        "summary": title,
        "themeColor": "0078D7",
        "title": title,
        "text": text
    }
    r = requests.post(webhook_url, json=payload, timeout=10)
    return {"ok": r.ok, "status": r.status_code, "text": r.text}

st.title("Validation & Cleansing")
st.caption("This tool never overwrites your data. It only suggests values and creates issue lists.")

uploaded = st.file_uploader("Upload Excel (.xlsx)", type=["xlsx"])
df = None

if uploaded:
    try:
        xls = pd.ExcelFile(uploaded)
        sheet_name = st.selectbox("Select sheet", xls.sheet_names, index=0)
        df = xls.parse(sheet_name)
        st.success(f"Loaded '{sheet_name}': {len(df)} rows, {len(df.columns)} cols")
        st.dataframe(df.head(10), use_container_width=True)
    except Exception as e:
        st.error(f"Failed to read Excel: {e}")

if df is not None:
    # mapping
    candidates = CFG["validations"]["Actual Efforts PD"]["column_candidates"]
    actual_guess = pick_col(candidates, df.columns)

    proj_guess = pick_col(CFG["mapping_candidates"]["project"], df.columns)
    pm_guess = pick_col(CFG["mapping_candidates"]["pm"], df.columns)
    mgr_guess = pick_col(CFG["mapping_candidates"]["manager"], df.columns)

    st.subheader("Column mapping")
    actual_col = st.selectbox("Actual Efforts PD", options=df.columns,
                              index=(list(df.columns).index(actual_guess) if actual_guess in df.columns else 0))
    project_col = st.selectbox("Project (optional)", options=["(none)"] + list(df.columns),
                               index=(df.columns.get_loc(proj_guess)+1 if proj_guess in df.columns else 0))
    pm_col = st.selectbox("Project Manager (optional)", options=["(none)"] + list(df.columns),
                          index=(df.columns.get_loc(pm_guess)+1 if pm_guess in df.columns else 0))
    mgr_col = st.selectbox("Manager (optional)", options=["(none)"] + list(df.columns),
                           index=(df.columns.get_loc(mgr_guess)+1 if mgr_guess in df.columns else 0))

    project_col = None if project_col == "(none)" else project_col
    pm_col = None if pm_col == "(none)" else pm_col
    mgr_col = None if mgr_col == "(none)" else mgr_col

    st.subheader("Validations")
    run_actual = st.checkbox("Actual Efforts PD", value=True,
                             help="Flag missing (suggest 22) and values > 30. Does NOT modify your file.")

    if st.button("Run Validation", type="primary"):
        if run_actual:
            rules = CFG["validations"]["Actual Efforts PD"]
            issues_df = validate_actual_efforts(
                df, actual_col, project_col, pm_col, mgr_col,
                default_if_null=rules["default_if_null"],
                max_value=rules["max_value"]
            )
            if issues_df.empty:
                st.success("No issues found.")
            else:
                st.warning(f"Found {len(issues_df)} issue rows.")
                st.dataframe(issues_df, use_container_width=True)

                # downloads
                buf = io.BytesIO(); issues_df.to_csv(buf, index=False)
                st.download_button("Download Issues CSV", buf.getvalue(),
                                   "issues_actual_efforts.csv", "text/csv")

                # recipients
                st.subheader("Notify stakeholders")
                unique_pms = sorted([str(x) for x in issues_df.get("Project Manager", pd.Series(dtype=str))
                                     .dropna().unique().tolist()])
                unique_mgrs = sorted([str(x) for x in issues_df.get("Manager", pd.Series(dtype=str))
                                     .dropna().unique().tolist()])
                sel_all_pms = st.checkbox("Select all PMs")
                sel_pms = unique_pms if sel_all_pms else st.multiselect("Pick PMs", unique_pms)
                sel_mgrs = st.multiselect("Pick Managers", unique_mgrs)

                missing_cnt = int((issues_df["Reason"] == "Missing_Default_22").sum())
                over_cnt = int((issues_df["Reason"] == "OverLimit").sum())
                proj_cnt = int(issues_df["Project"].nunique()) if "Project" in issues_df else 0

                summary = (
                    "Data Quality Alert - 'Actual Efforts PD'\n"
                    f"Missing (suggest 22): {missing_cnt}\n"
                    f"Over 30: {over_cnt}\n"
                    f"Projects affected: {proj_cnt}"
                )
                st.text_area("Preview message", summary, height=120)

                if st.button("Send Teams Notification"):
                    recipients = ""
                    if sel_pms:
                        recipients += "PMs: " + ", ".join(sel_pms) + "\n"
                    if sel_mgrs:
                        recipients += "Managers: " + ", ".join(sel_mgrs) + "\n"
                    webhook = st.secrets.get("TEAMS_WEBHOOK", "")
                    resp = post_to_teams(
                        webhook,
                        "Data Quality Alert: Actual Efforts PD",
                        recipients + "\n" + summary + "\nDownload the issues CSV from the app."
                    )
                    if resp["ok"]:
                        st.success("Teams message sent.")
                    else:
                        st.error(f"Teams send failed: {resp['status']} {resp['text']}")
