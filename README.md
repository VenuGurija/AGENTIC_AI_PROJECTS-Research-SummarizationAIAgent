# Research & Summarization AI Agent

A Python agent that:
- Searches the web using Bing Search API.
- Scrapes article text.
- Summarizes the content using OpenAI's GPT models.

## Setup
```bash
pip install openai requests beautifulsoup4
export OPENAI_API_KEY="your_openai_api_key"
export BING_API_KEY="your_bing_api_key"
python research_agent.py
