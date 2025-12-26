"""
Main module extractor script.
Combines crawler and AI agent to extract modules from documentation.
"""

import argparse
import json
import logging
from typing import List, Dict
from crawler import DocumentationCrawler
from ai_agent import ModuleExtractionAgent

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ModuleExtractor:
    """Main class that orchestrates crawling and extraction."""
    
    def __init__(self, ai_provider: str = "openai", max_pages: int = 100):
        """
        Initialize the module extractor.
        
        Args:
            ai_provider: "openai" or "anthropic"
            max_pages: Maximum pages to crawl
        """
        self.ai_provider = ai_provider
        self.max_pages = max_pages
        self.agent = ModuleExtractionAgent(provider=ai_provider)
    
    def extract_from_urls(self, urls: List[str]) -> List[Dict]:
        """
        Extract modules from one or more documentation URLs.
        
        Args:
            urls: List of documentation URLs
            
        Returns:
            List of module dictionaries
        """
        all_content = []
        
        # Crawl each URL
        for url in urls:
            logger.info(f"Processing URL: {url}")
            crawler = DocumentationCrawler(url, max_pages=self.max_pages)
            pages = crawler.crawl()
            
            # Combine content from all pages
            content = crawler.get_all_content()
            all_content.append(content)
        
        # Combine all content
        combined_content = "\n\n".join(all_content)
        
        # Extract modules using AI
        logger.info("Extracting modules using AI...")
        modules = self.agent.extract_modules(combined_content)
        
        # Deduplicate
        modules = self.agent.deduplicate_modules(modules)
        
        return modules
    
    def save_output(self, modules: List[Dict], output_file: str = "output.json"):
        """Save extracted modules to JSON file."""
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(modules, f, indent=2, ensure_ascii=False)
        logger.info(f"Output saved to {output_file}")


def main():
    """Command-line interface."""
    parser = argparse.ArgumentParser(description='Extract modules from documentation websites')
    parser.add_argument('--urls', nargs='+', required=True, help='One or more documentation URLs')
    parser.add_argument('--output', default='output.json', help='Output JSON file path')
    parser.add_argument('--provider', choices=['openai', 'anthropic'], default='openai', help='AI provider to use')
    parser.add_argument('--max-pages', type=int, default=100, help='Maximum pages to crawl per URL')
    
    args = parser.parse_args()
    
    try:
        extractor = ModuleExtractor(ai_provider=args.provider, max_pages=args.max_pages)
        modules = extractor.extract_from_urls(args.urls)
        
        if modules:
            extractor.save_output(modules, args.output)
            print(f"\nSuccessfully extracted {len(modules)} modules")
            print(f"Output saved to {args.output}")
        else:
            print("No modules extracted. Please check the URLs and try again.")
    
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())

