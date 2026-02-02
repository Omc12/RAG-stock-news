from fetch_news import fetch_news
from retrieval import HybridRetriever
from rag import build_prompt

ticker = "TSLA"
question = "Is the stock bullish or bearish?"

news = fetch_news(ticker)
retriever = HybridRetriever(news)

retrieved_docs = retriever.retrieve(question)

prompt = build_prompt(retrieved_docs, question)
print(prompt)
