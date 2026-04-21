#!/usr/bin/env python3
from scraper.sources.mks_auto import MKSAutoScraper

s = MKSAutoScraper()
data = s.scrape_vehicle_data('https://www.mksautosale.com/inventory/ford/thunderbird/ft-2005/')
print('Success!' if data else 'Failed')
if data:
    print(f'Images found: {len(data.get("images", []))}')
    print(f'Title: {data.get("title", "N/A")}')
    print(f'Price: {data.get("price", "N/A")}')
    print(f'Miles: {data.get("miles", "N/A")}')
else:
    print('No data returned')