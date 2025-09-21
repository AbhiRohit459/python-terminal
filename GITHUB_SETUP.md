# GitHub Setup for Deployment

## 🐙 Setting up GitHub Repository

### Step 1: Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: Python Terminal project"
```

### Step 2: Create GitHub Repository
1. Go to [GitHub.com](https://github.com)
2. Click "New repository"
3. Name it: `python-terminal-web`
4. Make it public (for free hosting)
5. Don't initialize with README (we already have files)

### Step 3: Connect Local Repository to GitHub
```bash
git remote add origin https://github.com/YOUR_USERNAME/python-terminal-web.git
git branch -M main
git push -u origin main
```

### Step 4: Deploy to Railway
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose your `python-terminal-web` repository
6. Railway will automatically detect it's a Python app and deploy

### Step 5: Get Your Live URL
- Railway will provide a URL like: `https://python-terminal-web-production.up.railway.app`
- Your terminal will be live at this URL!

## 🔄 Making Updates
After making changes:
```bash
git add .
git commit -m "Update description"
git push origin main
```
Railway will automatically redeploy your app.

## 📝 Alternative Hosting Options

### Render.com (Free Tier)
- Go to render.com
- Connect GitHub repository
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn --chdir backend terminal:app`

### Vercel (Free Tier)
- Go to vercel.com
- Import GitHub repository
- Framework: Other
- Build Command: `pip install -r requirements.txt`
- Output Directory: Leave empty
- Install Command: Leave empty
