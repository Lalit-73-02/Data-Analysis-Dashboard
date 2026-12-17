
import pandas as pd
import plotly.express as px


def create_chart(
    df: pd.DataFrame,
    chart_type: str,
    x_column: str,
    y_column: str = None,
    color_column: str = None
):
    """
    Generate interactive Plotly charts from a DataFrame.
    """

    if df.empty:
        raise ValueError("Dataset is empty.")

    if x_column not in df.columns:
        raise ValueError("Selected X-axis column does not exist.")

    if y_column and y_column not in df.columns:
        raise ValueError("Selected Y-axis column does not exist.")

    if color_column and color_column not in df.columns:
        raise ValueError("Selected color column does not exist.")

    if chart_type == "Bar":
        if not y_column:
            raise ValueError("Bar chart requires a Y-axis column.")

        fig = px.bar(
            df,
            x=x_column,
            y=y_column,
            color=color_column,
            title=f"{y_column} by {x_column}"
        )

    elif chart_type == "Line":
        if not y_column:
            raise ValueError("Line chart requires a Y-axis column.")

        fig = px.line(
            df,
            x=x_column,
            y=y_column,
            color=color_column,
            markers=True,
            title=f"{y_column} Trend"
        )

    elif chart_type == "Scatter":
        if not y_column:
            raise ValueError("Scatter chart requires a Y-axis column.")

        fig = px.scatter(
            df,
            x=x_column,
            y=y_column,
            color=color_column,
            title=f"{y_column} vs {x_column}"
        )

    elif chart_type == "Pie":
        fig = px.pie(
            df,
            names=x_column,
            values=y_column,
            title=f"{y_column} Distribution"
        )

    elif chart_type == "Histogram":
        fig = px.histogram(
            df,
            x=x_column,
            color=color_column,
            title=f"Distribution of {x_column}"
        )

    else:
        raise ValueError("Unsupported chart type.")

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=500
    )

    return fig
