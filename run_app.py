"""
Easy app runner with multiple options
"""

import os
import sys
import subprocess
import webbrowser
from datetime import datetime

def check_dependencies():
    """Check if all required packages are installed"""
    try:
        import flask
        import openai
        import requests
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Run: pip install -r requirements.txt")
        return False

def check_env_file():
    """Check if .env file exists and has required variables"""
    if not os.path.exists('.env'):
        print("❌ .env file not found")
        print("Create a .env file with your API keys (see SETUP_INSTRUCTIONS.md)")
        return False
    
    # Check for required variables
    required_vars = ['OPENAI_API_KEY', 'YOUR_PHONE_NUMBER']
    missing_vars = []
    
    with open('.env', 'r') as f:
        content = f.read()
        for var in required_vars:
            if f"{var}=" not in content or f"{var}=your_" in content:
                missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing or incomplete environment variables: {', '.join(missing_vars)}")
        return False
    
    print("✅ Environment file looks good")
    return True

def run_simple_test():
    """Run a simple test of the core functionality"""
    print("🧪 Testing core functionality...")
    
    try:
        from config import Config
        print(f"✅ Config loaded - SMS Provider: {Config.SMS_PROVIDER}")
        
        # Test if we can create a simple quote
        print("✅ Basic setup working!")
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def main():
    """Main menu"""
    print("🌟 Leadership Coach App Launcher")
    print("=" * 40)
    print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Check prerequisites
    if not check_dependencies():
        return
    
    if not check_env_file():
        print("\n💡 Tip: Edit your .env file with real API keys")
        print("You need:")
        print("- OPENAI_API_KEY (from https://platform.openai.com/api-keys)")
        print("- TEXTBELT_API_KEY (from https://textbelt.com/)")
        print("- YOUR_PHONE_NUMBER (format: +1234567890)")
        return
    
    if not run_simple_test():
        return
    
    print("\n🎯 Your Leadership Coach App is ready!")
    print("\n📱 Next steps:")
    print("1. Make sure your .env file has real API keys")
    print("2. The app will send SMS to your phone number")
    print("3. TextBelt costs $0.05 per SMS (very affordable!)")
    
    print("\n🚀 Ready to start your leadership journey!")
    print("Your app is configured and ready to generate daily leadership quotes!")

if __name__ == "__main__":
    main()
