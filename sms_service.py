"""
SMS Service for sending leadership quotes
"""

import requests
import smtplib
from email.mime.text import MIMEText
from config import Config

class SMSService:
    def __init__(self):
        self.provider = Config.SMS_PROVIDER
    
    def send_sms(self, phone_number, message):
        """Send SMS using the configured provider"""
        try:
            if self.provider == 'textbelt':
                return self._send_via_textbelt(phone_number, message)
            elif self.provider == 'vonage':
                return self._send_via_vonage(phone_number, message)
            elif self.provider == 'free':
                return self._send_via_email_sms(phone_number, message)
            else:
                print(f"❌ SMS provider '{self.provider}' not implemented yet")
                return False
        except Exception as e:
            print(f"❌ SMS Error: {e}")
            return False
    
    def _send_via_textbelt(self, phone_number, message):
        """Send SMS via TextBelt"""
        url = "https://textbelt.com/text"
        data = {
            'phone': phone_number,
            'message': message,
            'key': Config.TEXTBELT_API_KEY
        }
        
        response = requests.post(url, data=data)
        result = response.json()
        
        if result.get('success'):
            print(f"✅ SMS sent successfully to {phone_number}")
            return True
        else:
            print(f"❌ SMS failed: {result.get('error', 'Unknown error')}")
            return False
    
    def _send_via_vonage(self, phone_number, message):
        """Send SMS via Vonage (works internationally)"""
        url = "https://rest.nexmo.com/sms/json"
        data = {
            'api_key': Config.VONAGE_API_KEY,
            'api_secret': Config.VONAGE_API_SECRET,
            'to': phone_number,
            'from': 'Leadership Coach',
            'text': message
        }
        
        response = requests.post(url, data=data)
        result = response.json()
        
        if result.get('messages') and result['messages'][0].get('status') == '0':
            print(f"✅ SMS sent successfully to {phone_number}")
            return True
        else:
            error_msg = result.get('messages', [{}])[0].get('error-text', 'Unknown error')
            print(f"❌ SMS failed: {error_msg}")
            return False
    
    def _send_via_email_sms(self, phone_number, message):
        """Send SMS via Email-to-SMS (FREE method)"""
        try:
            # Convert phone number to email format
            # For US numbers: +1234567890 -> 1234567890@txt.att.net
            clean_number = phone_number.replace('+', '').replace('-', '').replace(' ', '')
            
            # Common US carrier email-to-SMS gateways
            carriers = {
                'att': f'{clean_number}@txt.att.net',
                'verizon': f'{clean_number}@vtext.com',
                'tmobile': f'{clean_number}@tmomail.net',
                'sprint': f'{clean_number}@messaging.sprintpcs.com'
            }
            
            # Try AT&T first (most common)
            sms_email = carriers['att']
            
            # Create email
            msg = MIMEText(message)
            msg['From'] = Config.EMAIL_FROM
            msg['To'] = sms_email
            msg['Subject'] = 'Leadership Quote'
            
            # Send email
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(Config.EMAIL_FROM, Config.EMAIL_PASSWORD)
            server.send_message(msg)
            server.quit()
            
            print(f"✅ SMS sent successfully to {phone_number} via email")
            print(f"📧 Sent to: {sms_email}")
            return True
            
        except Exception as e:
            print(f"❌ Email-to-SMS failed: {e}")
            print("💡 Make sure you have:")
            print("   - Gmail App Password (not regular password)")
            print("   - 2-Factor Authentication enabled")
            return False
    
    def send_email(self, email_address, message):
        """Send email directly to email address"""
        try:
            # Create email
            msg = MIMEText(message)
            msg['From'] = Config.EMAIL_FROM
            msg['To'] = email_address
            msg['Subject'] = '🌟 Your Daily Leadership Quote'
            
            # Send email
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(Config.EMAIL_FROM, Config.EMAIL_PASSWORD)
            server.send_message(msg)
            server.quit()
            
            print(f"✅ Email sent successfully to {email_address}")
            return True
            
        except Exception as e:
            print(f"❌ Email failed: {e}")
            print("💡 Make sure you have:")
            print("   - Gmail App Password (not regular password)")
            print("   - 2-Factor Authentication enabled")
            return False