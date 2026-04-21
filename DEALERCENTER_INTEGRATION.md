# DealerCenter.com Integration Guide

## Overview
DealerCenter.com provides comprehensive APIs for dealership management including inventory, CRM, and lead management. This guide will help you integrate your MKS Auto Sales website with DealerCenter.

## Prerequisites
- Active DealerCenter.com account
- API credentials (Client ID, Client Secret, API Key)
- Python 3.8+ environment
- Required packages: `requests`, `python-dotenv`

## Step 1: Get DealerCenter API Credentials

1. **Contact DealerCenter Support**
   - Email: support@dealercenter.com
   - Phone: Call your account representative
   - Request API access for your dealership

2. **Required Credentials**
   - `DEALER_ID`: Your dealership identifier
   - `CLIENT_ID`: OAuth2 client ID
   - `CLIENT_SECRET`: OAuth2 client secret
   - `API_BASE_URL`: Usually `https://api.dealercenter.com/v1`

## Step 2: Environment Setup

Create a `.env` file in your project root:

```env
DEALER_ID=your_dealer_id
CLIENT_ID=your_client_id
CLIENT_SECRET=your_client_secret
API_BASE_URL=https://api.dealercenter.com/v1
```

## Step 3: Install Dependencies

```bash
pip install requests python-dotenv
```

## Step 4: Authentication Setup

Create `dealercenter_auth.py`:

```python
import requests
import os
from dotenv import load_dotenv

load_dotenv()

class DealerCenterAuth:
    def __init__(self):
        self.client_id = os.getenv('CLIENT_ID')
        self.client_secret = os.getenv('CLIENT_SECRET')
        self.api_base = os.getenv('API_BASE_URL')
        self.dealer_id = os.getenv('DEALER_ID')
        self.access_token = None

    def get_access_token(self):
        \"\"\"Get OAuth2 access token\"\"\"
        auth_url = f"{self.api_base}/oauth/token"

        data = {
            'grant_type': 'client_credentials',
            'client_id': self.client_id,
            'client_secret': self.client_secret
        }

        response = requests.post(auth_url, data=data)
        response.raise_for_status()

        token_data = response.json()
        self.access_token = token_data['access_token']
        return self.access_token

    def get_headers(self):
        \"\"\"Get headers for API requests\"\"\"
        if not self.access_token:
            self.get_access_token()

        return {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json',
            'Dealer-ID': self.dealer_id
        }
```

## Step 5: Inventory API Integration

Create `dealercenter_inventory.py`:

```python
import requests
from dealercenter_auth import DealerCenterAuth
import json

class DealerCenterInventory:
    def __init__(self):
        self.auth = DealerCenterAuth()
        self.base_url = self.auth.api_base

    def get_inventory(self, page=1, limit=50):
        \"\"\"Get current inventory\"\"\"
        url = f"{self.base_url}/inventory"
        params = {
            'page': page,
            'limit': limit,
            'status': 'available'  # Only get available vehicles
        }

        response = requests.get(url, headers=self.auth.get_headers(), params=params)
        response.raise_for_status()

        return response.json()

    def get_vehicle_details(self, vehicle_id):
        \"\"\"Get detailed vehicle information\"\"\"
        url = f"{self.base_url}/inventory/{vehicle_id}"

        response = requests.get(url, headers=self.auth.get_headers())
        response.raise_for_status()

        return response.json()

    def get_vehicle_photos(self, vehicle_id):
        \"\"\"Get vehicle photos\"\"\"
        url = f"{self.base_url}/inventory/{vehicle_id}/photos"

        response = requests.get(url, headers=self.auth.get_headers())
        response.raise_for_status()

        return response.json()

    def transform_to_mks_format(self, dealercenter_vehicle):
        \"\"\"Transform DealerCenter data to match your existing data.js format\"\"\"
        # Map DealerCenter fields to your format
        return {
            'id': dealercenter_vehicle.get('id'),
            'year': dealercenter_vehicle.get('year'),
            'make': dealercenter_vehicle.get('make'),
            'model': dealercenter_vehicle.get('model'),
            'trim': dealercenter_vehicle.get('trim', ''),
            'price': dealercenter_vehicle.get('price', 0),
            'miles': dealercenter_vehicle.get('mileage', 0),
            'type': dealercenter_vehicle.get('body_style', ''),
            'hot': dealercenter_vehicle.get('featured', False),
            'engine': dealercenter_vehicle.get('engine', ''),
            'drivetrain': dealercenter_vehicle.get('drivetrain', ''),
            'transmission': dealercenter_vehicle.get('transmission', ''),
            'mpg': dealercenter_vehicle.get('fuel_economy', ''),
            'fuel': dealercenter_vehicle.get('fuel_type', ''),
            'color': dealercenter_vehicle.get('exterior_color', ''),
            'interior': dealercenter_vehicle.get('interior_color', ''),
            'body': dealercenter_vehicle.get('body_style', ''),
            'vin': dealercenter_vehicle.get('vin', ''),
            'stock': dealercenter_vehicle.get('stock_number', ''),
            'images': []  # Will be populated from photos API
        }
```

## Step 6: Update Your Data Pipeline

Create `update_inventory.py`:

