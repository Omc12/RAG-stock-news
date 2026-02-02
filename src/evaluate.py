def log_retrieval(docs):
    print("\n--- RETRIEVED DOCUMENTS ---")
    for i, d in enumerate(docs, 1):
        print(f"{i}. {d['title']}")
        print(d['url'])
