from utils.ollama_client import generate

def run_anchor(top_news):
    print("\n[Anchor] Generating news script...")

    prompt = f"""
You are a professional news anchor.

Convert the selected headlines into a clean news blog.

- Keep it concise
- Do not mention visual cues for cameras or graphics
- Give the report as you are writing a blog post, not a spoken script.
- Make it engaging
- Use a professional tone

IMPORTANT:
- Your final output must always be STRICTLY under 1500 characters (for WhatsApp delivery) If the news is too long, summarize it further to fit the limit.

News:
{top_news}

Output format:

Headline:
...
Summary:
----------------------------------------------------------------
Headline:
...
Summary:
----------------------------------------------------------------
Headline:
...
Summary:
------------------------------------------------------------------
Headline:
...
Summary:
-----------------------------------------------------------------
Headline:
...
Summary:
-----------------------------------------------------------------
"""

    script = generate(prompt, agent="anchor")

    return script