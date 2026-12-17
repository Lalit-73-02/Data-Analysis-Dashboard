
import streamlit as st
import pandas as pd

from modules.ai_assistant import ask_data_question
from modules.theme import apply_theme

apply_theme()
st.set_page_config(
    page_title="AI Data Assistant",
    page_icon="🤖",
    layout="wide"
)
from modules.navigation import show_navigation

show_navigation()

st.title("🤖 AI Data Assistant")
st.write("Ask questions about your dataset using natural language.")

uploaded_file = st.file_uploader(
    "Upload CSV dataset",
    type=["csv"]
)

if uploaded_file:
    try:
        df = pd.read_csv(uploaded_file)

        st.subheader("Dataset Preview")
        st.dataframe(df.head(10), use_container_width=True)

        question = st.text_area(
            "Ask your question",
            placeholder="Which product has the highest sales?"
        )

        if st.button("Ask AI", type="primary"):
            if question.strip():

                with st.spinner("AI is analyzing your dataset..."):
                    try:
                        answer = ask_data_question(df, question)

                        st.subheader("AI Answer")
                        st.write(answer)

                    except Exception as error:
                        st.error(f"Analysis failed: {error}")
            else:
                st.warning("Please enter a question.")

    except Exception as error:
        st.error(f"Could not read CSV: {error}")

else:
    st.info("Please upload a CSV file to start.")
