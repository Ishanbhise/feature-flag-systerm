"""
Demo: an app that changes behavior based on a feature flag — no redeploy needed.

Run this script multiple times. Then toggle the flag via the API (curl or /docs)
and run again. You'll see different behavior without restarting or redeploying.
"""
import json
import os
import urllib.error
import urllib.request

# Where your Feature Flag API is running (override with FLAG_API_URL env var)
API_BASE = os.environ.get("FLAG_API_URL", "http://127.0.0.1:8000")
FLAG_NAME = "new-checkout"


def get_flag_enabled(name: str) -> bool:
    """Ask the Feature Flag API if the flag is on. Returns False if API unreachable or flag off."""
    url = f"{API_BASE.rstrip('/')}/flags/{name}"
    try:
        with urllib.request.urlopen(url, timeout=2) as resp:
            data = json.loads(resp.read().decode())
            return data.get("enabled", False)
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError):
        return False


def main():
    if get_flag_enabled(FLAG_NAME):
        print("--> Using NEW checkout flow (flag is ON)")
        # In a real app you'd call new_checkout() here
    else:
        print("--> Using OLD checkout flow (flag is OFF or not set)")
        # In a real app you'd call old_checkout() here


if __name__ == "__main__":
    main()
