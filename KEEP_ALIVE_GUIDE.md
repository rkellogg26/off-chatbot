# Keep-Alive Guide for Render Free Tier

## The Problem

Render's free tier automatically spins down your app after **15 minutes of inactivity**. When a new request comes in, it takes 30-60 seconds to wake up.

## Solutions

We've implemented multiple keep-alive solutions:

### Solution 1: GitHub Actions (Included)

A GitHub Actions workflow pings your app every 10 minutes.

**Setup:**
1. After pushing to GitHub, go to your repository
2. Click "Actions" tab
3. The workflow should be enabled automatically
4. Edit `.github/workflows/keep-alive.yml` and replace the URL with your actual Render URL

**Pros:**
- Free and automatic
- No additional services needed

**Cons:**
- GitHub Actions has a monthly limit (2,000 minutes/month for free)
- At 10-minute intervals, this uses ~4,320 minutes/month (exceeds limit)
- Consider increasing interval to 14 minutes: change `*/10` to `*/14` in the cron expression

### Solution 2: UptimeRobot (Recommended)

UptimeRobot is a free service that monitors websites and can keep your app alive.

**Setup:**
1. Go to https://uptimerobot.com/ and create a free account
2. Click "Add New Monitor"
3. Configure:
   - **Monitor Type:** HTTP(s)
   - **Friendly Name:** KFF Chatbot
   - **URL:** Your Render URL (e.g., https://kff-chatbot.onrender.com/health)
   - **Monitoring Interval:** 5 minutes (free tier allows this)
4. Click "Create Monitor"

**Pros:**
- Free for up to 50 monitors
- 5-minute intervals available
- Email alerts if your app goes down
- No monthly limits

**Cons:**
- Requires creating an account on another service

### Solution 3: Cron-Job.org

Another free alternative similar to UptimeRobot.

**Setup:**
1. Go to https://cron-job.org and create account
2. Create new cron job
3. Set URL to your Render app: `https://your-app.onrender.com/health`
4. Set schedule to every 10 minutes

### Solution 4: Upgrade to Render Paid Plan

For production use, consider Render's paid plan:
- Starts at $7/month
- App never spins down
- Better performance
- More resources

## Current Setup

This repository includes:
1. **Internal keep-alive** (`keep_alive.py`): Pings from within the app (doesn't prevent Render spindown)
2. **GitHub Actions** (`.github/workflows/keep-alive.yml`): External pings every 10 minutes

## Recommendation

**For best results, use UptimeRobot (Solution 2):**
- It's free
- 5-minute intervals keep your app awake reliably
- You get monitoring and alerts as a bonus
- No monthly limits to worry about

## Updating the GitHub Actions URL

If you use GitHub Actions, update the URL in `.github/workflows/keep-alive.yml`:

```yaml
- name: Ping the service
  run: |
    curl -f https://YOUR-ACTUAL-URL.onrender.com/health || echo "Ping failed"
```

Replace `YOUR-ACTUAL-URL` with your real Render deployment URL.

## Adjusting Ping Frequency

To change how often the app is pinged:

**GitHub Actions:** Edit `.github/workflows/keep-alive.yml`
```yaml
schedule:
  - cron: '*/14 * * * *'  # Every 14 minutes
```

**Internal Keep-Alive:** Edit `app.py`
```python
keep_alive = KeepAlive(interval_minutes=14)  # Change from 10 to 14
```

## Notes

- Render's free tier also has a 750-hour monthly limit (about 31 days)
- Using keep-alive doesn't count extra toward this limit since the app is running regardless
- The first request after spindown will still be slow
- Consider the paid tier if you need 24/7 availability with fast response times
