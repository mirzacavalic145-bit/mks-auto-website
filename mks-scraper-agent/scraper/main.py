# scraper/main.py
"""
MKS Auto Scraper — Main orchestrator
Collects vehicle data → Downloads images → Updates data.js
"""
import os
import sys
import json
import requests
from urllib.parse import quote
from datetime import datetime
import re

# Add current directory to path so we can import our modules
sys.path.append(os.path.dirname(__file__))

from sources.mks_auto import MKSAutoScraper

def download_image(url, filepath):
    """Download an image to the specified filepath"""
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"Downloaded: {filepath}")
        return True
    except Exception as e:
        print(f"Failed to download {url}: {e}")
        return False

def create_vehicle_folder_name(vehicle):
    """Create a folder name for the vehicle based on year, make, model"""
    year = vehicle.get('year', 'Unknown')
    make = vehicle.get('specs', {}).get('make', 'Unknown')
    model = vehicle.get('specs', {}).get('model', 'Unknown')

    # Try to extract from title if specs don't have it
    if make == 'Unknown' or model == 'Unknown':
        title = vehicle.get('title', '')
        # Parse title like "2005 FORD THUNDERBIRD"
        match = re.search(r'(\d{4})\s+([A-Z]+)\s+(.+)', title.upper())
        if match:
            year = match.group(1)
            make = match.group(2)
            model = match.group(3)

    folder_name = f"{year} {make} {model}".strip()
    return folder_name

def update_data_js(vehicles_data, data_js_path):
    """Update the data.js file with new vehicle data and images"""

    # Read existing data.js
    with open(data_js_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract existing vehicles array
    start_marker = 'const MKS_VEHICLES = ['
    end_marker = '];'

    start_idx = content.find(start_marker)
    end_idx = content.find(end_marker, start_idx)

    if start_idx == -1 or end_idx == -1:
        print("Could not find MKS_VEHICLES array in data.js")
        return

    # Parse existing vehicles
    existing_vehicles_text = content[start_idx + len(start_marker):end_idx]
    existing_vehicles = json.loads(f'[{existing_vehicles_text}]')

    # Create mapping of existing vehicles by a key (year+make+model or VIN)
    existing_map = {}
    for vehicle in existing_vehicles:
        # Use VIN if available, otherwise year+make+model
        key = vehicle.get('vin') or f"{vehicle.get('year', '')}{vehicle.get('make', '')}{vehicle.get('model', '')}".lower().replace(' ', '')
        existing_map[key] = vehicle

    # Update existing vehicles with new data
    updated_vehicles = []
    for scraped_vehicle in vehicles_data:
        # Create key for matching
        vin = scraped_vehicle.get('vin', '')
        title = scraped_vehicle.get('title', '')
        year = scraped_vehicle.get('year')

        # Extract make and model from title
        make = model = ""
        if title:
            parts = title.upper().split()
            if len(parts) >= 3 and parts[0].isdigit():
                make = parts[1]
                model = ' '.join(parts[2:])

        key = vin or f"{year or ''}{make}{model}".lower().replace(' ', '')

        # Find existing vehicle or create new one
        existing = existing_map.get(key)
        if existing:
            # Update existing vehicle
            updated_vehicle = existing.copy()

            # Update specs if we have new data
            if scraped_vehicle.get('price'):
                updated_vehicle['price'] = scraped_vehicle['price']
            if scraped_vehicle.get('miles'):
                updated_vehicle['miles'] = scraped_vehicle['miles']
            if vin:
                updated_vehicle['vin'] = vin
            if scraped_vehicle.get('stock_number'):
                updated_vehicle['stock'] = scraped_vehicle['stock_number']

            # Add new images
            existing_images = set(updated_vehicle.get('images', []))
            new_images = []

            # Create folder name for this vehicle
            folder_name = create_vehicle_folder_name(scraped_vehicle)
            folder_path = f"Inventory/{quote(folder_name)}"

            # Download images and add to array
            for i, img_url in enumerate(scraped_vehicle.get('images', []), 1):
                img_filename = f"{folder_path}/{i}.jpg"
                img_path = f"{folder_path}/{i}.jpg"

                # Download the image
                full_filepath = os.path.join(os.path.dirname(data_js_path), img_path)
                if download_image(img_url, full_filepath):
                    new_images.append(img_path)

            if new_images:
                updated_vehicle['images'].extend(new_images)

            updated_vehicles.append(updated_vehicle)
        else:
            print(f"No existing vehicle found for {title} (key: {key})")

    # Generate new data.js content
    vehicles_json = json.dumps(updated_vehicles, indent=2)

    # Replace the vehicles array in the file
    new_content = content[:start_idx + len(start_marker)] + '\n' + vehicles_json[1:-1] + '\n' + content[end_idx:]

    # Write back to file
    with open(data_js_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"Updated {len(updated_vehicles)} vehicles in data.js")

def main():
    print("MKS Auto Image Scraper")
    print("=" * 50)

    # Initialize scraper
    scraper = MKSAutoScraper()

    # Scrape all vehicles
    print("Scraping vehicle data...")
    vehicles_data = scraper.scrape_all_vehicles()

    if not vehicles_data:
        print("No vehicles found!")
        return

    # Save raw data for inspection
    with open('data/scraped_vehicles.json', 'w') as f:
        json.dump(vehicles_data, f, indent=2)
    print("Raw data saved to data/scraped_vehicles.json")

    # Update data.js
    data_js_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data.js')
    if os.path.exists(data_js_path):
        print("Updating data.js...")
        update_data_js(vehicles_data, data_js_path)
    else:
        print(f"data.js not found at {data_js_path}")

    print("Scraping complete!")

if __name__ == "__main__":
    main()