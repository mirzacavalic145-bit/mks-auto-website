# 🚗 MKS Auto Sales - DealerCenter.com Quick Start

## What You Get
- **Live inventory sync** from DealerCenter.com
- **Lead management** integration
- **Automatic updates** every few hours
- **No more manual scraping**

## Quick Setup (5 minutes)

### 1. Get DealerCenter API Credentials
Contact your DealerCenter representative and request:
- `DEALER_ID`
- `CLIENT_ID`
- `CLIENT_SECRET`
- `API_BASE_URL` (usually `https://api.dealercenter.com/v1`)

### 2. Run Setup
Double-click `setup_dealercenter.bat` or run:
```bash
python setup_dealercenter.py
```

### 3. Configure Credentials
Edit the created `.env` file with your actual credentials:
```
DEALER_ID=your_dealer_id
CLIENT_ID=your_client_id
CLIENT_SECRET=your_client_secret
API_BASE_URL=https://api.dealercenter.com/v1
```

### 4. Test Connection
```bash
python update_dealercenter_inventory.py --test
```

### 5. Run Initial Sync
```bash
python update_dealercenter_inventory.py
```

## Files Created
- `dealercenter_auth.py` - API authentication
- `dealercenter_inventory.py` - Inventory management
- `dealercenter_crm.py` - Lead management
- `update_dealercenter_inventory.py` - Main sync script
- `dealercenter_api.py` - Web API server (optional)
- `dealercenter-leads.js` - Frontend lead submission
- `.env` - Your credentials (KEEP PRIVATE!)
- `requirements.txt` - Python dependencies

## Daily Operation

### Update Inventory
Run this command whenever you want fresh data:
```bash
python update_dealercenter_inventory.py
```

### Automated Updates (Recommended)
Set up Windows Task Scheduler to run every 4-6 hours:
1. Search for "Task Scheduler"
2. Create new task
3. Program: `python.exe`
4. Arguments: `update_dealercenter_inventory.py`
5. Set schedule (every 4-6 hours)

## Lead Integration (Optional)

### Start API Server
If you want website lead forms to submit to DealerCenter:
```bash
python dealercenter_api.py
```

### Add to Your Website
Include this in your HTML:
```html
<script src="dealercenter-leads.js"></script>
```

Add `data-dealercenter` to your contact forms:
```html
<form data-dealercenter>
    <input name="first_name" required>
    <input name="last_name" required>
    <input name="email" required>
    <input name="phone" required>
    <textarea name="message"></textarea>
    <button type="submit">Send Message</button>
</form>
```

## Troubleshooting

### Connection Issues
1. Check `.env` file has correct credentials
2. Run: `python update_dealercenter_inventory.py --test`
3. Verify API_BASE_URL is correct

### No Vehicles Found
- Check your DEALER_ID is correct
- Verify inventory exists in DealerCenter
- Check API permissions with DealerCenter support

### Lead Submission Not Working
- Ensure API server is running: `python dealercenter_api.py`
- Check browser console for errors
- Verify form has required fields

## Security Notes
- Never commit `.env` file to git
- Keep API credentials secure
- Use HTTPS in production
- Rate limit API calls

## Support
- DealerCenter API: Contact your account representative
- Setup issues: Check `DEALERCENTER_INTEGRATION.md`
- Code issues: Review error messages and logs

## Migration from Old Scraper
Your old `mks-scraper-agent/` folder is still there if needed, but the new system:
- Uses live DealerCenter data
- No manual URL collection needed
- Automatic photo handling
- Lead management included

Happy selling! 🚗💨