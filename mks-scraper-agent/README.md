# MKS Auto Image Scraper

A semi-automated scraper that downloads images and updates your `data.js` file for MKS Auto Sales vehicles.

## Why Semi-Automated?

The MKS Auto website has anti-bot protection that blocks automated scraping. This tool works around this by having you manually collect the vehicle URLs, then automatically scraping each vehicle.

## Quick Start

1. **Get collection instructions:**
   ```bash
   python collect_urls.py
   ```

2. **Collect vehicle URLs manually** (see instructions above)
   - Do not paste all links directly into PowerShell.
   - Put them into a text file instead.
   - Example file content:
     ```text
     https://www.mksautosale.com/inventory/ford/thunderbird/ft-2005/
     https://www.mksautosale.com/inventory/cadillac/ats/ca-2017/
     https://www.mksautosale.com/inventory/bmw/6-series/bmw-2006/
     ```

3. **Run the scraper:**
   ```bash
   python scrape_from_urls.py urls.txt
   ```

That's it! The scraper will automatically:
- Scrape each vehicle page
- Download high-res images to correct folders  
- Update your `data.js` with current specs and image paths

## Files created

- `Inventory/[YEAR MAKE MODEL]/1.jpg, 2.jpg, ...` - Downloaded images
- Updated `data.js` - Your website's vehicle database
- `scraped_data.json` - Raw scraped data for inspection

## Manual URL Collection

Since automated URL discovery is blocked, collect URLs manually:

1. Visit https://www.mksautosale.com/inventory/
2. Click "Next page" to see all pages
3. For each vehicle, right-click "View Details" → "Copy link"
4. Paste URLs into `urls.txt` (one per line)

## Troubleshooting

- **403 errors**: The website blocks automated access. Use manual URL collection.
- **No images**: Some vehicles might not have additional images beyond the thumbnail.
- **data.js not updated**: Ensure the scraper can find your data.js file.

## Advanced Usage

**Scrape a single vehicle:**
```bash
python -c "from scraper.sources.mks_auto import MKSAutoScraper; s = MKSAutoScraper(); data = s.scrape_vehicle_data('YOUR_URL'); print(data)"
```

**Update data.js manually:**
```bash
python -c "from scraper.main import update_data_js; import json; update_data_js(json.load(open('scraped_data.json')), '../data.js')"
```

The scraper is designed to be safe and non-disruptive - it only adds new images and updates existing data, never removes anything.

You can also run individual components:

```bash
# Just scrape data (no downloads)
cd scraper
python -c "from sources.mks_auto import MKSAutoScraper; s = MKSAutoScraper(); data = s.scrape_all_vehicles(); print(f'Found {len(data)} vehicles')"
```

The scraper is designed to be safe and non-disruptive - it only adds new images and updates existing data, never removes anything.