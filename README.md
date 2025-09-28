An advanced AI-powered platform for scientific research collaboration. It helps researchers analyze vast amounts of papers across disciplines, identify knowledge gaps, generate hypotheses, automate literature reviews, and assist in grant proposal writing — all while ensuring academic integrity.

🚀 Features

Upload / Fetch Papers: Upload PDFs or fetch from arXiv.

Text Analysis: Extract and process research content using PyMuPDF.

Embeddings & Search: Use Sentence Transformers for semantic search and knowledge gap detection.

AI Insights: Generate literature reviews, hypotheses, and grant proposal drafts with Ollama LLM.

Cross-Disciplinary Links: Connect ideas across different research fields.

Multilingual Support: Accessible in English and major Indian languages.

User Interface: Streamlit dashboard with modern, mobile-friendly design.

Integrity & Citations: Provides proper citations and avoids plagiarism.

🛠️ Tech Stack

Frontend & UI: Streamlit

Backend: Python

Paper Source: arXiv API, PDF (PyMuPDF)

Embeddings: Sentence Transformers

LLM Engine: Ollama

Storage: In-memory embeddings (can extend to vector DBs like FAISS/Chroma)

📥 Input & 📤 Output

Input: Research papers (PDF or fetched from arXiv)

Output:

Literature review summary

Knowledge gaps & research opportunities

Hypothesis suggestions

Draft grant proposals

⚡ How It Works (Flow)

Upload or fetch research papers.

Extract and embed content.

Perform semantic search & detect gaps.

Generate AI-powered insights (reviews, hypotheses, proposals).

View results in an interactive Streamlit dashboard.
