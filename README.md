# FMCG Sales AI Assistant (RAG Chatbot)

An AI-powered chatbot that answers natural language questions about FMCG sales data using Retrieval Augmented Generation (RAG).

## Project Overview

This application allows business users to ask plain English questions about sales data and receive intelligent, data-grounded answers — without writing any SQL or code.

Example questions it can answer:
- Which category has the highest sales?
- Which region should we focus on for growth?
- Compare North and South region performance

## How It Works (RAG Architecture)

1. Retrieval — The app reads the sales dataset and generates a structured summary
2. Augmentation — This summary is injected into the AI system prompt as context
3. Generation — The LLM (LLaMA 3.1 via Groq) generates an answer grounded in actual data

## Tech Stack

- Streamlit — Web interface
- Groq API — Fast LLM inference (LLaMA 3.1 8B)
- Pandas — Data processing
- python-dotenv — Secure API key management

## Key Learning

During testing, the model occasionally reasoned with incomplete data and made explicit assumptions when exact metrics werent directly available. This highlighted that RAG output quality depends heavily on completeness of retrieved context, and AI recommendations should be validated before business use.

## How to Run

pip install streamlit groq pandas python-dotenv
python create_data.py
streamlit run app.py

You need a free Groq API key from console.groq.com stored in a .env file:
GROQ_API_KEY=your_key_here

## Author

Raashikah K — Data Analyst | FMCG and Applied AI | Nielsen IQ
