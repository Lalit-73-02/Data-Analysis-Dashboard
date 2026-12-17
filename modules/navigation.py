
import streamlit as st


def show_navigation():

    with st.sidebar:

        st.markdown("""
        <div class="sidebar-brand">
            <div class="sidebar-logo">▥</div>
            <div>
                <h3>Data Studio</h3>
                <p>Intelligence Workspace</p>
            </div>
        </div>
        <hr>
        <div class="sidebar-section">WORKSPACE</div>
        """, unsafe_allow_html=True)

        st.page_link("app.py", label="Overview", icon="🏠")

        st.page_link(
            "pages/1_Data_Overview.py",
            label="Data Overview",
            icon="📋"
        )

        st.page_link(
            "pages/2_AI_Image_Analysis.py",
            label="AI Image Analysis",
            icon="🖼️"
        )

        st.page_link(
            "pages/3_Data_Visualization.py",
            label="Data Visualization",
            icon="📊"
        )

        st.page_link(
            "pages/4_AI_Data_Assistant.py",
            label="AI Data Assistant",
            icon="🤖"
        )

        st.page_link(
            "pages/5_Reports.py",
            label="Reports",
            icon="📁"
        )

        st.markdown("<hr>", unsafe_allow_html=True)
