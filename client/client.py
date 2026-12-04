import os
import time

import requests

URL = os.environ.get("SERVER_URL", "http://server:8000/")

for i in range(1, 4):
    try:
        r = requests.get(URL, timeout=3)
        print(f"[{i}] {r.status_code} {r.text.strip()}", flush=True)
    except requests.RequestException as e:
        print(f"[{i}] error: {e}", flush=True)
    time.sleep(1)
