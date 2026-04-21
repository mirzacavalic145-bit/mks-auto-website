#!/usr/bin/env python3
"""
Simple Flask API server for DealerCenter integration
Handles lead submissions from the website
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from dealercenter_crm import DealerCenterCRM
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

@app.route('/api/submit-lead', methods=['POST'])
def submit_lead():
    """Submit a lead to DealerCenter"""
    try:
        lead_data = request.get_json()

        if not lead_data:
            return jsonify({'error': 'No data provided'}), 400

        # Validate required fields
        required_fields = ['first_name', 'last_name', 'email', 'phone']
        for field in required_fields:
            if not lead_data.get(field):
                return jsonify({'error': f'Missing required field: {field}'}), 400

        # Submit to DealerCenter
        crm = DealerCenterCRM()
        result = crm.submit_lead(lead_data)

        logger.info(f"Lead submitted successfully: {result.get('id')}")

        return jsonify({
            'success': True,
            'lead_id': result.get('id'),
            'message': 'Lead submitted successfully'
        })

    except Exception as e:
        logger.error(f"Lead submission error: {e}")
        return jsonify({'error': 'Failed to submit lead'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'dealercenter-api'})

@app.route('/api/test-connection', methods=['GET'])
def test_connection():
    """Test DealerCenter API connection"""
    try:
        crm = DealerCenterCRM()
        # Try to get leads (this will test authentication)
        leads = crm.get_leads(limit=1)
        return jsonify({
            'status': 'connected',
            'message': 'DealerCenter API connection successful'
        })
    except Exception as e:
        logger.error(f"Connection test failed: {e}")
        return jsonify({
            'status': 'error',
            'message': f'Connection failed: {str(e)}'
        }), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 3000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'

    print(f"🚀 Starting DealerCenter API server on port {port}")
    print("Endpoints:")
    print("  POST /api/submit-lead - Submit leads")
    print("  GET  /api/health - Health check")
    print("  GET  /api/test-connection - Test API connection")

    app.run(host='0.0.0.0', port=port, debug=debug)