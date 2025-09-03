import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    # SMS Service Configuration
    SMS_PROVIDER = os.getenv('SMS_PROVIDER', 'textbelt')  # textbelt, vonage, aws, free, twilio
    
    # Twilio Configuration (if using Twilio)
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
    
    # TextBelt Configuration (most cost-effective)
    TEXTBELT_API_KEY = os.getenv('TEXTBELT_API_KEY')
    
    # Vonage Configuration (cheaper than Twilio)
    VONAGE_API_KEY = os.getenv('VONAGE_API_KEY')
    VONAGE_API_SECRET = os.getenv('VONAGE_API_SECRET')
    
    # AWS SNS Configuration
    AWS_ACCESS_KEY = os.getenv('AWS_ACCESS_KEY')
    AWS_SECRET_KEY = os.getenv('AWS_SECRET_KEY')
    AWS_REGION = os.getenv('AWS_REGION', 'us-east-1')
    
    # Email Configuration (for free SMS)
    EMAIL_FROM = os.getenv('EMAIL_FROM')
    EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')
    
    # Your phone number
    YOUR_PHONE_NUMBER = os.getenv('YOUR_PHONE_NUMBER')
    
    # Your email address
    YOUR_EMAIL = os.getenv('YOUR_EMAIL')
    
    # Scheduling
    QUOTE_TIME = os.getenv('QUOTE_TIME', '08:00')
    TIMEZONE = os.getenv('TIMEZONE', 'UTC')
    
    # Validate required environment variables
    @classmethod
    def validate(cls):
        # Always required
        required_vars = ['OPENAI_API_KEY', 'YOUR_PHONE_NUMBER']
        
        # Provider-specific requirements
        provider = cls.SMS_PROVIDER
        if provider == 'twilio':
            required_vars.extend(['TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN', 'TWILIO_PHONE_NUMBER'])
        elif provider == 'textbelt':
            required_vars.append('TEXTBELT_API_KEY')
        elif provider == 'vonage':
            required_vars.extend(['VONAGE_API_KEY', 'VONAGE_API_SECRET'])
        elif provider == 'aws':
            required_vars.extend(['AWS_ACCESS_KEY', 'AWS_SECRET_KEY'])
        elif provider == 'free':
            required_vars.extend(['EMAIL_FROM', 'EMAIL_PASSWORD'])
        
        missing_vars = []
        for var in required_vars:
            if not getattr(cls, var):
                missing_vars.append(var)
        
        if missing_vars:
            raise ValueError(f"Missing required environment variables for {provider}: {', '.join(missing_vars)}")
        
        return True
