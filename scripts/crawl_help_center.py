#!/usr/bin/env python
"""
Crawler for PlanFix help center.

This script crawls the PlanFix help center and extracts useful information
about semantics, REST API, and system concepts.

Usage:
    python scripts/crawl_help_center.py

Output:
    - planfix_help_data.json: Full parsed data (100+ pages)
    - planfix_help_summary.txt: Summary with top relevant pages
"""

import json
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

# Add path to planfix module
sys.path.insert(0, str(Path(__file__).parent.parent))


class PlanFixHelpCrawler:
    """
    Crawler for PlanFix help center.

    Crawls the PlanFix help center (https://planfix.com/help/) to extract
    information about PlanFix semantics, REST API, and system concepts.
    """

    BASE_URL = "https://planfix.com/help/"
    START_URL = "https://planfix.com/help/Planfix"

    def __init__(self):
        """Initialize crawler."""
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                )
            }
        )
        self.visited_urls = set()
        self.pages_data = []

        # Keywords for relevance detection (mixed English/Russian for better coverage)
        self.relevant_keywords = [
            "api",
            "rest",
            "интеграция",
            "данные",
            "структура",
            "семантика",
            "data tag",
            "аналитика",
            "справочник",
            "directory",
            "custom field",
            "кастомное поле",
            "задача",
            "task",
            "комментарий",
            "comment",
            "проект",
            "project",
            "контакт",
            "contact",
            "пользователь",
            "user",
        ]

    def is_relevant_page(self, url: str, content: str) -> bool:
        """
        Check if page is relevant for research.

        A page is considered relevant if it contains at least 2 relevant keywords
        in the URL or content.

        Args:
            url: Page URL
            content: Page content (text)

        Returns:
            True if page is relevant, False otherwise
        """
        url_lower = url.lower()
        content_lower = content.lower()

        # Check URL for keywords
        for keyword in self.relevant_keywords:
            if keyword in url_lower:
                return True

        # Check content for keywords (need at least 2 matches)
        relevant_count = sum(
            1 for keyword in self.relevant_keywords if keyword in content_lower
        )
        return relevant_count >= 2

    def extract_links(self, soup: BeautifulSoup, base_url: str) -> list[str]:
        """
        Extract all links from page.

        Args:
            soup: BeautifulSoup object
            base_url: Base URL for resolving relative links

        Returns:
            List of absolute URLs (only help center URLs)
        """
        links = []
        for link in soup.find_all("a", href=True):
            href = link["href"]
            # Resolve relative URLs
            absolute_url = urljoin(base_url, href)
            # Only include help center URLs
            if "planfix.com/help/" in absolute_url:
                # Remove anchors and parameters for cleaner URLs
                parsed = urlparse(absolute_url)
                clean_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
                links.append(clean_url)
        return list(set(links))  # Remove duplicates

    def extract_text_content(self, soup: BeautifulSoup) -> dict:
        """
        Extract text content from page.

        Extracts:
        - Full text content
        - Headings (h1-h6)
        - Code blocks
        - Lists (ul, ol)

        Args:
            soup: BeautifulSoup object

        Returns:
            Dictionary with extracted content:
            {
                "text": str,
                "headings": list[dict],
                "code_blocks": list[str],
                "lists": list[list[str]]
            }
        """
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()

        # Get main content area
        main_content = (
            soup.find("div", {"id": "content"})
            or soup.find("main")
            or soup.find("body")
        )

        if not main_content:
            return {"text": "", "headings": [], "code_blocks": [], "lists": []}

        # Extract headings with their levels
        headings = []
        for heading in main_content.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
            headings.append(
                {"level": heading.name, "text": heading.get_text(strip=True)}
            )

        # Extract full text
        text = main_content.get_text(separator="\n", strip=True)

        # Extract code blocks
        code_blocks = []
        for code in main_content.find_all(["code", "pre"]):
            code_text = code.get_text(strip=True)
            if code_text:
                code_blocks.append(code_text)

        # Extract lists
        lists = []
        for ul in main_content.find_all(["ul", "ol"]):
            items = [li.get_text(strip=True) for li in ul.find_all("li")]
            if items:
                lists.append(items)

        return {
            "text": text,
            "headings": headings,
            "code_blocks": code_blocks,
            "lists": lists,
        }

    def parse_page(self, url: str) -> dict | None:
        """
        Parse a single page.

        Args:
            url: Page URL to parse

        Returns:
            Dictionary with page data or None if:
            - Page already visited
            - Page is not relevant
            - Error occurred during parsing
        """
        if url in self.visited_urls:
            return None

        self.visited_urls.add(url)

        try:
            print(f"  Parsing: {url}")
            response = self.session.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, "html.parser")

            # Extract content
            content = self.extract_text_content(soup)

            # Extract links
            links = self.extract_links(soup, url)

            # Check if relevant
            full_text = content["text"]
            if not self.is_relevant_page(url, full_text):
                print("    [SKIP] Not relevant")
                return None

            # Calculate relevance score
            relevance_score = sum(
                1 for keyword in self.relevant_keywords if keyword in full_text.lower()
            )

            page_data = {
                "url": url,
                "title": soup.title.string if soup.title else "",
                "content": content,
                "links": links,
                "relevance_score": relevance_score,
            }

            print(f"    [OK] Relevance score: {page_data['relevance_score']}")
            return page_data

        except Exception as e:
            print(f"    [ERROR] {e}")
            return None

    def crawl(self, start_url: str, max_pages: int = 100) -> None:
        """
        Crawl help center starting from start_url.

        Uses breadth-first search to discover and parse pages.
        Limits queue size to prevent memory issues.

        Args:
            start_url: Starting URL for crawling
            max_pages: Maximum number of pages to crawl
        """
        print("=" * 80)
        print("  PLANFIX HELP CENTER CRAWLER")
        print("=" * 80 + "\n")

        print(f"Starting from: {start_url}")
        print(f"Max pages: {max_pages}\n")

        # Start with initial URL
        urls_to_visit = [start_url]
        pages_parsed = 0

        while urls_to_visit and pages_parsed < max_pages:
            url = urls_to_visit.pop(0)

            page_data = self.parse_page(url)
            if page_data:
                self.pages_data.append(page_data)
                pages_parsed += 1

                # Add new links to queue (only help center URLs)
                for link in page_data["links"]:
                    if (
                        link not in self.visited_urls
                        and link not in urls_to_visit
                        and "planfix.com/help/" in link
                    ):
                        urls_to_visit.append(link)

            # Limit queue size to prevent memory issues
            if len(urls_to_visit) > 50:
                urls_to_visit = urls_to_visit[:50]

        print(f"\n\nParsed {len(self.pages_data)} relevant pages")

    def save_results(self, output_file: str = "planfix_help_data.json") -> None:
        """
        Save parsed data to JSON file.

        Args:
            output_file: Output file name (saved in script directory)
        """
        output_path = Path(__file__).parent.parent / output_file

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(self.pages_data, f, ensure_ascii=False, indent=2)

        print(f"\nSaved results to: {output_path}")

    def generate_summary(self) -> str:
        """
        Generate summary of parsed data.

        Returns:
            Summary text with top 20 most relevant pages
        """
        if not self.pages_data:
            return "No data parsed"

        # Sort by relevance score
        sorted_pages = sorted(
            self.pages_data, key=lambda x: x["relevance_score"], reverse=True
        )

        summary = []
        summary.append("=" * 80)
        summary.append("  PLANFIX HELP CENTER - SUMMARY")
        summary.append("=" * 80)
        summary.append(f"\nTotal pages parsed: {len(self.pages_data)}")
        summary.append("\nTop relevant pages:\n")

        for i, page in enumerate(sorted_pages[:20], 1):
            summary.append(f"{i}. [{page['relevance_score']}] {page['title']}")
            summary.append(f"   {page['url']}")
            summary.append("")

        return "\n".join(summary)


def main() -> None:
    """Main function."""
    crawler = PlanFixHelpCrawler()

    # Crawl help center
    crawler.crawl(crawler.START_URL, max_pages=100)

    # Save results
    crawler.save_results("planfix_help_data.json")

    # Generate and print summary
    summary = crawler.generate_summary()
    print("\n" + summary)

    # Save summary
    summary_path = Path(__file__).parent.parent / "planfix_help_summary.txt"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f"\nSummary saved to: {summary_path}")


if __name__ == "__main__":
    main()
