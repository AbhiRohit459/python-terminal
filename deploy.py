#!/usr/bin/env python3
"""
Simple deployment script for Python Terminal
This script helps prepare the project for deployment
"""

import os
import subprocess
import sys

def check_requirements():
    """Check if required tools are installed"""
    print("🔍 Checking deployment requirements...")
    
    # Check if git is available
    try:
        subprocess.run(["git", "--version"], capture_output=True, check=True)
        print("✅ Git is available")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git is not installed or not in PATH")
        return False
    
    # Check if requirements.txt exists
    if os.path.exists("requirements.txt"):
        print("✅ requirements.txt found")
    else:
        print("❌ requirements.txt not found")
        return False
    
    # Check if Procfile exists
    if os.path.exists("Procfile"):
        print("✅ Procfile found")
    else:
        print("❌ Procfile not found")
        return False
    
    return True

def main():
    print("🚀 Python Terminal Deployment Helper")
    print("=" * 40)
    
    if not check_requirements():
        print("\n❌ Deployment requirements not met. Please fix the issues above.")
        sys.exit(1)
    
    print("\n✅ All requirements met!")
    print("\n📋 Next steps:")
    print("1. Push your code to GitHub:")
    print("   git add .")
    print("   git commit -m 'Prepare for deployment'")
    print("   git push origin main")
    print("\n2. Deploy to Railway:")
    print("   - Go to https://railway.app")
    print("   - Sign up with GitHub")
    print("   - Create new project from GitHub repo")
    print("   - Railway will auto-deploy your app")
    print("\n3. Alternative - Deploy to Render:")
    print("   - Go to https://render.com")
    print("   - Create new Web Service from GitHub")
    print("   - Use build command: pip install -r requirements.txt")
    print("   - Use start command: gunicorn --chdir backend terminal:app")
    
    print("\n🎉 Your terminal will be live at the provided URL!")

if __name__ == "__main__":
    main()
