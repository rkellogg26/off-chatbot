"""
Keep-alive service to prevent Render from spinning down the app.
Pings the health endpoint every 10 minutes.
"""

import requests
import time
import os
from datetime import datetime
import threading


class KeepAlive:
    """Keeps the service alive by pinging itself periodically"""

    def __init__(self, url: str = None, interval_minutes: int = 10):
        """
        Initialize keep-alive service.

        Args:
            url: URL to ping (defaults to Render service URL from environment)
            interval_minutes: How often to ping in minutes
        """
        self.url = url or os.environ.get('RENDER_EXTERNAL_URL')
        self.interval = interval_minutes * 60  # Convert to seconds
        self.running = False
        self.thread = None

        if self.url:
            # Ensure URL ends with /health
            if not self.url.endswith('/health'):
                self.url = f"{self.url.rstrip('/')}/health"

    def ping(self):
        """Ping the health endpoint"""
        if not self.url:
            print("No URL configured for keep-alive pings")
            return

        try:
            response = requests.get(self.url, timeout=10)
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            if response.status_code == 200:
                print(f"[{timestamp}] Keep-alive ping successful")
            else:
                print(f"[{timestamp}] Keep-alive ping returned status {response.status_code}")
        except Exception as e:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            print(f"[{timestamp}] Keep-alive ping failed: {e}")

    def _run(self):
        """Run the keep-alive loop"""
        # Wait 2 minutes before first ping to let app fully start
        time.sleep(120)

        while self.running:
            self.ping()
            time.sleep(self.interval)

    def start(self):
        """Start the keep-alive service in background thread"""
        if not self.url:
            print("Keep-alive service disabled: No URL configured")
            return

        if self.running:
            print("Keep-alive service already running")
            return

        self.running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()
        print(f"Keep-alive service started: pinging {self.url} every {self.interval // 60} minutes")

    def stop(self):
        """Stop the keep-alive service"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=5)
        print("Keep-alive service stopped")
