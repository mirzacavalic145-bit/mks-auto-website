#!/usr/bin/env python3
"""
MKS Auto URL-based Scraper
Takes a file with vehicle URLs and scrapes/downloads all images
"""
import sys
import os
import json
import re
import argparse

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

from scraper.sources.mks_auto import MKSAutoScraper
from scraper.main import update_data_js

def load_urls_from_file(filepath):
    """Load URLs from a text file."""
    urls = []
    try:
        with open(filepath, 'r') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue

                # Support one URL per line or multiple URLs separated by spaces/commas/semicolons
                parts = re.split(r'[\s,;|]+', line)
                for part in parts:
                    part = part.strip()
                    if part:
                        urls.append(part)
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found")
        return []
    except Exception as e:
        print(f"Error reading file '{filepath}': {e}")
        return []

    return urls

def main():
    parser = argparse.ArgumentParser(description='Scrape MKS Auto vehicles from URL list')
    parser.add_argument('url_file', help='Text file containing vehicle URLs (one per line)')
    parser.add_argument('--no-download', action='store_true', help='Skip image downloads')
    parser.add_argument('--no-update', action='store_true', help='Skip data.js updates')

    args = parser.parse_args()

    print("MKS Auto URL-based Scraper")
    print("=" * 40)

    # Load URLs
    urls = load_urls_from_file(args.url_file)
    if not urls:
        print("No URLs found in file. Exiting.")
        return

    print(f"Found {len(urls)} URLs to process")

    # Initialize scraper
    scraper = MKSAutoScraper()

    # Scrape all vehicles
    scraped_data = []
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Scraping: {url}")
        vehicle_data = scraper.scrape_vehicle_data(url)
        if vehicle_data:
            scraped_data.append(vehicle_data)
            print(f"  ✓ Found {len(vehicle_data.get('images', []))} images")
            print(f"  ✓ Title: {vehicle_data.get('title', 'Unknown')}")
        else:
            print(f"  ✗ Failed to scrape {url}")

    if not scraped_data:
        print("No vehicles successfully scraped. Exiting.")
        return

    print(f"\nSuccessfully scraped {len(scraped_data)} vehicles")

    # Save scraped data
    with open('scraped_data.json', 'w') as f:
        json.dump(scraped_data, f, indent=2)
    print("Saved scraped data to scraped_data.json")

    # Update data.js if not disabled
    if not args.no_update:
        data_js_path = os.path.join(os.path.dirname(__file__), '..', 'data.js')
        if os.path.exists(data_js_path):
            print("Updating data.js...")
            update_data_js(scraped_data, data_js_path)
        else:
            print(f"Warning: data.js not found at {data_js_path}")

    print("\nScraping complete!")
    print(f"Processed {len(scraped_data)} vehicles")
    print("Check your Inventory/ folders for downloaded images")

if __name__ == "__main__":
    main()