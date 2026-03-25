from utils.ollama_client import generate
from concurrent.futures import ThreadPoolExecutor


def run_community(articles, director_output):
    print("\n[Community] Parallel discussion...")

    combined = ""
    for a in articles[:5]:
        combined += f"- {a['title']}: {a['summary']}\n"

    # 🧠 Define tasks
    def researcher_task():
        return generate(f"""
You are the Researcher agent.
Check relevance and missing important news.
You can Disagree with the Director's choice if you find something more important.

News:
{combined}

Director Output:
{director_output}

Give feedback in 2-3 lines.
""", agent="researcher")

    def director_task():
        return generate(f"""
You are the Director reviewing your own decision.

News:
{combined}

Your previous decision:
{director_output}

Give critique in 2-3 lines.
""", agent="director")

    def anchor_task():
        return generate(f"""
You are the Anchor.
Check engagement and readability.
You can Disagree with the Director's choice if you find something more important.

News:
{combined}

Director Output:
{director_output}

Give feedback in 2-3 lines.
""", agent="anchor")

    # ⚡ Run in parallel
    with ThreadPoolExecutor(max_workers=2) as executor:
        future_researcher = executor.submit(researcher_task)
        future_director = executor.submit(director_task)
        future_anchor = executor.submit(anchor_task)

        researcher_view = future_researcher.result()
        director_view = future_director.result()
        anchor_view = future_anchor.result()

    print("\n--- Researcher ---\n", researcher_view)
    print("\n--- Director ---\n", director_view)
    print("\n--- Anchor ---\n", anchor_view)

    # 🧠 Final decision (sequential)
    final_prompt = f"""
You are the final Editor.

Inputs:
Researcher: {researcher_view}
Director: {director_view}
Anchor: {anchor_view}

Original Director Output:
{director_output}

Return FINAL top 3 news.

Output:
1. Title - Reason
2. Title - Reason
3. Title - Reason
4. Title - Reason
5. Title - Reason
"""

    final_decision = generate(final_prompt, agent="director")

    return final_decision