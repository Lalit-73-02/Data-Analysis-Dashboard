
import streamlit as st
import pandas as pd

from modules.image_analyzer import analyze_image
from modules.theme import apply_theme

apply_theme()
st.set_page_config(
    page_title="AI Image Analysis",
    page_icon="🖼️",
    layout="wide"
)
from modules.navigation import show_navigation

show_navigation()

st.title("🖼️ AI Image Analysis")
st.write(
    "Upload an image containing a table, invoice, "
    "product list or other structured information."
)

uploaded_file = st.file_uploader(
    "Upload your image",
    type=["png", "jpg", "jpeg", "webp"],
    help="Supported formats: PNG, JPG, JPEG and WEBP"
)

if uploaded_file:
    st.subheader("Image Preview")

    st.image(
        uploaded_file,
        caption=uploaded_file.name,
        use_container_width=True
    )

    if st.button("🚀 Analyze Image", type="primary"):

        with st.spinner("Gemini AI is analyzing your image..."):

            try:
                image_bytes = uploaded_file.getvalue()

                result = analyze_image(
                    image_bytes=image_bytes,
                    mime_type=uploaded_file.type
                )

                st.session_state["image_analysis"] = result

                st.success("Image analysis completed!")

            except Exception as error:
                st.error(f"Analysis failed: {error}")

result = st.session_state.get("image_analysis")

if result:

    st.divider()
    st.header("📊 Analysis Results")

    st.subheader("Image Summary")
    st.write(result.get("image_summary", "No summary available."))

    rows = result.get("rows", [])

    if rows:
        df = pd.DataFrame(rows)

        st.subheader("Extracted Data")
        st.dataframe(df, use_container_width=True)

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name="image_analysis.csv",
            mime="text/csv"
        )
    else:
        st.info("No structured table data was detected.")

    notes = result.get("notes", [])

    if notes:
        st.subheader("AI Observations")
        for note in notes:
            st.write(f"- {note}")
