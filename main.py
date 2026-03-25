from agents.reporter import run_reporter
from agents.researcher import run_researcher
from agents.director import run_director
from agents.community import run_community
from agents.anchor import run_anchor
from services.whatsapp_sender import send_whatsapp


def main():
    articles = run_reporter()

    clean_news = run_researcher(articles)

    director_output = run_director(clean_news)

    # 🧠 Community discussion
    final_news = run_community(clean_news, director_output)

    # 🎤 Final script
    final_script = run_anchor(final_news)

    print("\n=== FINAL NEWS ===")
    print(final_script)

    # 📲 Send to WhatsApp
    send_whatsapp(final_script)


if __name__ == "__main__":
    main()