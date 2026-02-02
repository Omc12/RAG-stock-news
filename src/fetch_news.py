import feedparser
from newspaper import Article

def fetch_news(ticker, limit=8):
    url = f"https://news.google.com/rss/search?q={ticker}+stock"
    feed = feedparser.parse(url)

    articles = []
    for entry in feed.entries[:limit]:
        try:
            article = Article(entry.link)
            article.download()
            article.parse()

            articles.append({
                "title": entry.title,
                "text": article.text,
                "url": entry.link
            })
        except:
            continue

    return articles

