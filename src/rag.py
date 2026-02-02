import google.genai as genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def build_prompt(docs, question):
    context = "\n\n".join(
        f"- {d['title']}\n{d['text'][:500]}" for d in docs
    )

    prompt = f"""
        You are a stock research assistant.
        Answer ONLY using the context below.
        If information is missing, say so.

        CONTEXT:
        {context}

        QUESTION:
        {question}

        Answer with:
        - Summary
        - Bullish points
        - Bearish risks
        """
    return prompt

def generate_answer(prompt, api_key):
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt,
        config={
            "temperature": 0,
            "max_output_tokens": 500
        }
    )

    return response.text
