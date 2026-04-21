#!/usr/bin/env python3
"""
MKS Auto Image Scraper Runner
Run this script to scrape all vehicle images from MKS Auto website
"""
import sys
import os

# Change to the scraper directory
script_dir = os.path.dirname(__file__)
scraper_dir = os.path.join(script_dir, 'scraper')
os.chdir(scraper_dir)

# Run the main scraper
exec(open('main.py').read())