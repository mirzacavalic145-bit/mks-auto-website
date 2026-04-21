import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

class DealerCenterAuth:
    def __init__(self):
        self.client_id = os.getenv('CLIENT_ID')
        self.client_secret = os.getenv('CLIENT_SECRET')
        self.api_base = os.getenv('API_BASE_URL', 'https://api.dealercenter.com/v1')
        self.dealer_id = os.getenv('DEALER_ID')
        self.access_token = None
        self.token_expires = None

    def get_access_token(self):
        """Get OAuth2 access token with caching"""
        # Check if we have a valid token
        if self.access_token and self.token_expires and datetime.now() < self.token_expires:
            return self.access_token

        auth_url = f"{self.api_base}/oauth/token"

        data = {
            'grant_type': 'client_credentials',
            'client_id': self.client_id,
            'client_secret': self.client_secret
        }

        try:
            response = requests.post(auth_url, data=data, timeout=30)
            response.raise_for_status()

            token_data = response.json()
            self.access_token = token_data['access_token']

            # Set expiration (typically 1 hour, but use response if provided)
            expires_in = token_data.get('expires_in', 3600)  # Default 1 hour
            self.token_expires = datetime.now() + timedelta(seconds=expires_in)

            return self.access_token

        except requests.exceptions.RequestException as e:
            raise Exception(f"Authentication failed: {e}")

    def get_headers(self):
        """Get headers for API requests"""
        if not self.access_token:
            self.get_access_token()

        return {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json',
            'Dealer-ID': self.dealer_id
        }