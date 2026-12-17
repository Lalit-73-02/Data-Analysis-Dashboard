
import pandas as pd


def clean_dataframe(df: pd.DataFrame):
    """
    Clean extracted data without changing original dataframe.
    Returns cleaned dataframe and cleaning report.
    """

    cleaned_df = df.copy()

    report = {
        "original_rows": len(cleaned_df),
        "original_columns": len(cleaned_df.columns),
        "duplicate_rows_removed": 0,
        "empty_rows_removed": 0,
        "empty_columns_removed": 0,
        "missing_values": 0
    }

    # 1. Clean column names
    cleaned_df.columns = (
        cleaned_df.columns
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # 2. Remove completely empty rows
    before = len(cleaned_df)
    cleaned_df = cleaned_df.dropna(how="all")
    report["empty_rows_removed"] = before - len(cleaned_df)

    # 3. Remove completely empty columns
    before = len(cleaned_df.columns)
    cleaned_df = cleaned_df.dropna(axis=1, how="all")
    report["empty_columns_removed"] = before - len(cleaned_df.columns)

    # 4. Remove duplicate rows
    before = len(cleaned_df)
    cleaned_df = cleaned_df.drop_duplicates()
    report["duplicate_rows_removed"] = before - len(cleaned_df)

    # 5. Remove extra spaces from text values
    for column in cleaned_df.select_dtypes(include=["object", "string"]).columns:
        cleaned_df[column] = cleaned_df[column].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    # 6. Count remaining missing values
    report["missing_values"] = int(cleaned_df.isna().sum().sum())

    report["cleaned_rows"] = len(cleaned_df)
    report["cleaned_columns"] = len(cleaned_df.columns)

    return cleaned_df, report
