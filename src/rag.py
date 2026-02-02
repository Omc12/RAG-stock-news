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
