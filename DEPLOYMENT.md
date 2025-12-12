# Deployment Guide

## Step 1: Push to GitHub

1. Initialize git repository (if not already done):
```bash
cd kff_chatbot
git init
```

2. Configure git (if not already configured):
```bash
git config user.name "Your Name"
git config user.email "your-email@example.com"
```

3. Add all files:
```bash
git add .
```

4. Create initial commit:
```bash
git commit -m "Initial commit: KFF.org chatbot with web interface"
```

5. Create a new repository on GitHub:
   - Go to https://github.com/new
   - Name it `kff-chatbot`
   - Don't initialize with README (we already have one)
   - Click "Create repository"

6. Push to GitHub:
```bash
git remote add origin https://github.com/YOUR_USERNAME/kff-chatbot.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy to Render

1. Go to https://render.com and sign in (or create an account)

2. Click "New +" and select "Web Service"

3. Connect your GitHub account if you haven't already

4. Select the `kff-chatbot` repository

5. Configure the service:
   - **Name**: `kff-chatbot` (or your preferred name)
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free (or paid if you prefer)

6. Add Environment Variable:
   - Click "Add Environment Variable"
   - **Key**: `ANTHROPIC_API_KEY`
   - **Value**: Your Anthropic API key from https://console.anthropic.com/

7. Click "Create Web Service"

8. Wait for deployment (usually takes 2-3 minutes)

9. Once deployed, Render will provide you with a URL like:
   `https://kff-chatbot.onrender.com`

## Step 3: Test Your Deployment

1. Visit your Render URL in a browser

2. You should see the KFF.org Chatbot interface

3. Try asking a question like:
   - "What is Medicare?"
   - "How does the Affordable Care Act work?"
   - "What are the latest trends in health insurance?"

## Troubleshooting

### If the app won't start:
- Check the Render logs (click "Logs" tab in Render dashboard)
- Verify `ANTHROPIC_API_KEY` is set correctly
- Make sure all files were committed to GitHub

### If getting "Chatbot not initialized" error:
- The `ANTHROPIC_API_KEY` environment variable is missing or invalid
- Get a valid API key from https://console.anthropic.com/

### If search isn't working:
- Check that KFF.org is accessible
- The free tier on Render may have limited network access

## Free Tier Limitations

Render's free tier includes:
- Service spins down after 15 minutes of inactivity
- First request after spin-down takes 30-60 seconds to wake up
- 750 hours/month of runtime

For production use, consider upgrading to a paid plan.

## Updating Your Deployment

When you make changes:

```bash
git add .
git commit -m "Description of changes"
git push
```

Render will automatically detect the push and redeploy your application.

## Custom Domain (Optional)

To use a custom domain:
1. Go to your service in Render
2. Click "Settings"
3. Scroll to "Custom Domain"
4. Follow the instructions to add your domain

## Environment Variables Reference

Required:
- `ANTHROPIC_API_KEY`: Your Anthropic API key for Claude

Optional:
- `PORT`: Set automatically by Render (default: 10000)

## Support

If you encounter issues:
- Check Render documentation: https://render.com/docs
- Review Anthropic API docs: https://docs.anthropic.com/
- Check application logs in Render dashboard
