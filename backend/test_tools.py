from app.tools import search_web, scrape_website, save_file

print("--- TESTING TOOLS ---")

# 1. Test Search
print("\n1. Testing Search...")
results = search_web("Llama 3.2 release date")
print(f"Result snippet: {results[:100]}...")

# 2. Test Scrape (Use a known safe URL, like python.org)
print("\n2. Testing Scraper...")
content = scrape_website("https://www.python.org")
print(f"Scraped content: {content[:100]}...")

# 3. Test Save
print("\n3. Testing File Save...")
save_file("test_report.txt", "This is a test from your AI Agent.")
print("Check your 'backend/results' folder!")