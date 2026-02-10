import requests
from bs4 import BeautifulSoup
import os

class JobFetcher:
    def __init__(self):
        self.headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

    def fetch_from_url(self, url):
        """Scrapes a specific job URL."""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")
            
            # Professional tip: Use generic selectors or check common job board tags
            title = soup.find("h1").text.strip() if soup.find("h1") else "Job Position"
            description = soup.get_text(separator=' ', strip=True)
            
            return {"title": title, "description": description[:2000]} # Trim for LLM context
        except Exception as e:
            return {"error": f"Scraping failed: {str(e)}"}

    def search_adzuna(self, keyword, location="remote"):
        """Uses free API to find job listings."""
        app_id = os.getenv("ADZUNA_APP_ID")
        app_key = os.getenv("ADZUNA_APP_KEY")
        url = f"https://api.adzuna.com/v1/api/jobs/gb/search/1?app_id={app_id}&app_key={app_key}&what={keyword}&where={location}"
        
        response = requests.get(url)
        return response.json().get("results", [])