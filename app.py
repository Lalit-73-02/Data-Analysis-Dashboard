
import io

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# MATPLOTLIB DARK THEME
# --------------------------------------------------

plt.rcParams.update({
    "figure.facecolor": "#212121",
    "axes.facecolor": "#292929",
    "axes.edgecolor": "#555555",
    "axes.labelcolor": "#F5F5F5",
    "text.color": "#F5F5F5",
    "xtick.color": "#D1D5DB",
    "ytick.color": "#D1D5DB",
    "grid.color": "#454545",
    "grid.alpha": 0.5,
    "legend.facecolor": "#303030",
    "legend.edgecolor": "#505050",
})

from PIL import Image



# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------


st.set_page_config(
    page_title="Data Analysis Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
from modules.navigation import show_navigation

show_navigation()

from modules.theme import apply_theme

apply_theme()

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 12px 16px;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="dashboard-header">
    <div>
        <div class="dashboard-eyebrow">
            DATA INTELLIGENCE PLATFORM
        </div>
        <h1>Data Analysis Studio</h1>
        <p>
            Explore datasets, discover insights and
            transform raw data into meaningful information.
        </p>
    </div>
    <div class="dashboard-status">
        <span class="status-dot"></span>
        Workspace Active
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# MAIN DASHBOARD FILE UPLOADER
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload CSV or Image",
    type=["csv", "png", "jpg", "jpeg", "webp"],
    key="main_file_uploader"
)

if uploaded_file is None:
    # Existing welcome screen code
    ...
    st.stop()


# --------------------------------------------------
# SIDEBAR: DATASET UPLOAD
# --------------------------------------------------

# --------------------------------------------------
# LOAD USER DATA
# --------------------------------------------------

df = None

with st.container(border=True):

    st.markdown("""
    <div class="welcome-panel">
        <div class="welcome-icon">✦</div>
        <div class="welcome-label">WELCOME TO YOUR WORKSPACE</div>
        <h2>Turn your data into insights.</h2>
        <p>
            Upload your dataset and start exploring,
            visualizing and understanding your data.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="upload-heading">
        <h3>Upload your dataset</h3>
        <p>CSV, PNG, JPG, JPEG or WEBP files supported</p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose your file",
        type=["csv", "png", "jpg", "jpeg", "webp"],
        label_visibility="collapsed"
    )


if uploaded_file is None:

    st.markdown("### Explore your workspace")
    st.caption("Everything you need to understand your data.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">⌘</div>
            <h3>Data Cleaning</h3>
            <p>Inspect, filter and prepare your datasets.</p>
            <span>DATA MANAGEMENT</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">▥</div>
            <h3>Visualization</h3>
            <p>Discover patterns through interactive charts.</p>
            <span>DATA EXPLORATION</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✧</div>
            <h3>AI Analysis</h3>
            <p>Get intelligent insights from your data.</p>
            <span>AI INTELLIGENCE</span>
        </div>
        """, unsafe_allow_html=True)

    st.stop()


# --------------------------------------------------
# IMAGE OCR FUNCTIONS
# --------------------------------------------------

def parse_text_to_df(raw_text):

    lines = [
        line.strip()
        for line in raw_text.splitlines()
        if line.strip()
    ]

    if not lines:
        return None

    for separator in [",", "\t", ";", "|"]:

        try:
            temp_df = pd.read_csv(
                io.StringIO("\n".join(lines)),
                sep=separator
            )

            if temp_df.shape[1] >= 2 and len(temp_df) >= 1:
                return temp_df

        except Exception:
            continue

    return None


def extract_df_from_image(image):

    try:
        import pytesseract

        ocr_text = pytesseract.image_to_string(image)

        parsed_df = parse_text_to_df(ocr_text)

        return parsed_df, ocr_text, None

    except ImportError:
        return None, "", "pytesseract is not installed."

    except Exception as error:
        return None, "", str(error)


# --------------------------------------------------
# LOAD USER DATA
# --------------------------------------------------

df = None


