# scraper/sources/mks_auto.py
"""
MKS Auto Sales — scrapes vehicle data and images from DealerCenter website.
Method: HTML scraping of inventory pages and individual vehicle pages
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, quote
import re
import os
from datetime import datetime, timezone
import json
import time
import random

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate, br',
    'DNT': '1',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Cache-Control': 'max-age=0',
}

class MKSAutoScraper:
    def __init__(self):
        self.base_url = "https://www.mksautosale.com"
        self.inventory_base = f"{self.base_url}/inventory/"
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        # Add some realistic browser-like behavior
        self.session.headers.update({
            'Referer': self.base_url,
        })

    def _make_request(self, url, max_retries=3):
        """Make a request with retry logic and delays"""
        for attempt in range(max_retries):
            try:
                # Add random delay between requests (1-3 seconds)
                if attempt > 0:
                    time.sleep(random.uniform(1, 3))

                response = self.session.get(url, timeout=30)
                response.raise_for_status()
                return response
            except requests.exceptions.RequestException as e:
                print(f"Attempt {attempt + 1} failed for {url}: {e}")
                if attempt == max_retries - 1:
                    raise e

        return None

    def get_inventory_pages(self):
        """Get all inventory page URLs (they're paginated)"""
        pages = []
        try:
            response = self._make_request(self.inventory_base)
            soup = BeautifulSoup(response.content, 'html.parser')

            # Find pagination links
            pagination = soup.find('div', class_='pagination')
            if pagination:
                page_links = pagination.find_all('a', href=re.compile(r'page_no=\d+'))
                for link in page_links:
                    page_url = urljoin(self.base_url, link['href'])
                    if page_url not in pages:
                        pages.append(page_url)

            # If no pagination found, assume at least page 1
            if not pages:
                pages = [self.inventory_base]

        except Exception as e:
            print(f"Error getting inventory pages: {e}")
            # Fallback to manual page discovery
            pages = [
                self.inventory_base,
                f"{self.inventory_base}?page_no=2",
                f"{self.inventory_base}?page_no=3"
            ]

        return pages

    def get_vehicle_urls_from_page(self, page_url):
        """Extract all vehicle detail URLs from an inventory page"""
        vehicle_urls = []

        try:
            response = self._make_request(page_url)
            soup = BeautifulSoup(response.content, 'html.parser')

            # Find all vehicle links - they typically have patterns like /inventory/make/model/stock
            vehicle_links = soup.find_all('a', href=re.compile(r'/inventory/[^/]+/[^/]+/[^/]+/?$'))

            for link in vehicle_links:
                full_url = urljoin(self.base_url, link['href'])
                if full_url not in vehicle_urls:
                    vehicle_urls.append(full_url)

        except Exception as e:
            print(f"Error scraping page {page_url}: {e}")

        return vehicle_urls

    def scrape_vehicle_data(self, vehicle_url):
        """Scrape all data for a single vehicle"""
        try:
            response = self._make_request(vehicle_url)
            soup = BeautifulSoup(response.content, 'html.parser')

            # Extract basic info from URL
            url_parts = vehicle_url.rstrip('/').split('/')
            stock_number = url_parts[-1] if len(url_parts) > 0 else ""

            # Extract vehicle title
            title_elem = soup.find('h1') or soup.find('title')
            title = title_elem.get_text().strip() if title_elem else ""

            # Parse title to extract year, make, model
            year_match = re.search(r'\b(19|20)\d{2}\b', title)
            year = int(year_match.group()) if year_match else None

            # Extract price
            price_elem = soup.find('span', class_=re.compile(r'price|amount'))
            if not price_elem:
                price_elem = soup.find(string=re.compile(r'\$[\d,]+'))
            price = None
            if price_elem:
                price_text = price_elem.get_text() if hasattr(price_elem, 'get_text') else str(price_elem)
                price_match = re.search(r'\$([\d,]+)', price_text)
                if price_match:
                    price = int(price_match.group(1).replace(',', ''))

            # Extract mileage
            miles_elem = soup.find(string=re.compile(r'\d+.*(?:mile|mi)'))
            miles = None
            if miles_elem:
                miles_match = re.search(r'(\d+(?:,\d{3})*)', miles_elem)
                if miles_match:
                    miles = int(miles_match.group(1).replace(',', ''))

            # Extract VIN
            vin_elem = soup.find(string=re.compile(r'VIN|Vin'))
            vin = ""
            if vin_elem:
                vin_match = re.search(r'[A-HJ-NPR-Z0-9]{17}', vin_elem.parent.get_text())
                if vin_match:
                    vin = vin_match.group()

            # Extract images
            images = self.extract_images(soup)

            # Extract specs
            specs = self.extract_specs(soup)

            vehicle_data = {
                'url': vehicle_url,
                'stock_number': stock_number,
                'title': title,
                'year': year,
                'price': price,
                'miles': miles,
                'vin': vin,
                'images': images,
                'specs': specs,
                'scraped_at': datetime.now(timezone.utc).isoformat()
            }

            return vehicle_data

        except Exception as e:
            print(f"Error scraping vehicle {vehicle_url}: {e}")
            return None

    def extract_images(self, soup):
        """Extract all image URLs from the vehicle page"""
        images = []

        # Find all img tags with dealercenter.net URLs
        img_tags = soup.find_all('img', src=re.compile(r'imagescf\.dealercenter\.net'))

        for img in img_tags:
            src = img.get('src')
            if src:
                # Convert to high-res version (640x480)
                high_res_url = re.sub(r'/320/240/', '/640/480/', src)
                if high_res_url not in images:
                    images.append(high_res_url)

        return images

    def extract_specs(self, soup):
        """Extract vehicle specifications"""
        specs = {}

        # Common spec patterns
        spec_patterns = {
            'engine': re.compile(r'engine|motor', re.I),
            'transmission': re.compile(r'transmission|trans', re.I),
            'drivetrain': re.compile(r'drivetrain|drive|awd|rwd|fwd|4wd', re.I),
            'mpg': re.compile(r'mpg|fuel.*economy', re.I),
            'color': re.compile(r'exterior.*color|color.*exterior', re.I),
            'interior': re.compile(r'interior.*color|color.*interior', re.I),
            'fuel': re.compile(r'fuel.*type|gasoline|diesel', re.I),
            'body': re.compile(r'body.*style|convertible|coupe|sedan|suv|truck', re.I)
        }

        # Look for spec sections
        spec_sections = soup.find_all(['div', 'dl', 'ul'], class_=re.compile(r'spec|detail|info'))

        for section in spec_sections:
            text = section.get_text().lower()

            for spec_name, pattern in spec_patterns.items():
                if pattern.search(text) and spec_name not in specs:
                    # Extract the value (this is simplified - could be improved)
                    specs[spec_name] = section.get_text().strip()

        return specs

    def scrape_all_vehicles(self):
        """Main method to scrape all vehicles from the inventory"""
        print("Starting MKS Auto inventory scrape...")

        # Get all inventory pages
        inventory_pages = self.get_inventory_pages()
        print(f"Found {len(inventory_pages)} inventory pages")

        all_vehicle_urls = []
        for page_url in inventory_pages:
            print(f"Scraping vehicle URLs from {page_url}")
            vehicle_urls = self.get_vehicle_urls_from_page(page_url)
            all_vehicle_urls.extend(vehicle_urls)
            print(f"Found {len(vehicle_urls)} vehicles on this page")

        print(f"Total vehicles found: {len(all_vehicle_urls)}")

        # Scrape each vehicle
        vehicles_data = []
        for i, url in enumerate(all_vehicle_urls):
            print(f"Scraping vehicle {i+1}/{len(all_vehicle_urls)}: {url}")
            vehicle_data = self.scrape_vehicle_data(url)
            if vehicle_data:
                vehicles_data.append(vehicle_data)

        print(f"Successfully scraped {len(vehicles_data)} vehicles")
        return vehicles_data

if __name__ == "__main__":
    scraper = MKSAutoScraper()
    data = scraper.scrape_all_vehicles()

    # Save to JSON for inspection
    with open('mks_vehicles_raw.json', 'w') as f:
        json.dump(data, f, indent=2)

    print("Data saved to mks_vehicles_raw.json")