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
    while page <= 3:
        response = api.get(page=page, per_page=per_page, headers=headers)
        all_rows.extend(response.json())
        page = page + 1        
    print(page, len(all_rows))
    return []


if __name__ == "__main__":
    print(fetch_all(MockTicketAPI(), sleep=lambda s: None))