import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from agents.email_agent import EmailAgent
from agents.action_agent import ActionAgent
from agents.founder_agent import FounderAgent

from utils.helpers import (
    validate_csv,
    dataframe_to_csv
)

# --------------------------------------------------
# LOAD ENV
# --------------------------------------------------

load_dotenv()

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="FounderOS",
    page_icon="🚀",
    layout="wide"
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🚀 FounderOS")

st.subheader("Your AI Chief of Staff")

st.markdown("""
Automate repetitive founder operations using AI.

Upload your inbox and FounderOS will automatically:

- ✅ Categorize emails
- ✅ Assign priorities
- ✅ Generate summaries
- ✅ Extract action items
- ✅ Draft replies
- ✅ Suggest next actions
- ✅ Generate a Founder Daily Brief
""")

st.divider()

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "results" not in st.session_state:
    st.session_state.results = None

if "brief" not in st.session_state:
    st.session_state.brief = None

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "📂 Upload Inbox CSV",
    type=["csv"]
)

# --------------------------------------------------
# PROCESS CSV
# --------------------------------------------------

if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)

        validate_csv(df)

        st.success("✅ CSV uploaded successfully.")

        st.subheader("📄 Inbox Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        if st.button(
            "🚀 Analyze Inbox",
            use_container_width=True
        ):

            email_agent = EmailAgent()

            action_agent = ActionAgent()

            analyses = []

            progress = st.progress(0)

            total = len(df)

            with st.spinner(
                "Analyzing emails..."
            ):

                for index, row in df.iterrows():

                    analysis = email_agent.analyze_email(
                        row["Email"]
                    )

                    analysis["sender"] = row["Sender"]

                    analysis["next_action"] = (
                        action_agent.get_next_action(
                            analysis["category"],
                            analysis["priority"]
                        )
                    )

                    analyses.append(
                        analysis
                    )

                    progress.progress(
                        (index + 1) / total
                    )

            founder_agent = FounderAgent()

            brief = founder_agent.generate_daily_brief(
                analyses
            )

            st.session_state.results = pd.DataFrame(
                analyses
            )

            st.session_state.brief = brief

    except Exception as e:

        st.error(e)

# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

if st.session_state.results is not None:

    results_df = st.session_state.results

    st.divider()

    st.header("📊 Founder Dashboard")

    # ---------------- Metrics ---------------- #

    total = len(results_df)

    high = len(
        results_df[
            results_df["priority"].str.lower() == "high"
        ]
    )

    sales = len(
        results_df[
            results_df["category"].str.contains(
                "Customer|Sales",
                case=False,
                na=False
            )
        ]
    )

    meetings = len(
        results_df[
            results_df["category"].str.contains(
                "Investor|Meeting",
                case=False,
                na=False
            )
        ]
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "📥 Emails Processed",
            total
        )

    with col2:
        st.metric(
            "🔥 Urgent Emails",
            high
        )

    with col3:
        st.metric(
            "🤝 Sales Leads",
            sales
        )

    with col4:
        st.metric(
            "📅 Meetings",
            meetings
        )

    st.divider()

    # ---------------- Results Table ---------------- #

    st.subheader("📧 AI Email Analysis")

    display_df = results_df.copy()

    if "tasks" in display_df.columns:

        display_df["tasks"] = display_df["tasks"].apply(
            lambda x: ", ".join(x)
            if isinstance(x, list)
            else x
        )

    column_order = [
        "sender",
        "category",
        "priority",
        "summary",
        "next_action",
        "tasks",
        "reply"
    ]

    available_columns = [
        col for col in column_order
        if col in display_df.columns
    ]

    st.dataframe(
        display_df[available_columns],
        use_container_width=True
    )

    st.divider()

    # ---------------- Founder Brief ---------------- #

    st.subheader("🧠 Founder Daily Brief")

    st.markdown(
        st.session_state.brief
    )

    st.divider()

    # ---------------- Download ---------------- #

    st.subheader("⬇ Download Report")

    csv = dataframe_to_csv(
        display_df
    )

    st.download_button(
        label="📥 Download Analysis Report",
        data=csv,
        file_name="founder_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.success(
        "✅ Inbox processed successfully!"
    )