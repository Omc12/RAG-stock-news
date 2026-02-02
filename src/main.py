import os
from dotenv import load_dotenv
from fetch_news import fetch_news
from retrieval import HybridRetriever
from rag import build_prompt, generate_answer
from evaluate import log_retrieval

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY environment variable not set.") 

print(f"API key loaded: {API_KEY[:10]}...")

ticker = "TSLA"
question = "Is the stock bullish or bearish this week?"

print("Fetching news...")
news = fetch_news(ticker)
print(f"Retrieved {len(news)} articles")

retriever = HybridRetriever(news)

print("Retrieving relevant documents...")
retrieved_docs = retriever.retrieve(question, top_k=5)
log_retrieval(retrieved_docs)

print("Building prompt...")
prompt = build_prompt(retrieved_docs, question)

print("Generating answer...")
answer = generate_answer(prompt, API_KEY)

print("\n===== ANSWER =====")
print(answer)
