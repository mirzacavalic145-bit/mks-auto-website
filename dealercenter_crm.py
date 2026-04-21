import requests
from dealercenter_auth import DealerCenterAuth
from typing import Dict, Any, List

class DealerCenterCRM:
    def __init__(self):
        self.auth = DealerCenterAuth()
        self.base_url = self.auth.api_base

    def submit_lead(self, lead_data: Dict[str, Any]) -> Dict:
        """Submit a lead from your website to DealerCenter"""
        url = f"{self.base_url}/leads"

        # Transform your form data to DealerCenter format
        dc_lead = {
            'first_name': lead_data.get('first_name', ''),
            'last_name': lead_data.get('last_name', ''),
            'email': lead_data.get('email', ''),
            'phone': lead_data.get('phone', ''),
            'message': lead_data.get('message', ''),
            'source': 'website',
            'vehicle_interest': lead_data.get('vehicle_id'),  # Optional
            'lead_type': 'inquiry',
            'contact_method': lead_data.get('contact_method', 'email'),
            'timeframe': lead_data.get('timeframe'),  # When they want to buy
            'financing_needed': lead_data.get('financing_needed', False),
            'trade_in': lead_data.get('trade_in', False)
        }

        try:
            response = requests.post(url, headers=self.auth.get_headers(), json=dc_lead, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to submit lead: {e}")

    def get_leads(self, status: str = 'new', page: int = 1, limit: int = 20) -> Dict:
        """Get leads from DealerCenter"""
        url = f"{self.base_url}/leads"
        params = {
            'status': status,
            'page': page,
            'limit': limit,
            'sort': '-created_at'  # Most recent first
        }

        try:
            response = requests.get(url, headers=self.auth.get_headers(), params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get leads: {e}")

    def update_lead_status(self, lead_id: str, status: str, notes: str = None) -> Dict:
        """Update lead status"""
        url = f"{self.base_url}/leads/{lead_id}"

        update_data = {'status': status}
        if notes:
            update_data['notes'] = notes

        try:
            response = requests.put(url, headers=self.auth.get_headers(), json=update_data, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to update lead {lead_id}: {e}")

    def get_lead_details(self, lead_id: str) -> Dict:
        """Get detailed lead information"""
        url = f"{self.base_url}/leads/{lead_id}"

        try:
            response = requests.get(url, headers=self.auth.get_headers(), timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get lead details for {lead_id}: {e}")