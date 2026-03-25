from services.rss_fetcher import fetch_news

def run_reporter():
    articles = fetch_news()
    print(f"[Reporter] Fetched {len(articles)} articles")
    return articles


if __name__ == "__main__":
    run_reporter()