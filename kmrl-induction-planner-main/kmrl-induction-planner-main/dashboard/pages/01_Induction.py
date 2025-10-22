import streamlit as st
import requests
import pandas as pd
import random
from datetime import time

# --- Page Config ---
st.set_page_config(page_title="KMRL Induction Planner", layout="wide")

# --- Session State Defaults ---
if "plan_df" not in st.session_state:
    st.session_state.plan_df = pd.DataFrame()
if "language" not in st.session_state:
    st.session_state.language = "English"

# --- Translation Dictionary ---
translations = {
    "English": {
        "home_title": "🚇 WELCOME TO KMRL 🚇",
        "home_subtitle": "Your interactive train induction planner",
        "home_footer": "Plan, schedule, and manage trains efficiently!",
        "planner_settings": "Planner Settings",
        "rakes_service": "🛠 Required service rakes",
        "max_mileage": "🛣 Max mileage before service (km)",
        "max_cleaning_slots": "🧹 Max cleaning slots",
        "branding_hours": "📺 Branding exposure hours",
        "peak_config": "⏱️ Peak Hour Configuration",
        "morning_start": "Morning Peak Start",
        "morning_end": "Morning Peak End",
        "evening_start": "Evening Peak Start",
        "evening_end": "Evening Peak End",
        "run_plan": "Run Plan 🚀",
        "no_plan": "ℹ️ No plan yet — choose parameters and click Run Plan 🚀",
        "export_csv": "💾 Export Plan CSV",
        "csv_data_previews": "📂 CSV Data Previews",
        "rows_preview": "Rows to preview per CSV",
        "settings": "Settings",
        "select_language": "Select Language",
        "train_search": "🔍 Search train ID or keyword",
        "status": "Status",
        "peak_status": "Peak Status",
        "service_status": "Service Status Distribution"
    },
    "Malayalam": {
        "home_title": "🚇 കെ.എം.ആർ.എൽ-ലേക്ക് സ്വാഗതം 🚇",
        "home_subtitle": "നിങ്ങളുടെ ഇന്ററാക്ടീവ് ട്രെയിൻ ഇൻഡക്ഷൻ പ്ലാനർ",
        "home_footer": "ട്രെയിനുകൾ കാര്യക്ഷമമായി പ്ലാൻ, ഷെഡ്യൂൾ, മാനേജ് ചെയ്യുക!",
        "planner_settings": "പ്ലാനർ ക്രമീകരണങ്ങൾ",
        "rakes_service": "🛠 സേവനത്തിനുള്ള റേക്ക്‌സ്",
        "max_mileage": "🛣 സേവനത്തിനു മുമ്പുള്ള പരമാവധി മൈലേജ് (കി.മി.)",
        "max_cleaning_slots": "🧹 പരമാവധി ക്ലീനിംഗ് സ്ലോട്ടുകൾ",
        "branding_hours": "📺 ബ്രാൻഡിംഗ് എക്സ്പോഷർ മണിക്കൂറുകൾ",
        "peak_config": "⏱️ പീക്ക് മണിക്കൂറുകളുടെ ക്രമീകരണം",
        "morning_start": "രാവിലെ പീക്ക് ആരംഭം",
        "morning_end": "രാവിലെ പീക്ക് അവസാനിക്കുക",
        "evening_start": "വൈകുന്നേരം പീക്ക് ആരംഭം",
        "evening_end": "വൈകുന്നേരം പീക്ക് അവസാനിക്കുക",
        "run_plan": "പ്ലാൻ ഓടിക്കുക 🚀",
        "no_plan": "ℹ️ പ്ലാൻ തയാറായിട്ടില്ല — ക്രമീകരണങ്ങൾ തിരഞ്ഞെടുക്കുക, Run Plan ഓടിക്കുക 🚀",
        "export_csv": "💾 CSV എക്സ്പോർട്ട് ചെയ്യുക",
        "csv_data_previews": "📂 CSV ഡാറ്റ പ്രിവ്യൂസ്",
        "rows_preview": "പ്രിവ്യൂ ചെയ്യേണ്ട നിരകളുടെ എണ്ണം",
        "settings": "സെറ്റിംഗുകൾ",
        "select_language": "ഭാഷ തിരഞ്ഞെടുക്കുക",
        "train_search": "🔍 ട്രെയിൻ ഐഡി അല്ലെങ്കിൽ കീ-വേഡ് തിരയുക",
        "status": "സ്റ്റാറ്റസ്",
        "peak_status": "പീക്ക് സ്റ്റാറ്റസ്",
        "service_status": "സേവന സ്റ്റാറ്റസ് വിതരണം"
    }
}

# --- Translation Helper ---
def t(key):
    return translations[st.session_state.language].get(key, key)

# --- Tabs ---
tabs = st.tabs([t("home_title"), t("planner_settings"), t("csv_data_previews"), t("settings")])