```python
from dealercenter_inventory import DealerCenterInventory
import json

def update_mks_inventory():
    \"\"\"Update data.js with fresh DealerCenter inventory\"\"\"
    dc_inventory = DealerCenterInventory()

    # Get all available vehicles
    all_vehicles = []
    page = 1

    while True:
        try:
            response = dc_inventory.get_inventory(page=page, limit=100)
            vehicles = response.get('data', [])

            if not vehicles:
                break

            # Transform each vehicle
            for vehicle in vehicles:
                mks_vehicle = dc_inventory.transform_to_mks_format(vehicle)

                # Get photos for this vehicle
                try:
                    photos = dc_inventory.get_vehicle_photos(vehicle['id'])
                    mks_vehicle['images'] = [photo['url'] for photo in photos.get('photos', [])]
                except:
                    mks_vehicle['images'] = []

                all_vehicles.append(mks_vehicle)

            page += 1

        except Exception as e:
            print(f"Error fetching page {page}: {e}")
            break

    # Generate JavaScript for data.js
    js_content = f"""// Auto-generated from DealerCenter.com API
// Last updated: {datetime.now().isoformat()}
// Total vehicles: {len(all_vehicles)}

const MKS_VEHICLES = {json.dumps(all_vehicles, indent=2)};

// Export for Node.js environments
if (typeof module !== 'undefined' && module.exports) {{
    module.exports = {{ MKS_VEHICLES }};
}}
"""

    # Write to data.js
    with open('../data.js', 'w', encoding='utf-8') as f:
        f.write(js_content)

    print(f"Updated data.js with {len(all_vehicles)} vehicles from DealerCenter")

if __name__ == "__main__":
    update_mks_inventory()
```

## Step 7: CRM Integration (Lead Management)

Create `dealercenter_crm.py`:

```python
import requests
from dealercenter_auth import DealerCenterAuth

class DealerCenterCRM:
    def __init__(self):
        self.auth = DealerCenterAuth()
        self.base_url = self.auth.api_base

    def submit_lead(self, lead_data):
        \"\"\"Submit a lead from your website\"\"\"
        url = f"{self.base_url}/leads"

        # Transform your form data to DealerCenter format
        dc_lead = {
            'first_name': lead_data.get('first_name'),
            'last_name': lead_data.get('last_name'),
            'email': lead_data.get('email'),
            'phone': lead_data.get('phone'),
            'message': lead_data.get('message'),
            'source': 'website',
            'vehicle_interest': lead_data.get('vehicle_id'),  # Optional
            'lead_type': 'inquiry'
        }

        response = requests.post(url, headers=self.auth.get_headers(), json=dc_lead)
        response.raise_for_status()

        return response.json()

    def get_leads(self, status='new', page=1, limit=20):
        \"\"\"Get leads from DealerCenter\"\"\"
        url = f"{self.base_url}/leads"
        params = {
            'status': status,
            'page': page,
            'limit': limit
        }

        response = requests.get(url, headers=self.auth.get_headers(), params=params)
        response.raise_for_status()

        return response.json()
```

## Step 8: Website Integration

Update your `index.html` to include lead forms that connect to DealerCenter:

```javascript
// Add to your existing JavaScript
async function submitLead(formData) {
    try {
        const response = await fetch('/api/submit-lead', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        if (response.ok) {
            alert('Thank you! We\\'ll contact you soon.');
        } else {
            alert('Error submitting form. Please try again.');
        }
    } catch (error) {
        console.error('Lead submission error:', error);
        alert('Error submitting form. Please try again.');
    }
}
```

## Step 9: Backend API (if needed)

If you need a backend, create a simple Express server:

```javascript
const express = require('express');
const { DealerCenterCRM } = require('./dealercenter_crm');

const app = express();
app.use(express.json());

app.post('/api/submit-lead', async (req, res) => {
    try {
        const crm = new DealerCenterCRM();
        const result = await crm.submit_lead(req.body);
        res.json({ success: true, lead_id: result.id });
    } catch (error) {
        console.error('Lead submission error:', error);
        res.status(500).json({ error: 'Failed to submit lead' });
    }
});

app.listen(3000, () => console.log('Server running on port 3000'));
```

## Step 10: Testing & Deployment

1. **Test API Connection:**
   ```bash
   python -c "from dealercenter_inventory import DealerCenterInventory; dc = DealerCenterInventory(); print(dc.get_inventory())"
   ```

2. **Update Inventory:**
   ```bash
   python update_inventory.py
   ```

3. **Schedule Regular Updates:**
   - Use cron jobs or Windows Task Scheduler
   - Update every 4-6 hours for current inventory

## Security Considerations

1. **Never expose API credentials** in client-side code
2. **Use HTTPS** for all API calls
3. **Validate input data** before sending to DealerCenter
4. **Rate limiting** to prevent API abuse
5. **Error handling** - don't expose internal errors to users

## Common DealerCenter API Endpoints

- `GET /inventory` - List inventory
- `GET /inventory/{id}` - Vehicle details
- `GET /inventory/{id}/photos` - Vehicle photos
- `POST /leads` - Submit leads
- `GET /leads` - Retrieve leads
- `PUT /leads/{id}` - Update lead status

## Troubleshooting

1. **Authentication Issues:** Verify credentials in `.env`
2. **API Limits:** Check your rate limits with DealerCenter
3. **Data Mapping:** Ensure field mappings match your data.js format
4. **CORS Issues:** Configure CORS if using frontend-only approach

## Support

- DealerCenter API Documentation: Check your account dashboard
- Contact DealerCenter support for API-specific issues
- Test in development environment before production deployment

This integration will keep your website's inventory automatically synchronized with DealerCenter while maintaining your existing design and functionality.