if uploaded_file is None:

    st.markdown("""
    <div class="welcome-panel">
        <div class="welcome-icon">✦</div>
        <div class="welcome-label">WELCOME TO YOUR WORKSPACE</div>
        <h2>Turn your data into insights.</h2>
        <p>
            Upload your dataset and start exploring,
            visualizing and understanding your data.
        </p>
        <div class="welcome-hint">
            ↑ Upload a CSV or image from the sidebar to begin
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Explore your workspace")
    st.caption("Everything you need to understand your data.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">⌘</div>
            <h3>Data Cleaning</h3>
            <p>Inspect, filter and prepare your datasets.</p>
            <span>DATA MANAGEMENT</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">▥</div>
            <h3>Visualization</h3>
            <p>Discover patterns through interactive charts.</p>
            <span>DATA EXPLORATION</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✧</div>
            <h3>AI Analysis</h3>
            <p>Get intelligent insights from your data.</p>
            <span>AI INTELLIGENCE</span>
        </div>
        """, unsafe_allow_html=True)

    st.stop()


# --------------------------------------------------
# PROCESS UPLOADED FILE
# --------------------------------------------------

try:

    raw_bytes = uploaded_file.getvalue()

    is_image = uploaded_file.type.startswith("image/")

    if is_image:

        image = Image.open(io.BytesIO(raw_bytes)).convert("RGB")

        st.subheader("🖼️ Uploaded Image Preview")

        st.image(
            image,
            caption=uploaded_file.name,
            use_container_width=True
        )

        parsed_df, ocr_text, ocr_error = extract_df_from_image(image)

        if ocr_text:

            with st.expander("View Extracted OCR Text"):
                st.code(ocr_text)

        if ocr_error:

            st.warning(
                f"Image OCR is unavailable: {ocr_error}. "
                "Try the AI Image Analysis page for Gemini-based extraction."
            )

            st.stop()

        if parsed_df is None or parsed_df.empty:

            st.warning(
                "No structured table was detected in this image. "
                "Try a clearer image or use AI Image Analysis."
            )

            st.stop()

        st.subheader("✏️ Extracted Data Table")

        df = st.data_editor(
            parsed_df,
            num_rows="dynamic",
            use_container_width=True
        )

    else:

        df = pd.read_csv(
            io.BytesIO(raw_bytes),
            sep=None,
            engine="python"
        )

        st.sidebar.success(
            f"Loaded: {uploaded_file.name}"
        )

except Exception as error:

    st.error(f"Could not process the uploaded file: {error}")
    st.stop()


# --------------------------------------------------
# DATA VALIDATION
# --------------------------------------------------

if df is None or df.empty:

    st.warning("The uploaded dataset is empty.")
    st.stop()


df = df.copy()

df.columns = [
    str(column).strip()
    for column in df.columns
]

if len(df.columns) == 0:

    st.warning("No columns found in the dataset.")
    st.stop()


# --------------------------------------------------
# NUMERIC AND CATEGORICAL COLUMNS
# --------------------------------------------------

num_cols = df.select_dtypes(
    include=[np.number]
).columns.tolist()

cat_cols = df.select_dtypes(
    exclude=[np.number]
).columns.tolist()


if not num_cols:

    st.error(
        "This dashboard requires at least one numeric column "
        "for statistical analysis and charts."
    )

    st.dataframe(df, use_container_width=True)
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("2. Filters")

filtered_df = df.copy()

if cat_cols:

    filter_col = st.sidebar.selectbox(
        "Filter by Column",
        ["None"] + cat_cols
    )

    if filter_col != "None":

        options = sorted(
            filtered_df[filter_col].dropna().unique().tolist(),
            key=str
        )

        selected_values = st.sidebar.multiselect(
            f"Select {filter_col}",
            options,
            default=options
        )

        filtered_df = filtered_df[
            filtered_df[filter_col].isin(selected_values)
        ]


# Numeric range filter

range_col = st.sidebar.selectbox(
    "Filter Numeric Range",
    ["None"] + num_cols
)

