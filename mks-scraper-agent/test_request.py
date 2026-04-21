import requests
url = 'https://www.mksautosale.com/inventory/infiniti/g/ig-2012/'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9',
    'Referer': 'https://www.google.com/',
    'Connection': 'keep-alive',
}
resp = requests.get(url, headers=headers, timeout=30)
print(resp.status_code)
print(resp.headers.get('content-type'))
print(resp.text[:1000])
