"""
Test script to verify your Leadership Coach App setup
"""

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import flask
        print("✅ Flask imported successfully")
    except ImportError as e:
        print(f"❌ Flask import failed: {e}")
        return False
    
    try:
        import openai
        print("✅ OpenAI imported successfully")
    except ImportError as e:
        print(f"❌ OpenAI import failed: {e}")
        return False
    
    try:
        import requests
        print("✅ Requests imported successfully")
    except ImportError as e:
        print(f"❌ Requests import failed: {e}")
        return False
    
    try:
        import schedule
        print("✅ Schedule imported successfully")
    except ImportError as e:
        print(f"❌ Schedule import failed: {e}")
        return False
    
    return True

def test_config():
    """Test configuration loading"""
    print("\n🔧 Testing configuration...")
    
    try:
        from config import Config
        print("✅ Config module imported successfully")
        
        # Test if we can access config values
        print(f"📱 SMS Provider: {Config.SMS_PROVIDER}")
        print(f"⏰ Quote Time: {Config.QUOTE_TIME}")
        
        return True
    except Exception as e:
        print(f"❌ Config test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Leadership Coach App - Setup Test")
    print("=" * 40)
    
    # Test imports
    imports_ok = test_imports()
    
    # Test config
    config_ok = test_config()
    
    print("\n" + "=" * 40)
    if imports_ok and config_ok:
        print("🎉 All tests passed! Your setup looks good.")
        print("\n📝 Next steps:")
        print("1. Create a .env file with your API keys")
        print("2. Run: python run_app.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\n💡 Try running: python install_deps.py")

if __name__ == "__main__":
    main()
