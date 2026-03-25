# 📰 NewsAgency

A lightweight, modular AI-powered news aggregation and curation system. NewsAgency autonomously fetches raw news from multiple RSS feeds, processes them through specialized AI agents, and delivers curated news summaries via WhatsApp.

## ✨ Key Features

- **RSS Feed Aggregation**: Automatically fetches news from multiple sources
- **Multi-Agent Workflow**: News flows through specialized AI agents for intelligent processing
- **Local LLM Integration**: Uses Ollama for fast, private, and cost-free text generation
- **Smart Filtering**: Keyword-based filtering to extract relevant articles
- **Duplicate Detection**: Eliminates duplicate stories across feeds
- **WhatsApp Delivery**: Sends final news summaries directly to WhatsApp
- **Minimal Dependencies**: Lightweight architecture with no heavy cloud APIs required

## 🏗️ Architecture

NewsAgency uses a multi-agent pipeline:

```
[RSS Feeds] → [Reporter] → [Researcher] → [Director] → [Community] → [Anchor] → [WhatsApp]
```

### Agent Roles

- **Reporter**: Fetches and aggregates raw news from RSS feeds
- **Researcher**: Cleans and validates article data
- **Director**: Selects top 5 most important stories and ranks them
- **Community**: Analyzes and discusses the selected news for broader context
- **Anchor**: Crafts the final news script in a polished format
- **WhatsApp Sender**: Delivers the curated news summary to recipients

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- [Ollama](https://ollama.ai/) installed and running locally
- RSS feed access (automatic via feedparser)
- WhatsApp Business account (optional, for sending news)

### Installation

1. **Clone the repository**
   ```bash
   cd NewsAgency
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install feedparser requests
   ```

4. **Ensure Ollama is running**
   - Download and install [Ollama](https://ollama.ai/)
   - Run: `ollama serve`
   - Pull a model: `ollama pull neural-chat` (or your preferred model)

### Configuration

Edit `config.py` to customize:

```python
# RSS feed sources
RSS_FEEDS = [
    "https://news.google.com/rss/search?q=artificial+intelligence",
    "https://techcrunch.com/feed/",
]

# Ollama configuration
OLLAMA_MODEL = "neural-chat"
OLLAMA_HOST = "http://localhost:11434"

# WhatsApp configuration
WHATSAPP_PHONE = "+1234567890"
WHATSAPP_API_KEY = "your_api_key"
```

### Usage

Run the news curation pipeline:

```bash
python main.py
```

Output will:
1. Fetch latest news from configured feeds
2. Process through AI agents
3. Display final curated news in console
4. Send to WhatsApp (if configured)

## 📊 Output Example

```
=== FINAL NEWS ===

Today's Top News Stories:

1. 📌 OpenAI Releases GPT-5 - Revolutionary AI Capabilities
   After months of anticipation, OpenAI unveiled GPT-5...

2. 📌 Google Announces Gemini 2.0 - Enterprise Features
   Google's latest model brings enterprise-grade capabilities...

3. 📌 AI Scientists Win Breakthrough Award
   Researchers win prestigious award for neural networks...
```

## 🎯 Why NewsAgency is Lightweight

### 1. **Local LLM Processing**
   - Ollama runs locally, no cloud API calls
   - Faster response times, complete data privacy
   - No per-request costs

### 2. **Minimal Dependencies**
   ```
   feedparser     - Parse RSS feeds (tiny footprint)
   requests       - HTTP library (already in most projects)
   ```
   
### 3. **Efficient Agent Design**
   - Single-responsibility agents
   - Streamlined data flow pipeline
   - No unnecessary external services

### 4. **Smart Resource Usage**
   - Only fetches latest versions of articles
   - Duplicate detection prevents redundant processing
   - Configurable article limits

### 5. **Pure Python Core**
   - No heavy frameworks
   - Under 500 lines of core logic
   - Easy to understand and modify

## 📁 Project Structure

```
NewsAgency/
├── main.py                 # Entry point - orchestrates the pipeline
├── config.py              # Configuration settings
├── agents/
│   ├── reporter.py        # Fetches raw news
│   ├── researcher.py      # Validates and cleans data
│   ├── director.py        # Selects top stories
│   ├── community.py       # Analyzes for context
│   ├── anchor.py          # Formats final output
│   └── co_anchor.py       # Co-hosting support
├── services/
│   ├── rss_fetcher.py     # RSS parsing utilities
│   └── whatsapp_sender.py # WhatsApp integration
└── utils/
    └── ollama_client.py   # Ollama API client
```

## 🔧 Advanced Usage

### Use Custom AI Models

```python
# In config.py
OLLAMA_MODEL = "mistral"  # Or llama2, neural-chat, etc.
```

### Filter by Keywords

Modify `rss_fetcher.py` to customize keyword filtering:

```python
keywords = ["ai", "machine learning", "blockchain"]
```

### Add New RSS Sources

Edit `rss_fetcher.py` and add URLs to the `urls` list.

### Disable WhatsApp

Comment out the WhatsApp sender in `main.py`:

```python
# send_whatsapp(final_script)
```

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| feedparser | Latest | Parse RSS feeds |
| requests | Latest | HTTP client for Ollama API |
| ollama | Local | AI text generation |

## ⚙️ Troubleshooting

### "Connection refused to Ollama"
- Ensure Ollama is running: `ollama serve`
- Check Ollama host in `config.py` (default: `http://localhost:11434`)

### "No articles found"
- Verify RSS feed URLs are accessible
- Check keyword filters aren't too restrictive
- Ensure feeds contain recent articles

### "WhatsApp not sending"
- Verify WhatsApp configuration in `config.py`
- Ensure API credentials are valid
- Check internet connection

## 🎓 Learning & Customization

NewsAgency is designed to be **easy to learn and modify**:

- Read [agents/director.py](agents/director.py) to understand agent structure
- Modify prompts in any agent file to change behavior
- Add new agents by following the established pattern
- Extend services to integrate new platforms

## 🤝 Contributing

Feel free to:
- Extend with new agent types
- Add support for more news platforms
- Integrate with Discord, Telegram, Email
- Improve news filtering algorithms
- Optimize Ollama performance

## 📝 License

This project is open source. Modify and use as needed.

## 🎬 Next Steps

1. **Install and run**: Get Ollama running and execute `python main.py`
2. **Customize**: Update `config.py` with your RSS feeds
3. **Extend**: Add new agents or integrate with platforms you use
4. **Deploy**: Run as a scheduled task or cron job for daily updates

---

**Built with lightweight, modular AI design** ⚡
