import os
import requests
from bs4 import BeautifulSoup
from openai import OpenAI

# Set up OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Bing Web Search API setup
BING_API_KEY = os.getenv("BING_API_KEY")
BING_SEARCH_URL = "https://api.bing.microsoft.com/v7.0/search"

def bing_search(query, count=3):
    headers = {"Ocp-Apim-Subscription-Key": BING_API_KEY}
    params = {"q": query, "count": count}
    response = requests.get(BING_SEARCH_URL, headers=headers, params=params)
    results = response.json().get("webPages", {}).get("value", [])
    return [item["url"] for item in results]

def extract_text(url):
    try:
        html = requests.get(url).text
        soup = BeautifulSoup(html, "html.parser")
        return " ".join([p.get_text() for p in soup.find_all("p")])
    except:
        return ""

def summarize_text(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Summarize the text concisely with bullet points."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    query = input("Enter a research topic: ")
    urls = bing_search(query)
    all_text = ""
    for url in urls:
        print(f"Fetching: {url}")
        all_text += extract_text(url)[:2000]  # Limit tokens
    summary = summarize_text(all_text)
    print("\nSummary:\n", summary)
