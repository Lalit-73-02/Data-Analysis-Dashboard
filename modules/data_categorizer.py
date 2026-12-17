
import pandas as pd


def categorize_columns(df: pd.DataFrame) -> dict:
    """
    Automatically identify common business data columns.
    Returns column names and their detected categories.
    """

    categories = {
        "Product": ["product", "item", "product_name", "item_name"],
        "Sales": ["sales", "revenue", "total_sales", "sales_amount"],
        "Price": ["price", "unit_price", "cost", "rate"],
        "Quantity": ["quantity", "qty", "units", "stock"],
        "Profit": ["profit", "net_profit", "gross_profit"],
        "Date": ["date", "order_date", "created_at", "timestamp"],
        "Category": ["category", "type", "department"],
        "Customer": ["customer", "client", "customer_name"],
        "Location": ["location", "city", "country", "address"]
    }

    result = {}

    for column in df.columns:

        normalized = str(column).strip().lower()
        detected_category = "Other"

        # Match column name
        for category, keywords in categories.items():
            if normalized in keywords or any(
                keyword in normalized for keyword in keywords
            ):
                detected_category = category
                break

        # Detect dates when column name did not identify one
        if detected_category == "Other":
            if "date" in normalized or "time" in normalized:
                detected_category = "Date"

        # Detect numeric or text data type
        dtype = str(df[column].dtype)

        result[column] = {
            "category": detected_category,
            "data_type": dtype
        }

    return result
