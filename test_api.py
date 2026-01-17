import httpx
import json

# Test comprehensive analysis endpoint
r = httpx.get(
    'http://localhost:8000/advanced/comprehensive',
    params={'asset': 'btc'},
    timeout=120.0
)
print(f"Status: {r.status_code}")
print(f"Response:\n{json.dumps(r.json(), indent=2)}")
