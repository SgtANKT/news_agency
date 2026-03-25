import feedparser

def fetch_news():
    urls = [
        "https://news.google.com/rss/search?q=artificial+intelligence&hl=en-IN&gl=IN&ceid=IN:en",
        "https://techcrunch.com/tag/artificial-intelligence/feed/",
        "https://www.technologyreview.com/topic/artificial-intelligence/feed"
    ]

    articles = []
    seen_titles = set()
    MAX_ARTICLES = 10

    for url in urls:
        feed = feedparser.parse(url)

        for entry in feed.entries:
            if len(articles) >= MAX_ARTICLES:
                break

            title = entry.title.strip()

            # keyword filter
            keywords = ["ai", "artificial intelligence", "llm", "openai", "anthropic", "machine learning"]
            text = (title + entry.get("summary", "")).lower()

            if not any(k in text for k in keywords):
                continue

            if title in seen_titles:
                continue
            seen_titles.add(title)

            articles.append({
                "title": title,
                "summary": entry.get("summary", ""),
                "link": entry.link
            })

        if len(articles) >= MAX_ARTICLES:
            break

    print(f"[Reporter] AI Articles fetched: {len(articles)}")
    return articles