#!/bin/bash

# Keep-Alive Script for KFF Chatbot on Render
# This script pings your Render app every 14 minutes to prevent it from spinning down
#
# Usage:
#   1. Update the URL below with your actual Render URL
#   2. Make executable: chmod +x ping_keep_alive.sh
#   3. Run: ./ping_keep_alive.sh
#   4. Keep this terminal window open (or run in background)

# IMPORTANT: Replace this with your actual Render URL
APP_URL="https://YOUR-APP-NAME.onrender.com/health"

# Color codes for pretty output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "=========================================="
echo "KFF Chatbot Keep-Alive Service"
echo "=========================================="
echo "Target URL: $APP_URL"
echo "Ping interval: 14 minutes"
echo ""
echo "Press Ctrl+C to stop"
echo "=========================================="
echo ""

# Ping counter
count=0

while true; do
    count=$((count + 1))
    timestamp=$(date "+%Y-%m-%d %H:%M:%S")

    # Ping the health endpoint
    response=$(curl -s -o /dev/null -w "%{http_code}" "$APP_URL" 2>&1)

    if [ "$response" = "200" ]; then
        echo -e "${GREEN}[$timestamp] Ping #$count: SUCCESS (HTTP $response)${NC}"
    else
        echo -e "${RED}[$timestamp] Ping #$count: FAILED (HTTP $response)${NC}"
    fi

    # Wait 14 minutes (840 seconds)
    # This is just under Render's 15-minute timeout
    sleep 840
done