if range_col != "None":

    numeric_values = filtered_df[range_col].dropna()

    if not numeric_values.empty:

        min_value = float(numeric_values.min())
        max_value = float(numeric_values.max())

        if min_value < max_value:

            low, high = st.sidebar.slider(
                f"{range_col} Range",
                min_value,
                max_value,
                (min_value, max_value)
            )

            filtered_df = filtered_df[
                filtered_df[range_col].between(low, high)
            ]


if filtered_df.empty:

    st.warning(
        "No rows match your current filters. "
        "Please adjust the filters."
    )

    st.stop()


# --------------------------------------------------
# SHARE DATASET WITH ALL PAGES
# --------------------------------------------------

st.session_state["dataset"] = df.copy()
st.session_state["filtered_dataset"] = filtered_df.copy()
st.session_state["dataset_filename"] = uploaded_file.name


# --------------------------------------------------
# VARIABLE CONTROLS
# --------------------------------------------------

st.subheader("🎛️ Variable Controls")

c1, c2, c3, c4 = st.columns([2, 2, 2, 1])

x_col = c1.selectbox(
    "X-Axis (Primary Metric)",
    num_cols,
    index=0
)

y_col = c2.selectbox(
    "Y-Axis (Comparison Metric)",
    num_cols,
    index=1 if len(num_cols) > 1 else 0
)

grp_col = c3.selectbox(
    "Group By Category",
    ["None"] + cat_cols
)

show_trend = c4.checkbox(
    "Trendline",
    value=True
)


# --------------------------------------------------
# NUMPY STATISTICS
# --------------------------------------------------

arr_x = filtered_df[x_col].dropna().to_numpy(dtype=float)

arr_y = filtered_df[y_col].dropna().to_numpy(dtype=float)

if len(arr_x) == 0:

    st.warning("No valid numeric values available.")
    st.stop()


st.subheader(f"📐 NumPy Statistics — {x_col}")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric(
    "Mean",
    f"{np.mean(arr_x):,.2f}"
)

k2.metric(
    "Median",
    f"{np.median(arr_x):,.2f}"
)

k3.metric(
    "Std Dev",
    f"{np.std(arr_x, ddof=1) if len(arr_x) > 1 else 0.0:,.2f}"
)

k4.metric(
    "Min – Max",
    f"{np.min(arr_x):,.2f} – {np.max(arr_x):,.2f}"
)



# --------------------------------------------------
# CORRELATION
# --------------------------------------------------

x_values = pd.to_numeric(
    filtered_df[x_col], errors="coerce"
)

y_values = pd.to_numeric(
    filtered_df[y_col], errors="coerce"
)

valid_pair = pd.DataFrame({
    "x": x_values,
    "y": y_values
}).dropna()

if x_col == y_col:

    k5.metric("Correlation", "Same column")

elif (
    len(valid_pair) > 1
    and valid_pair["x"].nunique() > 1
    and valid_pair["y"].nunique() > 1
):

    correlation = valid_pair["x"].corr(valid_pair["y"])

    k5.metric("Correlation", f"{correlation:.2f}")

else:

    k5.metric("Correlation", "N/A")


# --------------------------------------------------
# SCATTER PLOT
# --------------------------------------------------

st.subheader(f"🔵 {y_col} vs. {x_col}")

plot_data = pd.DataFrame({
    "_x": x_values,
    "_y": y_values
})

if grp_col != "None":
    plot_data["_group"] = filtered_df[grp_col]

plot_data = plot_data.dropna(subset=["_x", "_y"])

fig1, ax1 = plt.subplots(figsize=(10, 4.2))

palette = [
    "#2563eb",
    "#f97316",
    "#10b981",
    "#a855f7",
    "#ef4444",
    "#06b6d4"
]

if grp_col != "None":

    groups = plot_data["_group"].unique()

    for index, value in enumerate(groups):

        subset = plot_data[
            plot_data["_group"] == value
        ]

        ax1.scatter(
            subset["_x"],
            subset["_y"],
            label=str(value),
            color=palette[index % len(palette)],
            s=80,
            alpha=0.85
        )

    ax1.legend(title=grp_col)

