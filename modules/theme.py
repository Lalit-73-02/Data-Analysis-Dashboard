
import streamlit as st


def apply_theme():

    st.markdown("""
    <style>

    
    /* HIDE DEFAULT STREAMLIT NAVIGATION */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
    display: none;
}

/* STATISTICS METRIC CARDS */

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #303030, #252525);
    border: 1px solid #414141;
    border-radius: 13px;
    padding: 18px 16px;
    min-height: 105px;
    transition: 0.2s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: #10A37F;
    transform: translateY(-3px);
}

div[data-testid="stMetricLabel"] {
    color: #A3A3A3 !important;
    font-size: 12px !important;
}

div[data-testid="stMetricValue"] {
    color: #10A37F !important;
    font-size: 24px !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricDelta"] {
    font-size: 11px !important;
}



/* SECTION HEADINGS */

h2, h3 {
    color: #F5F5F5 !important;
    font-weight: 650 !important;
}

.stCaption {
    color: #A3A3A3 !important;
}

hr {
    border-color: #414141 !important;
}


    
/* VARIABLE CONTROLS */

div[data-testid="stSelectbox"] {
    background: #292929;
    padding: 12px;
    border: 1px solid #414141;
    border-radius: 12px;
    margin-bottom: 8px;
}

div[data-testid="stSelectbox"] label {
    color: #A3A3A3 !important;
    font-size: 12px;
    font-weight: 600;
}

div[data-baseweb="select"] > div {
    background-color: #202020 !important;
    border: 1px solid #505050 !important;
    border-radius: 8px !important;
}

div[data-baseweb="select"] span {
    color: #F5F5F5 !important;
}

div[data-testid="stCheckbox"] label {
    color: #D1D5DB !important;
}


    /* MAIN UPLOAD AREA */

.upload-heading h3 {
    color: #F5F5F5;
    font-size: 17px;
    margin-bottom: 4px;
}

.upload-heading p {
    color: #A3A3A3;
    font-size: 12px;
}

div[data-testid="stFileUploader"] {
    background: #292929;
    border: 1px dashed #10A37F;
    border-radius: 12px;
    padding: 12px;
}

div[data-testid="stFileUploader"] section {
    background: transparent;
    border: none;
}


/* HIDE DEFAULT STREAMLIT NAVIGATION */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
    display: none;
}

/* CUSTOM SIDEBAR LINKS */
section[data-testid="stSidebar"] [data-testid="stPageLink"] a {
    background: transparent !important;
    border-radius: 9px;
    padding: 10px 12px;
    transition: 0.2s ease;
}

section[data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {
    background: #303030 !important;
}

/* SIDEBAR BRAND */
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 4px 22px 4px;
}

.sidebar-logo {
    background: #10A37F;
    color: white;
    width: 42px;
    height: 42px;
    display: flex;
    justify-content: center;
    align-items: center;
    border-radius: 12px;
    font-size: 22px;
}

.sidebar-brand h3 {
    font-size: 17px;
    margin: 0;
    color: #F5F5F5;
}

.sidebar-brand p {
    font-size: 11px;
    color: #A3A3A3;
    margin: 3px 0 0 0;
}

.sidebar-section {
    color: #10A37F;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin: 18px 0 8px 4px;
}


/* SIDEBAR NAVIGATION */

section[data-testid="stSidebar"] {
    background: #171717 !important;
    border-right: 1px solid #303030;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
    padding: 12px 10px 20px 10px;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a {
    background: transparent;
    border-radius: 9px;
    padding: 11px 14px;
    margin: 4px 0;
    transition: all 0.2s ease;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a:hover {
    background: #2B2B2B !important;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] {
    background: #303030 !important;
    border-left: 3px solid #10A37F;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a span {
    color: #D1D5DB !important;
    font-size: 14px;
    font-weight: 500;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] span {
    color: #10A37F !important;
    font-weight: 600;
}

/* SIDEBAR DIVIDER */

section[data-testid="stSidebar"] hr {
    border-color: #353535 !important;
    margin: 18px 0;
}


    /* =================================
       1. GLOBAL APPLICATION
    ================================= */

    :root {
        --bg-main: #212121;
        --bg-sidebar: #171717;
        --bg-card: #2B2B2B;
        --bg-hover: #353535;
        --border: #414141;
        --accent: #10A37F;
        --accent-hover: #0D8F70;
        --text-primary: #F5F5F5;
        --text-secondary: #A3A3A3;
    }

    .stApp {
        background: var(--bg-main);
        color: var(--text-primary);
    }

    .main .block-container {
        max-width: 1450px;
        padding: 2rem 2.5rem 3rem;
    }

    
/* WELCOME PANEL */

.welcome-panel {
    background: linear-gradient(120deg, #292929, #202020);
    border: 1px solid #414141;
    border-radius: 18px;
    padding: 38px;
    margin-bottom: 30px;
}

.welcome-icon {
    color: #10A37F;
    font-size: 30px;
    margin-bottom: 15px;
}

.welcome-label {
    color: #10A37F;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.welcome-panel h2 {
    color: #F5F5F5;
    font-size: 32px;
    margin: 12px 0;
}

.welcome-panel p {
    color: #A3A3A3;
    font-size: 15px;
}

.welcome-hint {
    display: inline-block;
    margin-top: 18px;
    padding: 11px 16px;
    background: #303030;
    border: 1px solid #414141;
    border-radius: 9px;
    color: #10A37F;
    font-size: 13px;
}

/* FEATURE CARDS */

.feature-card {
    background: #292929;
    border: 1px solid #414141;
    border-radius: 15px;
    padding: 24px;
    min-height: 185px;
    transition: 0.2s ease;
}

.feature-card:hover {
    border-color: #10A37F;
    transform: translateY(-4px);
    background: #303030;
}

.feature-icon {
    color: #10A37F;
    font-size: 28px;
    margin-bottom: 18px;
}

.feature-card h3 {
    color: #F5F5F5;
    font-size: 19px;
}

.feature-card p {
    color: #A3A3A3;
    font-size: 13px;
}

.feature-card span {
    display: inline-block;
    color: #10A37F;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 10px;
}

    /* =================================
       2. SIDEBAR
    ================================= */

    section[data-testid="stSidebar"] {
        background: var(--bg-sidebar);
        border-right: 1px solid var(--border);
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 1.5rem;
    }

    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: var(--text-secondary);
    }

    section[data-testid="stSidebar"] [data-testid="stPageLink"] a {
        background: transparent;
        border-radius: 9px;
        padding: 10px 12px;
        transition: background 0.2s ease;
    }

    section[data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {
        background: var(--bg-hover);
    }

    section[data-testid="stSidebar"] [data-testid="stPageLink"] a[aria-current="page"] {
        background: #303D39;
        border-left: 3px solid var(--accent);
    }

    /* =================================
       3. HEADINGS AND TEXT
    ================================= */

    h1, h2, h3, h4 {
        color: var(--text-primary) !important;
        font-weight: 650 !important;
        letter-spacing: -0.4px;
    }

    p, label {
        color: #D1D5DB;
    }

    [data-testid="stCaptionContainer"] {
        color: var(--text-secondary);
    }

    
/* DASHBOARD HEADER */

.dashboard-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    padding: 28px 30px;
    margin: 8px 0 28px 0;
    background: linear-gradient(120deg, #2b2b2b, #202020);
    border: 1px solid #414141;
    border-radius: 18px;
}

.dashboard-eyebrow {
    color: #10A37F;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.dashboard-header h1 {
    color: #F5F5F5;
    font-size: 30px;
    font-weight: 700;
    margin: 0 0 8px 0;
}

.dashboard-header p {
    color: #A3A3A3;
    font-size: 14px;
    margin: 0;
}

.dashboard-status {
    white-space: nowrap;
    color: #D1D5DB;
    background: #303030;
    border: 1px solid #414141;
    padding: 10px 14px;
    border-radius: 30px;
    font-size: 12px;
}

.status-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    background: #10A37F;
    border-radius: 50%;
    margin-right: 8px;
}

    /* =================================
       4. METRIC CARDS
    ================================= */

    div[data-testid="stMetric"] {
        background: var(--bg-card);
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 20px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        border-color: var(--accent);
    }

    div[data-testid="stMetricLabel"] {
        color: var(--text-secondary);
    }

    div[data-testid="stMetricValue"] {
        color: var(--accent);
        font-weight: 700;
    }

    /* =================================
       5. BUTTONS
    ================================= */

    .stButton > button {
        background: var(--accent);
        color: white;
        border: 1px solid var(--accent);
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        background: var(--accent-hover);
        border-color: var(--accent-hover);
        color: white;
        transform: translateY(-1px);
    }

    .stDownloadButton > button {
        background: var(--bg-card);
        color: var(--accent);
        border: 1px solid var(--accent);
        border-radius: 10px;
        font-weight: 600;
    }

    .stDownloadButton > button:hover {
        background: #303D39;
        color: white;
        border-color: var(--accent);
    }

    /* =================================
       6. INPUT FIELDS
    ================================= */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background: #303030;
        color: white;
        border: 1px solid #505050;
        border-radius: 10px;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: var(--accent);
        box-shadow: 0 0 0 1px var(--accent);
    }

    /* =================================
       7. SELECT BOXES
    ================================= */

    div[data-baseweb="select"] > div {
        background: #303030;
        border-color: #505050;
        border-radius: 9px;
    }

    /* =================================
       8. DATA TABLES
    ================================= */

    div[data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
    }

    /* =================================
       9. FILE UPLOADER
    ================================= */

    section[data-testid="stFileUploader"] {
        background: var(--bg-card);
        border: 1px dashed var(--accent);
        border-radius: 14px;
        padding: 16px;
    }

    section[data-testid="stFileUploader"] button {
        border-radius: 8px;
    }

    /* =================================
       10. EXPANDERS
    ================================= */

    details[data-testid="stExpander"] {
        background: var(--bg-card);
        border: 1px solid var(--border);
        border-radius: 12px;
    }

    details[data-testid="stExpander"] summary:hover {
        color: var(--accent);
    }

    /* =================================
       11. ALERTS AND DIVIDERS
    ================================= */

    div[data-testid="stAlert"] {
        border-radius: 11px;
    }

    hr {
        border-color: var(--border);
    }

    /* =================================
       12. LINKS
    ================================= */

    a {
        color: var(--accent);
    }

    /* =================================
       13. SCROLLBAR
    ================================= */

    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-main);
    }

    ::-webkit-scrollbar-thumb {
        background: #555555;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: var(--accent);
    }

    /* =================================
       14. HIDE STREAMLIT BRANDING
    ================================= */

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    </style>
    """, unsafe_allow_html=True)
