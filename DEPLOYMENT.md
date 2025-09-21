# Deployment Guide for Python Terminal

## 🚀 Quick Deployment Options

### Option 1: Railway (Recommended - Free)
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Connect your GitHub account and select this repository
5. Railway will automatically detect the Python app and deploy it
6. Your app will be available at: `https://your-app-name.railway.app`

### Option 2: Render (Free Tier)
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Click "New" → "Web Service"
4. Connect your GitHub repository
5. Set these settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn --chdir backend terminal:app`
6. Deploy!

### Option 3: Heroku (Paid - $5/month minimum)
1. Install Heroku CLI
2. Run these commands:
```bash
heroku login
heroku create your-app-name
git add .
git commit -m "Initial deployment"
git push heroku main
```

## 📁 Files Created for Deployment

- `requirements.txt` - Python dependencies
- `Procfile` - Process file for Heroku/Railway
- `runtime.txt` - Python version specification
- `railway.json` - Railway-specific configuration

## 🔧 Configuration Changes Made

1. **Backend (`backend/terminal.py`)**:
   - Added CORS support
   - Made production-ready (host='0.0.0.0', port from env)
   - Added route to serve frontend

2. **Frontend (`frontend/index.html`)**:
   - Updated API calls to use relative URLs

## ⚠️ Important Notes

- **Security Warning**: This terminal executes system commands. Only deploy to trusted environments.
- **Free Tier Limitations**: Some platforms may have resource limits
- **Environment Variables**: The app automatically uses PORT environment variable

## 🎯 After Deployment

Your terminal will be available at your deployed URL and you can:
- Execute basic file system commands
- Monitor system resources
- Run shell commands (limited by hosting environment)

## 🔒 Security Considerations

The deployed version may have restricted permissions compared to local execution.
Some commands might not work due to hosting environment restrictions.