else:

    ax1.scatter(
        plot_data["_x"],
        plot_data["_y"],
        color="#2563eb",
        s=80,
        alpha=0.85
    )


# Trendline only when X and Y are different columns

if (
    show_trend
    and x_col != y_col
    and len(plot_data) > 1
    and plot_data["_x"].nunique() > 1
):

    slope, intercept = np.polyfit(
        plot_data["_x"],
        plot_data["_y"],
        1
    )

    x_line = np.linspace(
        plot_data["_x"].min(),
        plot_data["_x"].max(),
        100
    )

    ax1.plot(
        x_line,
        slope * x_line + intercept,
        linestyle="--",
        color="#64748b",
        label="Trendline"
    )

    ax1.legend()

ax1.set_xlabel(x_col, fontweight="bold")
ax1.set_ylabel(y_col, fontweight="bold")

ax1.grid(
    True,
    linestyle=":",
    alpha=0.5
)

fig1.tight_layout()

st.pyplot(fig1)

# --------------------------------------------------
# DISTRIBUTION AND GROUP BREAKDOWN
# --------------------------------------------------

png_buffer = io.BytesIO()

fig1.savefig(
    png_buffer,
    format="png",
    dpi=200,
    bbox_inches="tight"
)

png_buffer.seek(0)


st.subheader("📊 Distribution & Group Breakdown")

b1, b2 = st.columns(2)


with b1:

    fig2, ax2 = plt.subplots(figsize=(5.5, 3.5))

    ax2.hist(
        arr_x,
        bins=min(10, max(3, len(np.unique(arr_x)))),
        color="#2563eb",
        edgecolor="white",
        alpha=0.9
    )

    ax2.axvline(
        np.mean(arr_x),
        color="#ef4444",
        linestyle="--",
        linewidth=1.5,
        label=f"Mean ({np.mean(arr_x):,.1f})"
    )

    ax2.set_title(
        f"Distribution of {x_col}",
        fontweight="bold"
    )

    ax2.set_xlabel(x_col)
    ax2.set_ylabel("Count")

    ax2.legend()

    fig2.tight_layout()

    st.pyplot(fig2)


with b2:

    fig3, ax3 = plt.subplots(figsize=(5.5, 3.5))

    if grp_col != "None":

        means = (
            filtered_df
            .groupby(grp_col, observed=False)[x_col]
            .mean()
            .sort_values(ascending=False)
        )

        bars = ax3.bar(
            means.index.astype(str),
            means.to_numpy(),
            color=palette[:len(means)],
            edgecolor="white"
        )

        ax3.bar_label(
            bars,
            fmt="%.1f",
            padding=3,
            fontsize=8
        )

        ax3.set_title(
            f"Average {x_col} by {grp_col}",
            fontweight="bold"
        )

        ax3.set_ylabel(f"Mean {x_col}")

        plt.xticks(rotation=15)

    else:

        ax3.hist(
            arr_y,
            bins=min(10, max(3, len(np.unique(arr_y)))),
            color="#f97316",
            edgecolor="white",
            alpha=0.9
        )

        ax3.set_title(
            f"Distribution of {y_col}",
            fontweight="bold"
        )

        ax3.set_xlabel(y_col)
        ax3.set_ylabel("Count")

    fig3.tight_layout()

    st.pyplot(fig3)


# --------------------------------------------------
# DATASET AND EXPORTS
# --------------------------------------------------

st.subheader("📄 Filtered Dataset & Exports")

d1, d2 = st.columns(2)

d1.download_button(
    label="⬇️ Download Filtered CSV",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="filtered_data.csv",
    mime="text/csv"
)

d2.download_button(
    label="🖼️ Download Scatter Chart (PNG)",
    data=png_buffer,
    file_name="scatter_analysis.png",
    mime="image/png"
)

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.success("Data analysis completed successfully!")
