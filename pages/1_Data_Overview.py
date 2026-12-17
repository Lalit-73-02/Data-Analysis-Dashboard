
import streamlit as st
import pandas as pd
from modules.theme import apply_theme

apply_theme()
st.set_page_config(
    page_title="Data Overview",
    page_icon="📊",
    layout="wide"
)
from modules.navigation import show_navigation

show_navigation()

st.title("📊 Data Overview")

df = st.session_state.get("dataset")

if df is None:
    st.warning("Please upload a dataset from the main dashboard first.")
    st.stop()

st.success(
    f"Dataset loaded: {st.session_state.get('dataset_filename', 'Dataset')}"
)

st.subheader("Dataset Information")

c1, c2, c3 = st.columns(3)

c1.metric("Total Rows", df.shape[0])
c2.metric("Total Columns", df.shape[1])
c3.metric("Duplicate Rows", int(df.duplicated().sum()))

st.divider()

st.subheader("Dataset Preview")

st.dataframe(df, use_container_width=True)

st.subheader("Column Information")

info = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isnull().sum().values,
    "Unique Values": df.nunique().values
})

st.dataframe(info, use_container_width=True)

st.subheader("Numerical Statistics")

numeric_df = df.select_dtypes(include="number")

if not numeric_df.empty:
    st.dataframe(
        numeric_df.describe().T,
        use_container_width=True
    )
else:
    st.info("No numeric columns found.")

st.subheader("Data Cleaning")

clean_df = df.copy()

missing_option = st.selectbox(
    "Handle missing values",
    ["Keep as it is", "Remove rows with missing values", "Fill numeric missing values with mean"]
)

if st.button("Apply Cleaning", type="primary"):

    if missing_option == "Remove rows with missing values":
        clean_df = clean_df.dropna()

    elif missing_option == "Fill numeric missing values with mean":
        numeric_columns = clean_df.select_dtypes(include="number").columns

        for column in numeric_columns:
            clean_df[column] = clean_df[column].fillna(
                clean_df[column].mean()
            )

    clean_df = clean_df.drop_duplicates()

    st.session_state["cleaned_dataset"] = clean_df

    st.success("Cleaning completed!")

result = st.session_state.get("cleaned_dataset")

if result is not None:
    st.subheader("Cleaned Dataset")
    st.dataframe(result, use_container_width=True)

    st.download_button(
        "Download Cleaned CSV",
        result.to_csv(index=False).encode("utf-8"),
        file_name="cleaned_data.csv",
        mime="text/csv"
    )
