"""
Smart dependency installer - installs only what you need based on your SMS provider
"""

import os
import subprocess
import sys

def install_package(package):
    """Install a Python package"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ Installed {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Failed to install {package}")
        return False

def get_sms_provider():
    """Get SMS provider from .env file"""
    if not os.path.exists('.env'):
        print("❌ .env file not found. Please create it first.")
        return None
    
    try:
        with open('.env', 'r') as f:
            for line in f:
                if line.startswith('SMS_PROVIDER='):
                    return line.split('=')[1].strip()
    except Exception as e:
        print(f"❌ Error reading .env file: {e}")
    
    return None

def install_core_dependencies():
    """Install core dependencies that everyone needs"""
    core_packages = [
        "flask==2.3.3",
        "openai==1.3.0", 
        "schedule==1.2.0",
        "python-dotenv==1.0.0",
        "requests==2.31.0",
        "beautifulsoup4==4.12.2",
        "lxml==4.9.3"
    ]
    
    print("📦 Installing core dependencies...")
    for package in core_packages:
        install_package(package)

def install_sms_dependencies(provider):
    """Install SMS provider specific dependencies"""
    print(f"\n📱 Installing dependencies for {provider}...")
    
    if provider == "twilio":
        install_package("twilio==8.10.0")
    elif provider == "aws":
        install_package("boto3==1.34.0")
    elif provider in ["vonage", "textbelt", "free"]:
        print("✅ No additional packages needed for this provider")
    else:
        print(f"❌ Unknown SMS provider: {provider}")

def main():
    """Main installation function"""
    print("🚀 Leadership Coach App - Smart Dependency Installer")
    print("=" * 50)
    
    # Install core dependencies
    install_core_dependencies()
    
    # Get SMS provider and install specific dependencies
    provider = get_sms_provider()
    
    if provider:
        install_sms_dependencies(provider)
        print(f"\n✅ Installation complete for {provider}!")
    else:
        print("\n⚠️  Could not determine SMS provider from .env file")
        print("Installing all dependencies to be safe...")
        install_package("twilio==8.10.0")
        install_package("boto3==1.34.0")
    
    print("\n🎉 Ready to run your Leadership Coach App!")
    print("Run: python run_app.py")

if __name__ == "__main__":
    main()
