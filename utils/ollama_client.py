import requests
import time

OLLAMA_URL = "http://localhost:11434/api/generate"

# 🎯 Model routing per agent
MODEL_MAP = {
    "researcher": "qwen2:1.5b",
    "director": "gemma:2b",
    "anchor": "gemma:2b",
    "fallback": "tinyllama"
}


def generate(prompt, agent="researcher"):
    primary_model = MODEL_MAP.get(agent, "qwen2:1.5b")
    fallback_model = MODEL_MAP["fallback"]

    # 🔁 Retry once
    try:
        return _call_ollama(prompt, primary_model, agent)
    except Exception as e:
        print(f"[Retry] {e}")
        try:
            return _call_ollama(prompt, primary_model, agent + " (retry)")
        except Exception as e2:
            print(f"[Fallback Triggered] {e2}")
            return _call_ollama(prompt, fallback_model, agent + " (fallback)")


def _call_ollama(prompt, model, agent):
    start_time = time.time()

    res = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    end_time = time.time()

    if res.status_code != 200:
        raise Exception(f"HTTP {res.status_code}: {res.text}")

    data = res.json()
    response_text = data.get("response", "")

    # 📊 Metrics
    prompt_tokens = data.get("prompt_eval_count", 0)
    completion_tokens = data.get("eval_count", 0)
    total_tokens = prompt_tokens + completion_tokens

    duration = end_time - start_time
    tps = completion_tokens / duration if duration > 0 else 0

    print("\n[LLM CALL]")
    print(f"Agent: {agent}")
    print(f"Model: {model}")
    print(f"Tokens → Prompt: {prompt_tokens}, Completion: {completion_tokens}, Total: {total_tokens}")
    print(f"Time: {duration:.2f}s | Tokens/sec: {tps:.2f}")

    return response_text