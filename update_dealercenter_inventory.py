#!/usr/bin/env python3
"""
DealerCenter.com Inventory Update Script
Replaces the old scraper with live DealerCenter API integration
"""

from dealercenter_inventory import DealerCenterInventory
from datetime import datetime
import json
import os
import sys

def update_mks_inventory():
    """Update data.js with fresh DealerCenter inventory"""
    print("🔄 Connecting to DealerCenter.com...")

    try:
        dc_inventory = DealerCenterInventory()
    except Exception as e:
        print(f"❌ Failed to initialize DealerCenter connection: {e}")
        print("Please check your .env file and credentials")
        return False

    print("📊 Fetching inventory from DealerCenter...")

    try:
        all_vehicles = dc_inventory.get_all_inventory()
    except Exception as e:
        print(f"❌ Failed to fetch inventory: {e}")
        return False

    if not all_vehicles:
        print("⚠️  No vehicles found in DealerCenter inventory")
        return False

    print(f"✅ Found {len(all_vehicles)} vehicles")

    # Generate JavaScript for data.js
    js_content = f"""// ─────────────────────────────────────────────────────────────────────────────
// MKS Auto Sales — Vehicle Data (Auto-generated from DealerCenter.com)
// ─────────────────────────────────────────────────────────────────────────────
// Last updated: {datetime.now().isoformat()}
// Total vehicles: {len(all_vehicles)}
// Source: DealerCenter.com API
//
// HOW TO ADD MORE PHOTOS TO A CAR:
//   1. Photos are automatically pulled from DealerCenter
//   2. Additional photos can be added to Inventory/[YEAR MAKE MODEL]/
//   3. Update the 'images' array to include local photos
//
// HOW TO UPDATE A PRICE, MILEAGE, ETC:
//   Update in DealerCenter.com - changes will sync automatically
//
// HOW TO ADD/REMOVE A CAR:
//   Manage inventory in DealerCenter.com - changes sync automatically
// ─────────────────────────────────────────────────────────────────────────────

const MKS_VEHICLES = {json.dumps(all_vehicles, indent=2)};

// Export for Node.js environments
if (typeof module !== 'undefined' && module.exports) {{
    module.exports = {{ MKS_VEHICLES }};
}}
"""

    # Write to data.js
    data_js_path = os.path.join(os.path.dirname(__file__), 'data.js')
    try:
        with open(data_js_path, 'w', encoding='utf-8') as f:
            f.write(js_content)
        print(f"💾 Updated {data_js_path} with {len(all_vehicles)} vehicles")
    except Exception as e:
        print(f"❌ Failed to write data.js: {e}")
        return False

    # Also save raw data for debugging
    raw_data_path = os.path.join(os.path.dirname(__file__), 'dealercenter_raw_data.json')
    try:
        with open(raw_data_path, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': datetime.now().isoformat(),
                'total_vehicles': len(all_vehicles),
                'vehicles': all_vehicles
            }, f, indent=2)
        print(f"💾 Saved raw data to {raw_data_path}")
    except Exception as e:
        print(f"⚠️  Could not save raw data: {e}")

    print("🎉 Inventory update complete!")
    return True

def test_connection():
    """Test DealerCenter API connection"""
    print("🧪 Testing DealerCenter connection...")

    try:
        dc_inventory = DealerCenterInventory()
        # Try to get first page of inventory
        response = dc_inventory.get_inventory(page=1, limit=1)
        vehicles = response.get('data', [])

        print("✅ Connection successful!"        print(f"   Found {response.get('total', 'unknown')} total vehicles")
        if vehicles:
            print(f"   Sample vehicle: {vehicles[0].get('year')} {vehicles[0].get('make')} {vehicles[0].get('model')}")
        return True

    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\nTroubleshooting:")
        print("1. Check your .env file exists with correct credentials")
        print("2. Verify DEALER_ID, CLIENT_ID, CLIENT_SECRET are set")
        print("3. Confirm API_BASE_URL is correct")
        print("4. Check your internet connection")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        success = test_connection()
    else:
        success = update_mks_inventory()

    sys.exit(0 if success else 1)