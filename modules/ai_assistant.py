
import os
import pandas as pd

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


def ask_data_question(df: pd.DataFrame, question: str) -> str:
    """
    Answer questions about a dataset using Gemini AI.
    """

    if not API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in .env.")

    if not question or not question.strip():
        raise ValueError("Please enter a question.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    client = genai.Client(api_key=API_KEY)

    # Limit the data sent to the AI
    sample_df = df.head(100)

    dataset_info = f"""
    Dataset shape: {df.shape}

    Column names and data types:
    {df.dtypes.to_string()}

    Dataset sample (maximum 100 rows):
    {sample_df.to_csv(index=False)}
    """

    prompt = f"""
    You are a professional data analysis assistant.

    Analyze the dataset information below and answer the user's question.

    Instructions:
    1. Use only the supplied dataset information.
    2. Do not invent facts or numbers.
    3. Clearly mention if the available sample is insufficient.
    4. Explain calculations in simple language.
    5. Keep the answer clear and structured.

    DATASET:
    {dataset_info}

    USER QUESTION:
    {question}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text
