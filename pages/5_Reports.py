
import io
import streamlit as st
import pandas as pd
from modules.theme import apply_theme

apply_theme()
st.set_page_config(
    page_title="Reports",
    page_icon="📑",
    layout="wide"
)
from modules.navigation import show_navigation

show_navigation()

st.title("📑 Data Analysis Reports")
st.write("Generate and download professional reports from your dataset.")

# Get dataset
df = st.session_state.get("filtered_dataset")

if df is None:
    df = st.session_state.get("dataset")

if df is None or df.empty:
    st.warning("Please upload a CSV dataset from the main dashboard first.")
    st.stop()

st.success(
    f"Dataset loaded: {df.shape[0]} rows and {df.shape[1]} columns"
)

# Report overview
st.subheader("📊 Report Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Rows", df.shape[0])
c2.metric("Total Columns", df.shape[1])
c3.metric("Missing Values", int(df.isnull().sum().sum()))
c4.metric("Duplicate Rows", int(df.duplicated().sum()))

st.divider()

# Column information
st.subheader("📋 Column Analysis")

column_info = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isnull().sum().values,
    "Unique Values": df.nunique().values
})

st.dataframe(column_info, use_container_width=True)

# Numerical statistics
st.subheader("📈 Numerical Statistics")

numeric_df = df.select_dtypes(include="number")

if not numeric_df.empty:
    statistics = numeric_df.describe().T
    st.dataframe(statistics, use_container_width=True)
else:
    statistics = pd.DataFrame()
    st.info("No numerical columns available.")

st.divider()

# Report generation
st.subheader("🚀 Generate Report")

report_name = st.text_input(
    "Report Name",
    value="Data_Analysis_Report"
)

if st.button("Generate Excel Report", type="primary"):

    try:
        output = io.BytesIO()

        with pd.ExcelWriter(output, engine="openpyxl") as writer:

            df.to_excel(
                writer,
                sheet_name="Dataset",
                index=False
            )

            column_info.to_excel(
                writer,
                sheet_name="Column Analysis",
                index=False
            )

            if not statistics.empty:
                statistics.to_excel(
                    writer,
                    sheet_name="Statistics"
                )

            summary = pd.DataFrame({
                "Metric": [
                    "Total Rows",
                    "Total Columns",
                    "Missing Values",
                    "Duplicate Rows"
                ],
                "Value": [
                    df.shape[0],
                    df.shape[1],
                    int(df.isnull().sum().sum()),
                    int(df.duplicated().sum())
                ]
            })

            summary.to_excel(
                writer,
                sheet_name="Summary",
                index=False
            )

        st.session_state["generated_report"] = output.getvalue()
        st.session_state["report_filename"] = report_name

        st.success("Excel report generated successfully!")

    except Exception as error:
        st.error(f"Report generation failed: {error}")

# Download
if st.session_state.get("generated_report"):

    st.download_button(
        label="⬇️ Download Excel Report",
        data=st.session_state["generated_report"],
        file_name=f"{st.session_state.get('report_filename', 'report')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# CSV export
st.divider()
st.subheader("📥 CSV Export")

st.download_button(
    label="Download Dataset CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="data_analysis_report.csv",
    mime="text/csv"
)
