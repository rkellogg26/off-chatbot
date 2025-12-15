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

        # Try multiple search approaches
        results = []

        # Approach 1: Use KFF's site search
        search_url = f"{self.BASE_URL}/?s={quote_plus(query)}"

        try:
            response = self.session.get(search_url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')

            # Find search result articles - try multiple selectors
            articles = soup.find_all('article', limit=max_results * 2)

            # Also try finding links in search results
            if not articles:
                # Look for result containers
                search_results = soup.find_all(['div', 'li'], class_=lambda x: x and ('result' in x.lower() or 'post' in x.lower()))
                articles = search_results[:max_results * 2]

            for article in articles:
                # Try to extract title and link
                title_elem = article.find(['h2', 'h3', 'h4', 'a'])
                link_elem = None

                if title_elem:
                    if title_elem.name == 'a':
                        link_elem = title_elem
                    else:
                        link_elem = title_elem.find('a')

                if link_elem and link_elem.get('href'):
                    title = link_elem.get_text(strip=True)
                    url = urljoin(self.BASE_URL, link_elem['href'])

                    # Skip if not a kff.org URL
                    if 'kff.org' not in url:
                        continue

                    # Try to get snippet/excerpt
                    snippet_elem = article.find(['p', 'div'], class_=lambda x: x and ('excerpt' in x.lower() or 'summary' in x.lower()))
                    if not snippet_elem:
                        snippet_elem = article.find('p')
                    snippet = snippet_elem.get_text(strip=True) if snippet_elem else ""

                    results.append({
                        'title': title,
                        'url': url,
                        'snippet': snippet
                    })

                    if len(results) >= max_results:
                        break

        except requests.RequestException as e:
            print(f"Error searching KFF.org: {e}")

        # Approach 2: If no results, try using Google search for site:kff.org
        if len(results) < max_results:
            google_results = self._google_search(query, max_results - len(results))
            results.extend(google_results)

        return results[:max_results]

    def _google_search(self, query: str, max_results: int) -> List[Dict[str, str]]:
        """
        Use Google to search for KFF.org content.

        Args:
            query: Search query
            max_results: Maximum results to return

        Returns:
            List of search results
        """
        results = []
        try:
            # Use Google search with site: operator
            search_query = f"site:kff.org {query}"
            google_url = f"https://www.google.com/search?q={quote_plus(search_query)}"

            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }

            self._rate_limit()
            response = requests.get(google_url, headers=headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')

            # Find Google search results
            search_divs = soup.find_all('div', class_='g')

            for div in search_divs[:max_results]:
                link = div.find('a')
                if link and link.get('href'):
                    url = link['href']
                    if 'kff.org' in url and url.startswith('http'):
                        title_elem = div.find('h3')
                        title = title_elem.get_text(strip=True) if title_elem else url

                        snippet_elem = div.find('div', class_=lambda x: x and 'VwiC3b' in str(x))
                        snippet = snippet_elem.get_text(strip=True) if snippet_elem else ""

                        results.append({
                            'title': title,
                            'url': url,
                            'snippet': snippet
                        })
        except Exception as e:
            print(f"Google search fallback failed: {e}")

        return results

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

            # Extract main content - try multiple approaches
            content = ""

            # Approach 1: Look for article tag
            content_elem = soup.find('article')
            if not content_elem:
                # Approach 2: Look for main content div
                content_elem = soup.find('div', class_=lambda x: x and ('content' in x.lower() or 'entry' in x.lower()))
            if not content_elem:
                # Approach 3: Look for main tag
                content_elem = soup.find('main')

            if content_elem:
                # Get all paragraphs from the content
                paragraphs = content_elem.find_all('p')
                content = '\n\n'.join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])

                # Also extract text from divs if it's a data tracker/dashboard
                if len(content) < 200:  # Not much paragraph content, might be a dashboard
                    # Get all text content
                    all_text_elements = content_elem.find_all(['p', 'li', 'div', 'span'], string=True)
                    all_text = []
                    for elem in all_text_elements:
                        text = elem.get_text(strip=True)
                        if text and len(text) > 20:  # Skip very short snippets
                            all_text.append(text)
                    if all_text:
                        content = '\n\n'.join(all_text[:100])  # Limit to avoid huge dumps

            # If still no content, try getting all visible text
            if not content:
                # Remove script and style elements
                for script in soup(['script', 'style', 'nav', 'header', 'footer']):
                    script.decompose()

                # Get text
                text = soup.get_text()
                lines = (line.strip() for line in text.splitlines())
                chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
                content = '\n\n'.join(chunk for chunk in chunks if chunk)[:5000]  # Limit size

            return {
                'title': title,
                'url': url,
                'content': content,
                'date': date
            }

        except requests.RequestException as e:
            print(f"Error fetching article from {url}: {e}")
            return None
