# FMCG Sales AI Assistant (RAG Chatbot)

An AI-powered chatbot that answers natural language questions about FMCG sales data using Retrieval Augmented Generation (RAG).

## Project Overview

This application allows business users to ask plain English questions about sales data and receive intelligent, data-grounded answers — without writing any SQL or code.

**Example questions it can answer:**
- "Which category has the highest sales?"
- "Which region should we focus on for growth?"
- "Compare North and South region performance"

## How It Works (RAG Architecture)

1. **Retrieval** — The app reads the sales dataset and generates a structured summary (totals, category breakdown, regional breakdown)
2. **Augmentation** — This summary is injected into the AI's system prompt as context
3. **Generation** — The LLM (LLaMA 3.1 via Groq) generates an answer grounded in the actual data, not just general knowledge

## Tech Stack

- **Streamlit** — Web interface
- **Groq API** — Fast LLM inference (LLaMA 3.1 8B)
- **Pandas** — Data processing
- **python-dotenv** — Secure API key management

## Key Learning & Limitation Observed

During testing, the model occasionally reasoned with incomplete data and made explicit assumptions when exact metrics (like price-per-unit) weren't directly available in the summary. This highlighted an important RAG principle: **output quality depends heavily on the completeness of retrieved context**, and AI-generated business recommendations should always be validated before use in decision-making.

## How to Run

```bash
pip install streamlit groq pandas python-dotenv
python create_data.py
streamlit run app.py
```

You'll need a free Groq API key from console.groq.com stored in a `.env` file:
```
GROQ_API_KEY=your_key_here
```

## Author

**Raashikah K** — Data Analyst | FMCG & Applied AI | Nielsen IQ