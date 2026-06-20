import streamlit as st
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)

# Page setup
st.title("FMCG Sales AI Assistant")
st.write("Ask me anything about the sales data!")

# Load the data
df = pd.read_csv("sales_data.csv")

# Show data preview
with st.expander("View Raw Data"):
    st.dataframe(df.head(10))

# Convert data to text summary for AI to read
def get_data_summary(df):
    summary = f"""
    Total rows: {len(df)}
    Columns: {df.columns.tolist()}
    
    Sales by Category:
    {df.groupby('Category')['Sales'].sum().to_string()}
    
    Sales by Region:
    {df.groupby('Region')['Sales'].sum().to_string()}
    
    Total Sales: {df['Sales'].sum()}
    Average Sales: {df['Sales'].mean()}
    """
    return summary

data_summary = get_data_summary(df)

# Chat input
user_question = st.text_input("Ask your question:")

if user_question:
    with st.spinner("Thinking..."):
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system", 
                    "content": f"You are a helpful data analyst. Use this data to answer questions: {data_summary}"
                },
                {
                    "role": "user", 
                    "content": user_question
                }
            ]
        )
        answer = response.choices[0].message.content
        st.write("### Answer")
        st.write(answer)