# ---------------- HOME TAB ----------------
with tabs[0]:
    st.markdown(
        f"""
        <div style="
            display: flex; 
            flex-direction: column; 
            justify-content: center; 
            align-items: center; 
            height: 70vh;
            background: linear-gradient(135deg, #001f4d, #ffffff); 
            border-radius: 15px;
            color: white;
            text-align: center;
            padding: 50px;
            box-shadow: 2px 2px 12px rgba(0,0,0,0.3);
        ">
            <h1 style='font-size: 60px; margin-bottom: 20px;'>{t("home_title")}</h1>
            <p style='font-size: 24px; margin-bottom: 30px;'>{t("home_subtitle")}</p>
            <p style='font-size: 18px;'>{t("home_footer")}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------------- INDUCTION TAB ----------------
with tabs[1]:
    st.markdown(f"## {t('planner_settings')}")

    # Parallel sliders with fixed label height
    col1, col2, col3, col4 = st.columns(4)
    label_height = 40  # Adjust for long Malayalam text

    with col1:
        st.markdown(f"<div style='height:{label_height}px; font-size:14px'>{t('rakes_service')}</div>", unsafe_allow_html=True)
        required_service = st.slider("", 1, 25, 3)

    with col2:
        st.markdown(f"<div style='height:{label_height}px; font-size:14px'>{t('max_mileage')}</div>", unsafe_allow_html=True)
        max_mileage = st.slider("", 1000, 20000, 8000, step=500)

    with col3:
        st.markdown(f"<div style='height:{label_height}px; font-size:14px'>{t('max_cleaning_slots')}</div>", unsafe_allow_html=True)
        max_cleaning_slots = st.slider("", 1, 10, 2)

    with col4:
        st.markdown(f"<div style='height:{label_height}px; font-size:14px'>{t('branding_hours')}</div>", unsafe_allow_html=True)
        branding_hours = st.slider("", 0, 24, 4)

    # Peak Hours
    st.markdown(f"### {t('peak_config')}")
    p1, p2, p3, p4 = st.columns(4)
    with p1:
        morning_start = st.time_input(t("morning_start"), value=time(4,0))
    with p2:
        morning_end = st.time_input(t("morning_end"), value=time(9,0))
    with p3:
        evening_start = st.time_input(t("evening_start"), value=time(16,0))
    with p4:
        evening_end = st.time_input(t("evening_end"), value=time(19,0))

    run_btn = st.button(t("run_plan"))

    # Peak label generator
    def generate_peak_labels(num_trains=10):
        labels = []
        for _ in range(num_trains):
            hr = random.randint(4, 22)
            mn = random.randint(0, 59)
            t_time = time(hr, mn)
            if (morning_start <= t_time <= morning_end) or (evening_start <= t_time <= evening_end):
                labels.append("🔴 Peak")
            else:
                labels.append("🟢 Non-Peak")
        return labels

    if run_btn:
        try:
            res = requests.get(
                f"http://127.0.0.1:8000/plan/run?required_service={required_service}&max_mileage={max_mileage}&max_cleaning_slots={max_cleaning_slots}",
                timeout=15,
            )
            res.raise_for_status()
            payload = res.json()
            plan_list = payload.get("plan", [] )
            if isinstance(plan_list, dict):
                plan_list = [plan_list]
            df = pd.DataFrame(plan_list)

            # Rename ML columns
            df.rename(columns={
                "ml_risk_score": "AI Risk Score",
                "ml_recommendation": "AI Recommendation"
            }, inplace=True)

            # --- Move Reason column next to AI Risk Score ---
            if "AI Risk Score" in df.columns and "Reason" in df.columns:
                cols = list(df.columns)
                cols.insert(cols.index("AI Risk Score")+1, cols.pop(cols.index("Reason")))
                df = df[cols]

            if "Rakes Assigned" in df.columns:
                df["Rakes Assigned"] = pd.to_numeric(df["Rakes Assigned"], errors="coerce").fillna(0)

            df["Peak Status"] = generate_peak_labels(len(df))
            st.session_state.plan_df = df
            st.success("✅ Plan computed successfully!")
        except Exception as e:
            st.session_state.plan_df = pd.DataFrame()
            st.error(f"❌ Failed to get plan: {e}")

    df = st.session_state.plan_df.copy()
    if not df.empty:
        status_col = "status" if "status" in df.columns else df.columns[-1]
        df[status_col] = df[status_col].astype(str).fillna("")
        emoji = {"Service": "🟢 Service", "Standby": "🟡 Standby", "IBL": "🔴 IBL"}
        df["status_display"] = df[status_col].map(emoji).fillna(df[status_col])

        cols = ["train_id", "status_display", "Peak Status"] + [
            c for c in df.columns if c not in ("train_id", status_col, "status_display", "Peak Status")
        ]
        st.dataframe(df[cols].rename(columns={"status_display": t("status"), "Peak Status": t("peak_status")}), use_container_width=True)

        csv = df.drop(columns=["status_display"], errors="ignore").to_csv(index=False).encode("utf-8")
        st.download_button(t("export_csv"), csv, file_name="induction_plan.csv", mime="text/csv")
    else:
        st.info(t("no_plan"))

# ---------------- TRAIN DATA TAB ----------------
with tabs[2]:
    st.markdown(f"### {t('csv_data_previews')}")
    num_rows = st.slider(t("rows_preview"), 5, 50, 10)
    files = ["fitness.csv", "jobcards.csv", "branding.csv", "mileage.csv", "cleaning.csv", "stabling.csv"]
    file_tabs = st.tabs([f.split(".")[0].capitalize() for f in files])
    for i, f in enumerate(files):
        with file_tabs[i]:
            try:
                r = requests.get(f"http://127.0.0.1:8000/ingest/{f}", timeout=5)
                if r.status_code == 200:
                    d = r.json()
                    st.write(f"**{f}** — rows: {d.get('rows', '?')}, columns: {d.get('columns', [])}")
                    preview = d.get("preview", [])
                    if preview:
                        df_preview = pd.DataFrame(preview).head(num_rows)
                        st.dataframe(df_preview)
                        st.caption(f"Showing first {num_rows} rows")
                    else:
                        st.warning("⚠️ Preview not available")
                else:
                    st.error(f"Error loading {f}: {r.text}")
            except Exception as e:
                st.error(f"Failed to fetch {f}: {e}")

# ---------------- SETTINGS TAB ----------------
with tabs[3]:
    st.markdown(f"### {t('settings')}")
    st.selectbox(t("select_language"), ["English", "Malayalam"], key="language")





