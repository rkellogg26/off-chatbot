"""
KFF.org content searcher and fetcher.
Handles searching and retrieving content from KFF.org.
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
from urllib.parse import urljoin, quote_plus
import time


class KFFSearcher:
    """Searches and retrieves content from KFF.org"""

    BASE_URL = "https://www.kff.org"
    SEARCH_URL = f"{BASE_URL}/"

    def __init__(self, rate_limit_delay: float = 1.0):
        """
        Initialize the KFF searcher.

        Args:
            rate_limit_delay: Delay in seconds between requests to be respectful
        """
        self.rate_limit_delay = rate_limit_delay
        self.last_request_time = 0
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'KFF-Chatbot/1.0 (Educational Project)'
        })

    def _rate_limit(self):
        """Ensure we don't make requests too quickly"""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.rate_limit_delay:
            time.sleep(self.rate_limit_delay - elapsed)
        self.last_request_time = time.time()

    def search(self, query: str, max_results: int = 5) -> List[Dict[str, str]]:
        """
        Search KFF.org for articles related to the query.

        Args:
            query: Search query string
            max_results: Maximum number of results to return

        Returns:
            List of dictionaries with 'title', 'url', and 'snippet' keys
        """
        self._rate_limit()

        # KFF.org uses a search parameter 's' for queries
        search_url = f"{self.BASE_URL}/?s={quote_plus(query)}"

        try:
            response = self.session.get(search_url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')
            results = []

            # Find search result articles
            # KFF.org structure may vary, this is a general approach
            articles = soup.find_all('article', limit=max_results)

            for article in articles:
                # Try to extract title and link
                title_elem = article.find(['h2', 'h3', 'h4'])
                link_elem = title_elem.find('a') if title_elem else None

                if link_elem and link_elem.get('href'):
                    title = link_elem.get_text(strip=True)
                    url = urljoin(self.BASE_URL, link_elem['href'])

                    # Try to get snippet/excerpt
                    snippet_elem = article.find(['p', 'div'], class_=lambda x: x and ('excerpt' in x.lower() or 'summary' in x.lower()))
                    snippet = snippet_elem.get_text(strip=True) if snippet_elem else ""

                    results.append({
                        'title': title,
                        'url': url,
                        'snippet': snippet
                    })

            return results

        except requests.RequestException as e:
            print(f"Error searching KFF.org: {e}")
            return []

    def fetch_article_content(self, url: str) -> Optional[Dict[str, str]]:
        """
        Fetch the full content of a KFF.org article.

        Args:
            url: URL of the article to fetch

        Returns:
            Dictionary with 'title', 'url', 'content', and 'date' keys, or None if failed
        """
        self._rate_limit()

        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')

            # Extract title
            title_elem = soup.find('h1')
            title = title_elem.get_text(strip=True) if title_elem else "Unknown Title"

            # Extract publication date
            date_elem = soup.find('time') or soup.find(class_=lambda x: x and 'date' in x.lower())
            date = date_elem.get_text(strip=True) if date_elem else "Unknown Date"

            # Extract main content
            # KFF articles are typically in article tags or main content divs
            content_elem = soup.find('article') or soup.find('div', class_=lambda x: x and ('content' in x.lower() or 'entry' in x.lower()))

            if content_elem:
                # Get all paragraphs from the content
                paragraphs = content_elem.find_all('p')
                content = '\n\n'.join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])
            else:
                content = ""

            return {
                'title': title,
                'url': url,
                'content': content,
                'date': date
            }

        except requests.RequestException as e:
            print(f"Error fetching article from {url}: {e}")
            return None
