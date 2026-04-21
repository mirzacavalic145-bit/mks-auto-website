#!/usr/bin/env python3
"""
MKS Auto URL Collector Helper
Instructions for manually collecting vehicle URLs
"""
import webbrowser
import time

def show_instructions():
    print("MKS Auto URL Collection Instructions")
    print("=" * 40)
    print()
    print("Since the website blocks automated scraping, you need to manually collect vehicle URLs.")
    print()
    print("STEPS:")
    print("1. I'll open your browser to the MKS Auto inventory")
    print("2. Click through all pages (1, 2, 3) to see all vehicles")
    print("3. For each vehicle, right-click the title/link → 'Copy link address'")
    print("4. Paste each URL into a text file (one per line)")
    print("5. Run: python scrape_from_urls.py your_urls.txt")
    print()
    print("EXAMPLE URL FORMAT:")
    print("https://www.mksautosale.com/inventory/ford/thunderbird/ft-2005/")
    print("https://www.mksautosale.com/inventory/cadillac/ats/ca-2017/")
    print()
    print("TIPS:")
    print("- Use sample_urls.txt as a template")
    print("- You can collect URLs from multiple sessions")
    print("- The scraper will skip duplicates and only add new images")
    print()

    response = input("Ready to open the inventory page? (y/n): ")
    if response.lower().startswith('y'):
        print("Opening https://www.mksautosale.com/inventory/ ...")
        webbrowser.open("https://www.mksautosale.com/inventory/")
        print("Browser opened! Start collecting URLs...")
    else:
        print("Cancelled. Run this script again when ready.")

if __name__ == "__main__":
    show_instructions()