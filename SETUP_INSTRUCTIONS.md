# 🚀 Leadership Coach App - Setup Instructions

## Step 1: Install Dependencies

You have two options:

### Option A: Smart Installer (Recommended)
```bash
python install_deps.py
```

### Option B: Manual Installation
```bash
pip install -r requirements.txt
```

## Step 2: Create .env File

Create a file called `.env` in this directory with your configuration:

```bash
# Required settings
OPENAI_API_KEY=your_openai_api_key_here
YOUR_PHONE_NUMBER=+1234567890

# SMS Provider (choose one)
SMS_PROVIDER=textbelt

# For TextBelt (recommended - $0.05 per SMS)
TEXTBELT_API_KEY=your_textbelt_key

# For Vonage ($0.0055 per SMS)
# VONAGE_API_KEY=your_vonage_key
# VONAGE_API_SECRET=your_vonage_secret

# For AWS SNS ($0.00645 per SMS)
# AWS_ACCESS_KEY=your_aws_key
# AWS_SECRET_KEY=your_aws_secret

# For FREE Email-to-SMS ($0.00)
# EMAIL_FROM=your_email@gmail.com
# EMAIL_PASSWORD=your_app_password

# For Twilio ($0.0075 per SMS)
# TWILIO_ACCOUNT_SID=your_twilio_sid
# TWILIO_AUTH_TOKEN=your_twilio_token
# TWILIO_PHONE_NUMBER=your_twilio_number

# Optional
QUOTE_TIME=08:00
```

## Step 3: Run the App

```bash
python run_app.py
```

## Cost-Effective SMS Options

1. **TextBelt**: $0.05 per SMS (one-time payment)
2. **Vonage**: $0.0055 per SMS
3. **AWS SNS**: $0.00645 per SMS
4. **FREE**: $0.00 (email-to-SMS, limited carriers)
5. **Twilio**: $0.0075 per SMS

## Quick Start with TextBelt

1. Get API key from: https://textbelt.com/
2. Create `.env` file with:
   ```
   OPENAI_API_KEY=your_key
   SMS_PROVIDER=textbelt
   TEXTBELT_API_KEY=your_textbelt_key
   YOUR_PHONE_NUMBER=+1234567890
   ```
3. Run: `python install_deps.py`
4. Run: `python run_app.py`

## Need Help?

- Check the logs in `leadership_coach.log`
- Verify your `.env` file configuration
- Test SMS: `python -c "from sms_service import SMSService; SMSService().test_sms()"`
