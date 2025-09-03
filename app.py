"""
Leadership Coach App - Main Command Line Interface
"""

import os
import sys
from datetime import datetime
from config import Config
from leadership_quotes import LeadershipQuoteGenerator
from sms_service import SMSService

def main():
    """Main application entry point"""
    print("🌟 Leadership Coach App")
    print("=" * 40)
    
    try:
        # Validate configuration
        Config.validate()
        print("✅ Configuration validated")
        
        # Initialize services
        quote_generator = LeadershipQuoteGenerator()
        sms_service = SMSService()
        
        print(f"📱 SMS Provider: {Config.SMS_PROVIDER}")
        print(f"📞 Phone Number: {Config.YOUR_PHONE_NUMBER}")
        
        # Generate a quote
        print("\n🎯 Generating your leadership quote...")
        quote = quote_generator.generate_personalized_quote()
        
        print(f"\n💡 Your Leadership Quote:")
        print("-" * 40)
        print(quote)
        print("-" * 40)
        
        # Ask if user wants to send via SMS or email
        print("\n📱 How would you like to receive your quote?")
        print("1. SMS to phone (via email-to-SMS - FREE)")
        print("2. Email directly")
        print("3. Just display (no delivery)")
        
        choice = input("\nEnter your choice (1/2/3): ").strip()
        
        if choice == '1':
            print("📤 Sending SMS via email-to-SMS...")
            success = sms_service.send_sms(Config.YOUR_PHONE_NUMBER, quote)
            
            if success:
                print("✅ SMS sent successfully!")
                print("💰 Cost: FREE (Email-to-SMS)")
            else:
                print("❌ Failed to send SMS")
                # Fallback to email
                print("📧 Trying email as fallback...")
                email_success = sms_service.send_email(Config.YOUR_EMAIL, quote)
                if email_success:
                    print("✅ Quote sent via email instead!")
                else:
                    print("❌ Both SMS and email failed")
                    
        elif choice == '2':
            print("📧 Sending email...")
            success = sms_service.send_email(Config.YOUR_EMAIL, quote)
            
            if success:
                print("✅ Email sent successfully!")
            else:
                print("❌ Failed to send email")
        else:
            print("📝 Quote displayed locally")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
