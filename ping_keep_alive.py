#!/usr/bin/env python3
"""
Keep-Alive Script for KFF Chatbot on Render
Pings your Render app every 14 minutes to prevent it from spinning down

Usage:
    1. Update APP_URL below with your actual Render URL
    2. Run: python ping_keep_alive.py
    3. Keep this terminal window open (or run in background)

To run in background on Mac/Linux:
    nohup python ping_keep_alive.py > keep_alive.log 2>&1 &

To stop background process:
    ps aux | grep ping_keep_alive.py
    kill <PID>
"""

import requests
import time
from datetime import datetime
import sys

# IMPORTANT: Replace this with your actual Render URL
APP_URL = "https://YOUR-APP-NAME.onrender.com/health"

# Ping interval in seconds (14 minutes = 840 seconds)
# This is just under Render's 15-minute timeout
PING_INTERVAL = 840


def ping():
    """Ping the health endpoint and return True if successful"""
    try:
        response = requests.get(APP_URL, timeout=10)
        return response.status_code == 200, response.status_code
    except Exception as e:
        return False, str(e)


def main():
    print("=" * 50)
    print("KFF Chatbot Keep-Alive Service")
    print("=" * 50)
    print(f"Target URL: {APP_URL}")
    print(f"Ping interval: {PING_INTERVAL // 60} minutes")
    print()
    print("Press Ctrl+C to stop")
    print("=" * 50)
    print()

    # Check if URL was updated
    if "YOUR-APP-NAME" in APP_URL:
        print("⚠️  WARNING: Please update APP_URL with your actual Render URL!")
        print("Edit this file and replace 'YOUR-APP-NAME' with your app name.")
        sys.exit(1)

    count = 0

    try:
        while True:
            count += 1
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            success, status = ping()

            if success:
                print(f"✅ [{timestamp}] Ping #{count}: SUCCESS (HTTP {status})")
            else:
                print(f"❌ [{timestamp}] Ping #{count}: FAILED ({status})")

            # Wait for next ping
            time.sleep(PING_INTERVAL)

    except KeyboardInterrupt:
        print("\n\nKeep-alive service stopped by user.")
        print(f"Total pings sent: {count}")
        sys.exit(0)


if __name__ == "__main__":
    main()
