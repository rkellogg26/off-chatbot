# Quick Start: Keep Your App Alive

Your app is deployed on Render and will go to sleep after 15 minutes of inactivity. Here's how to keep it awake using your own computer.

## Step 1: Get Your Render URL

1. Go to your Render dashboard: https://dashboard.render.com
2. Click on your `kff-chatbot` service
3. Copy the URL (looks like `https://kff-chatbot-xxxx.onrender.com`)

## Step 2: Choose Your Script

You have two options - use whichever you prefer:

### Option A: Python Script (Recommended - works everywhere)

1. **Edit the script:**
   ```bash
   cd /Users/ryankellogg/Documents/claude/kff_chatbot
   nano ping_keep_alive.py
   ```

2. **Update the URL:**
   Find this line:
   ```python
   APP_URL = "https://YOUR-APP-NAME.onrender.com/health"
   ```
   Replace with your actual URL:
   ```python
   APP_URL = "https://kff-chatbot-xxxx.onrender.com/health"
   ```
   Save (Ctrl+O, Enter, Ctrl+X)

3. **Run the script:**
   ```bash
   python ping_keep_alive.py
   ```

### Option B: Bash Script (Mac/Linux only)

1. **Edit the script:**
   ```bash
   nano ping_keep_alive.sh
   ```

2. **Update the URL:**
   Find this line:
   ```bash
   APP_URL="https://YOUR-APP-NAME.onrender.com/health"
   ```
   Replace with your actual URL

3. **Run the script:**
   ```bash
   ./ping_keep_alive.sh
   ```

## Step 3: Keep It Running

The script will ping your app every 14 minutes. You'll see output like:
```
✅ [2024-12-16 15:30:00] Ping #1: SUCCESS (HTTP 200)
✅ [2024-12-16 15:44:00] Ping #2: SUCCESS (HTTP 200)
```

**Important:** Keep this terminal window open! If you close it, the pings stop.

## Running in Background (Optional)

If you want to close the terminal but keep pinging:

**On Mac/Linux:**
```bash
nohup python ping_keep_alive.py > keep_alive.log 2>&1 &
```

To stop it later:
```bash
ps aux | grep ping_keep_alive
kill <PID>
```

**On Windows:**
- Use Task Scheduler to run `python ping_keep_alive.py` on startup
- Or just keep a terminal window minimized

## Troubleshooting

**"FAILED" messages:**
- Check that your Render URL is correct
- Make sure your app is deployed on Render
- Verify the URL ends with `/health`

**Script stops:**
- Your computer went to sleep (disable sleep or use a server)
- You closed the terminal (run in background instead)

## Alternative: Auto-Start on Computer Startup

### Mac (using launchd):

1. Create a plist file:
   ```bash
   nano ~/Library/LaunchAgents/com.kff.keepalive.plist
   ```

2. Add this content (update the paths):
   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
   <plist version="1.0">
   <dict>
       <key>Label</key>
       <string>com.kff.keepalive</string>
       <key>ProgramArguments</key>
       <array>
           <string>/usr/bin/python3</string>
           <string>/Users/ryankellogg/Documents/claude/kff_chatbot/ping_keep_alive.py</string>
       </array>
       <key>RunAtLoad</key>
       <true/>
       <key>KeepAlive</key>
       <true/>
   </dict>
   </plist>
   ```

3. Load it:
   ```bash
   launchctl load ~/Library/LaunchAgents/com.kff.keepalive.plist
   ```

Now it will auto-start when you log in!

## What's Your Render URL?

Once you tell me your Render URL, I can update the scripts for you automatically!
