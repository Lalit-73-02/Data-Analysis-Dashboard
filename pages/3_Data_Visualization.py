
import streamlit as st
import pandas as pd
from modules.visualization import create_chart
from modules.theme import apply_theme

apply_theme()
st.set_page_config(
    page_title="Data Visualization",
    page_icon="📈",
    layout="wide"
)
from modules.navigation import show_navigation

show_navigation()

st.title("📈 Data Visualization")
st.write("Create interactive charts from your uploaded dataset.")

# Get dataset from main dashboard
df = st.session_state.get("filtered_dataset")

if df is None:
    df = st.session_state.get("dataset")

if df is None or df.empty:
    st.warning("Please upload a CSV dataset from the main dashboard first.")
    st.stop()

st.success(f"Dataset loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")

st.subheader("Chart Settings")

columns = df.columns.tolist()
numeric_columns = df.select_dtypes(include="number").columns.tolist()

chart_type = st.selectbox(
    "Select Chart Type",
    ["Bar", "Line", "Scatter", "Pie", "Histogram"]
)

x_column = st.selectbox(
    "Select X-axis / Category",
    columns
)

y_column = None

if chart_type != "Histogram":
    if chart_type == "Pie":
        if not numeric_columns:
            st.error("Pie chart requires a numeric column.")
            st.stop()

        y_column = st.selectbox(
            "Select Values",
            numeric_columns
        )
    else:
        if not numeric_columns:
            st.error("This chart requires a numeric column.")
            st.stop()

        y_column = st.selectbox(
            "Select Y-axis",
            numeric_columns
        )

color_column = st.selectbox(
    "Select Color Column (Optional)",
    ["None"] + columns
)

if st.button("Generate Chart", type="primary"):
    try:
        if chart_type == "Histogram" and x_column not in numeric_columns:
            st.error("Histogram requires a numeric X-axis column.")
        elif chart_type in ["Line", "Scatter"] and x_column not in numeric_columns:
            st.error("Line and Scatter charts require a numeric X-axis column.")
        else:
            fig = create_chart(
                df=df,
                chart_type=chart_type,
                x_column=x_column,
                y_column=y_column,
                color_column=None if color_column == "None" else color_column
            )

            st.plotly_chart(fig, use_container_width=True)

            st.success("Chart generated successfully!")

    except Exception as error:
        st.error(f"Chart generation failed: {error}")

st.divider()
st.subheader("Dataset Preview")
st.dataframe(df, use_container_width=True)
