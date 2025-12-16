# Research Assistant Application

import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()

# ---------------- UI ----------------
st.header("Research Assistant 😎")

query = st.text_input(
    "Enter Research Paper Name",
    placeholder="e.g., The Annotated Transformer"
)

style_options = st.selectbox(
    "Select Explanation Style",
    [
        "Beginner-Friendly",
        "Technical (Focus on algorithms/math)",
        "Code-Oriented (Focus on implementation details)",
        "Mathematical (Focus on core equations and proofs)",
        "Historical Context (Focus on preceding work)",
        "High-Level Overview"
    ]
)

length_options = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)"
    ]
)

st.write(
    f"You want an explanation of **'{query}'** "
    f"with a **'{style_options}'** style "
    f"and a **'{length_options}'** length."
)

# ---------------- Prompt ----------------
template = PromptTemplate(
    input_variables=["query", "style", "length"],
    template="""
You are an expert academic research summarizer.

Target Paper: {query}
Explanation Style: {style}
Explanation Length: {length}

STRUCTURE:
1. Main Finding (1–2 sentences)
2. Key Method
3. Result Details
4. Broader Impact

Research Paper Text:
[PASTE THE FULL ABSTRACT, INTRODUCTION, AND CONCLUSION HERE]
"""
)

# ---------------- Model ----------------
model = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.1-8b-instant"
)

# ---------------- Action ----------------
if st.button("Summarize"):
    if not query:
        st.warning("Please enter a research paper name.")
    else:
        prompt = template.invoke({
            "query": query,
            "style": style_options,
            "length": length_options
        })

        response = model.invoke(prompt)
        st.write(response.content)
