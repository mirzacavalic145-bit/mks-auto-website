import requests
from dealercenter_auth import DealerCenterAuth
import json
import time
from typing import List, Dict, Any

class DealerCenterInventory:
    def __init__(self):
        self.auth = DealerCenterAuth()
        self.base_url = self.auth.api_base

    def get_inventory(self, page: int = 1, limit: int = 50, status: str = 'available') -> Dict:
        """Get current inventory with pagination"""
        url = f"{self.base_url}/inventory"
        params = {
            'page': page,
            'limit': limit,
            'status': status
        }

        try:
            response = requests.get(url, headers=self.auth.get_headers(), params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching inventory page {page}: {e}")
            return {'data': [], 'total': 0, 'page': page}

    def get_vehicle_details(self, vehicle_id: str) -> Dict:
        """Get detailed vehicle information"""
        url = f"{self.base_url}/inventory/{vehicle_id}"

        try:
            response = requests.get(url, headers=self.auth.get_headers(), timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get vehicle details for {vehicle_id}: {e}")

    def get_vehicle_photos(self, vehicle_id: str) -> List[Dict]:
        """Get vehicle photos"""
        url = f"{self.base_url}/inventory/{vehicle_id}/photos"

        try:
            response = requests.get(url, headers=self.auth.get_headers(), timeout=30)
            response.raise_for_status()
            return response.json().get('photos', [])
        except requests.exceptions.RequestException as e:
            print(f"Warning: Could not fetch photos for vehicle {vehicle_id}: {e}")
            return []

    def transform_to_mks_format(self, dealercenter_vehicle: Dict) -> Dict:
        """Transform DealerCenter data to match your existing data.js format"""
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
            'mpg': f"City {dealercenter_vehicle.get('city_mpg', 'N/A')} / Hwy {dealercenter_vehicle.get('highway_mpg', 'N/A')}",
            'fuel': dealercenter_vehicle.get('fuel_type', ''),
            'color': dealercenter_vehicle.get('exterior_color', ''),
            'interior': dealercenter_vehicle.get('interior_color', ''),
            'body': dealercenter_vehicle.get('body_style', ''),
            'vin': dealercenter_vehicle.get('vin', ''),
            'stock': dealercenter_vehicle.get('stock_number', ''),
            'images': []  # Will be populated from photos API
        }

    def get_all_inventory(self) -> List[Dict]:
        """Get all available inventory"""
        all_vehicles = []
        page = 1
        max_pages = 100  # Safety limit

        while page <= max_pages:
            response = self.get_inventory(page=page, limit=100)
            vehicles = response.get('data', [])

            if not vehicles:
                break

            # Transform each vehicle and get photos
            for vehicle in vehicles:
                mks_vehicle = self.transform_to_mks_format(vehicle)

                # Get photos for this vehicle
                try:
                    photos = self.get_vehicle_photos(vehicle['id'])
                    mks_vehicle['images'] = [photo['url'] for photo in photos]
                except Exception as e:
                    print(f"Warning: Could not get photos for {vehicle.get('id')}: {e}")
                    mks_vehicle['images'] = []

                all_vehicles.append(mks_vehicle)

            page += 1
            time.sleep(0.5)  # Rate limiting

        return all_vehicles