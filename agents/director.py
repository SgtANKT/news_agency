from utils.ollama_client import generate

def run_director(articles):
    print("\n[Director] Selecting top news...")

    combined = ""
    for i, a in enumerate(articles):
        combined += f"{i+1}. {a['title']}\nSummary: {a['summary']}\n\n"

    prompt = f"""
You are a AI News editor.

From the list below:
- Pick top 5 most important news based on impact and relevance
- Rank them (1 = most important)
- Give 1-line reason for each
- Do not just pick based on the title, consider the summary as well

News:
{combined}

Output format:
1. Title - Reason
2. Title - Reason
3. Title - Reason
4. Title - Reason
5. Title - Reason
"""

    result = generate(prompt, agent="director")

    return result