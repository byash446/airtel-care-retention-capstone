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
    while True:
        try:
            response = api.get(page=page, per_page=per_page, headers=headers)
        except requests.exceptions.Timeout:
            print("timeout", page)
            sleep(1)
            continue
        if response.status_code == 429:
            print("waiting", page)
            sleep(2)
            continue
        if not response.json():
            break
        all_rows.extend(response.json())
        page = page + 1        
    print(page, len(all_rows))
    return []


if __name__ == "__main__":
    print(fetch_all(MockTicketAPI(), sleep=lambda s: None))