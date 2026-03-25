from utils.ollama_client import generate
from concurrent.futures import ThreadPoolExecutor, as_completed


def summarize_article(article):
    print(f"\n[Researcher] Processing: {article['title'][:60]}...")

    prompt = f"""
Summarize this news in 2-3 lines.
- Find what is the crux of the news
- What is the impact of the news
- Who are the key players involved
- Do not just rephrase the title, add more details from the content
- Use a professional tone.

Title: {article['title']}
Content: {article['summary']}
"""

    summary = generate(prompt, agent="researcher")

    return {
        "title": article["title"],
        "summary": summary,
        "link": article["link"]
    }


def run_researcher(articles):
    print("\n[Researcher] Parallel processing...")

    results = []

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(summarize_article, a) for a in articles]

        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as e:
                print("[Error]", e)

    print(f"[Researcher] Processed {len(results)} articles")
    return results