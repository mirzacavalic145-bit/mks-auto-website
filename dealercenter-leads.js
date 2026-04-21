/**
 * DealerCenter.com Lead Submission Client
 * Use this in your website to submit leads to DealerCenter
 */

class DealerCenterLeads {
    constructor(apiUrl = '/api') {
        this.apiUrl = apiUrl;
    }

    /**
     * Submit a lead to DealerCenter
     * @param {Object} leadData - Lead information
     * @param {string} leadData.first_name - First name
     * @param {string} leadData.last_name - Last name
     * @param {string} leadData.email - Email address
     * @param {string} leadData.phone - Phone number
     * @param {string} [leadData.message] - Optional message
     * @param {string} [leadData.vehicle_id] - Optional vehicle of interest
     * @param {string} [leadData.contact_method] - Preferred contact method
     * @param {string} [leadData.timeframe] - Purchase timeframe
     * @param {boolean} [leadData.financing_needed] - Financing needed
     * @param {boolean} [leadData.trade_in] - Has trade-in
     * @returns {Promise<Object>} Response from API
     */
    async submitLead(leadData) {
        try {
            const response = await fetch(`${this.apiUrl}/submit-lead`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(leadData)
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || 'Failed to submit lead');
            }

            return result;
        } catch (error) {
            console.error('Lead submission error:', error);
            throw error;
        }
    }

    /**
     * Test API connection
     * @returns {Promise<Object>} Connection test result
     */
    async testConnection() {
        try {
            const response = await fetch(`${this.apiUrl}/test-connection`);
            return await response.json();
        } catch (error) {
            console.error('Connection test error:', error);
            throw error;
        }
    }
}

// Global instance for easy use
const dealerCenterLeads = new DealerCenterLeads();

// Example usage functions for your forms
function submitContactForm(formElement) {
    const formData = new FormData(formElement);

    const leadData = {
        first_name: formData.get('first_name') || formData.get('name')?.split(' ')[0] || '',
        last_name: formData.get('last_name') || formData.get('name')?.split(' ').slice(1).join(' ') || '',
        email: formData.get('email'),
        phone: formData.get('phone'),
        message: formData.get('message') || formData.get('comments'),
        vehicle_id: formData.get('vehicle_id'),
        contact_method: formData.get('contact_method') || 'email',
        timeframe: formData.get('timeframe'),
        financing_needed: formData.get('financing') === 'yes',
        trade_in: formData.get('trade_in') === 'yes'
    };

    // Show loading state
    const submitBtn = formElement.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    submitBtn.disabled = true;
    submitBtn.textContent = 'Sending...';

    dealerCenterLeads.submitLead(leadData)
        .then(result => {
            alert('Thank you! We\'ll contact you soon.');
            formElement.reset();
        })
        .catch(error => {
            alert('Sorry, there was an error sending your message. Please try again or call us directly.');
            console.error('Form submission error:', error);
        })
        .finally(() => {
            submitBtn.disabled = false;
            submitBtn.textContent = originalText;
        });
}

// Auto-attach to forms with data-dealercenter attribute
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form[data-dealercenter]');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            submitContactForm(this);
        });
    });
});

// Export for module use
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { DealerCenterLeads, dealerCenterLeads };
}