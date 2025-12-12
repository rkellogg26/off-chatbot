# Quick Start Guide - Deploy in 5 Minutes

## Prerequisites
- GitHub account
- Render account (free tier works fine)
- Anthropic API key ([get one here](https://console.anthropic.com/))

## Step 1: Push to GitHub (2 minutes)

Your code is already committed locally. Now push it to GitHub:

1. **Create a new GitHub repository:**
   - Go to https://github.com/new
   - Repository name: `kff-chatbot`
   - Make it Public or Private (your choice)
   - **Do NOT** check "Initialize with README" (we already have one)
   - Click "Create repository"

2. **Push your code:**
   ```bash
   cd /Users/ryankellogg/Documents/claude/kff_chatbot
   git remote add origin https://github.com/YOUR_USERNAME/kff-chatbot.git
   git push -u origin main
   ```
   Replace `YOUR_USERNAME` with your actual GitHub username.

## Step 2: Deploy to Render (3 minutes)

1. **Sign in to Render:**
   - Go to https://render.com
   - Sign in with GitHub

2. **Create new Web Service:**
   - Click "New +" → "Web Service"
   - Click "Connect" next to your `kff-chatbot` repository
   - If you don't see it, click "Configure account" to grant Render access

3. **Configure the service:**
   - **Name**: `kff-chatbot` (or whatever you prefer)
   - Render auto-detects settings from `render.yaml`, so you should see:
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free

4. **Add environment variable:**
   - Scroll to "Environment Variables"
   - Click "Add Environment Variable"
   - **Key**: `ANTHROPIC_API_KEY`
   - **Value**: Paste your Anthropic API key
   - Click "Add"

5. **Deploy:**
   - Click "Create Web Service"
   - Wait 2-3 minutes for deployment

6. **Access your chatbot:**
   - Once deployed, you'll see a URL like: `https://kff-chatbot.onrender.com`
   - Click it to access your chatbot!

## Done!

You now have a live chatbot that answers questions using only KFF.org sources!

## Try These Questions:
- "What is Medicare?"
- "How does the Affordable Care Act work?"
- "What are the latest trends in health insurance coverage?"
- "Tell me about Medicaid expansion"

## Important Notes:

### Free Tier Behavior
- Render's free tier spins down after 15 minutes of inactivity
- First request after inactivity takes 30-60 seconds to wake up
- This is normal and expected on free tier

### Updating Your App
Whenever you make changes:
```bash
git add .
git commit -m "Description of changes"
git push
```
Render automatically redeploys!

### Troubleshooting
If you see "Chatbot not initialized":
- Check that `ANTHROPIC_API_KEY` is set in Render dashboard
- Go to your service → Settings → Environment → verify the key is there

Need more help? See `DEPLOYMENT.md` for detailed instructions.
