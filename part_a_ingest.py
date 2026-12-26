import json
import os
import time

import requests

from mock_api import MockTicketAPI


def fetch_all(api, per_page=50, sleep=time.sleep):
    token = os.environ.get("CARE_API_TOKEN", "demo-key")
    headers = {"Authorization": "Bearer " + token}
    all_rows = []
    page = 1
    api_calls = 0
    timeouts = 0
    rate_limited_429 = 0
    while True:
        api_calls = api_calls + 1
        try:
            response = api.get(page=page, per_page=per_page, headers=headers)
        except requests.exceptions.Timeout:
            timeouts = timeouts + 1
            print("timeout", page)
            sleep(1)
            continue
        if response.status_code == 429:
            rate_limited_429 = rate_limited_429 + 1
            print("waiting", page)
            sleep(2)
            continue
        if not response.json():
            break
        all_rows.extend(response.json())
        page = page + 1        
    print(page, len(all_rows), api_calls, timeouts, rate_limited_429)
    return []


if __name__ == "__main__":
    print(fetch_all(MockTicketAPI(), sleep=lambda s: None))