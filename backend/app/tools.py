import os
import requests
from bs4 import BeautifulSoup
from langchain_community.tools import DuckDuckGoSearchRun

# 1. The Search Tool
def search_web(query: str):
    """
    Searches the web for the given query and returns snippets.
    """
    print(f"   🔎 SEARCHING: {query}...")
    search = DuckDuckGoSearchRun()
    try:
        # We limit to top 3 results to keep context small for the local model
        results = search.run(query)
        return results
    except Exception as e:
        return f"Error performing search: {str(e)}"

# 2. The Scraper Tool
def scrape_website(url: str):
    """
    Visits a URL and extracts the main text content.
    """
    print(f"   👀 SCRAPING: {url}...")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove junk (scripts, styles, nav)
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
            
        text = soup.get_text(separator=' ', strip=True)
        
        # Return only the first 2000 characters to save context window
        return text[:2000] + "..."
    except Exception as e:
        return f"Error reading {url}: {str(e)}"

# 3. The File Saver Tool
def save_file(filename: str, content: str):
    """
    Saves the content to a file in the current directory.
    """
    print(f"   💾 SAVING FILE: {filename}...")
    try:
        # Save to a specific 'results' folder to keep things clean
        os.makedirs("results", exist_ok=True)
        filepath = os.path.join("results", filename)
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return f"File saved successfully to {filepath}"
    except Exception as e:
        return f"Error saving file: {str(e)}"