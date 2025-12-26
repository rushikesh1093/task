"""
Web crawler for documentation sites.
Handles URL validation, content extraction, and recursive crawling.
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
import logging
from typing import Set, List, Dict
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocumentationCrawler:
    """Crawls documentation websites and extracts content."""
    
    def __init__(self, base_url: str, max_pages: int = 100, delay: float = 1.0):
        """
        Initialize the crawler.
        
        Args:
            base_url: Starting URL for crawling
            max_pages: Maximum number of pages to crawl
            delay: Delay between requests in seconds
        """
        self.base_url = base_url
        self.parsed_base = urlparse(base_url)
        self.max_pages = max_pages
        self.delay = delay
        self.visited_urls: Set[str] = set()
        self.pages_content: List[Dict] = []
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def is_valid_url(self, url: str) -> bool:
        """Check if URL is valid and belongs to the same domain."""
        try:
            parsed = urlparse(url)
            # Check if same domain or subdomain
            base_domain = '.'.join(self.parsed_base.netloc.split('.')[-2:])
            url_domain = '.'.join(parsed.netloc.split('.')[-2:])
            return base_domain == url_domain and parsed.scheme in ['http', 'https']
        except Exception:
            return False
    
    def should_crawl(self, url: str) -> bool:
        """Determine if a URL should be crawled."""
        if url in self.visited_urls:
            return False
        
        if not self.is_valid_url(url):
            return False
        
        # Skip non-HTML content
        parsed = urlparse(url)
        path = parsed.path.lower()
        skip_extensions = ['.pdf', '.jpg', '.png', '.gif', '.zip', '.exe', '.css', '.js']
        if any(path.endswith(ext) for ext in skip_extensions):
            return False
        
        # Skip common non-content paths
        skip_patterns = ['/login', '/signup', '/logout', '/api/', '/search?']
        if any(pattern in path for pattern in skip_patterns):
            return False
        
        return True
    
    def extract_content(self, soup: BeautifulSoup) -> Dict[str, str]:
        """
        Extract meaningful content from a page.
        Removes headers, footers, navigation, and other non-content elements.
        """
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "header", "footer", "aside"]):
            script.decompose()
        
        # Try to find main content area
        main_content = soup.find('main') or soup.find('article') or soup.find('div', class_=re.compile(r'content|main|body', re.I))
        
        if main_content:
            content = main_content
        else:
            content = soup.find('body') or soup
        
        # Extract text content
        text = content.get_text(separator='\n', strip=True)
        
        # Extract headings for structure
        headings = []
        for heading in content.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            headings.append({
                'level': heading.name,
                'text': heading.get_text(strip=True)
            })
        
        # Extract links for further crawling
        links = []
        for link in content.find_all('a', href=True):
            href = link['href']
            absolute_url = urljoin(self.base_url, href)
            if self.should_crawl(absolute_url):
                links.append(absolute_url)
        
        # Extract lists and tables
        lists_content = []
        for ul in content.find_all(['ul', 'ol']):
            items = [li.get_text(strip=True) for li in ul.find_all('li')]
            if items:
                lists_content.append('\n'.join(items))
        
        return {
            'text': text,
            'headings': headings,
            'links': links,
            'lists': lists_content,
            'html': str(content)
        }
    
    def crawl_page(self, url: str) -> Dict:
        """Crawl a single page and extract content."""
        try:
            logger.info(f"Crawling: {url}")
            response = self.session.get(url, timeout=10, allow_redirects=True)
            response.raise_for_status()
            
            # Check if content is HTML
            content_type = response.headers.get('Content-Type', '').lower()
            if 'text/html' not in content_type:
                logger.warning(f"Skipping non-HTML content: {url}")
                return None
            
            soup = BeautifulSoup(response.content, 'lxml')
            content = self.extract_content(soup)
            
            page_data = {
                'url': url,
                'title': soup.title.string if soup.title else '',
                'content': content
            }
            
            self.visited_urls.add(url)
            self.pages_content.append(page_data)
            
            # Return links for further crawling
            return {
                'page': page_data,
                'links': content.get('links', [])
            }
        
        except requests.RequestException as e:
            logger.error(f"Error crawling {url}: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error crawling {url}: {e}")
            return None
    
    def crawl(self) -> List[Dict]:
        """
        Main crawling method.
        Recursively crawls documentation pages starting from base_url.
        """
        urls_to_visit = [self.base_url]
        
        while urls_to_visit and len(self.visited_urls) < self.max_pages:
            current_url = urls_to_visit.pop(0)
            
            if not self.should_crawl(current_url):
                continue
            
            result = self.crawl_page(current_url)
            
            if result:
                # Add new links to queue
                for link in result['links']:
                    if link not in self.visited_urls and link not in urls_to_visit:
                        urls_to_visit.append(link)
            
            # Respect rate limiting
            time.sleep(self.delay)
        
        logger.info(f"Crawled {len(self.pages_content)} pages")
        return self.pages_content
    
    def get_all_content(self) -> str:
        """Get all crawled content as a single text string."""
        all_text = []
        for page in self.pages_content:
            all_text.append(f"URL: {page['url']}")
            all_text.append(f"Title: {page['title']}")
            all_text.append(page['content']['text'])
            all_text.append("\n" + "="*80 + "\n")
        return "\n".join(all_text)

