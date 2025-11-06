"""
Configuration file example for Email Agent
Copy this file to config.py and fill in your details
Add config.py to .gitignore to keep credentials safe
"""

import os

# Email Configuration
# Option 1: Hardcode (NOT RECOMMENDED for production)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@gmail.com"
SENDER_PASSWORD = "your-app-password"
FROM_NAME = "Your Company Name"

# Option 2: Use environment variables (RECOMMENDED)
# Set these in your terminal:
# export EMAIL_PASSWORD="your-app-password"
# export SENDER_EMAIL="your-email@gmail.com"

# SMTP_SERVER = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
# SMTP_PORT = int(os.environ.get('SMTP_PORT', '587'))
# SENDER_EMAIL = os.environ.get('SENDER_EMAIL')
# SENDER_PASSWORD = os.environ.get('EMAIL_PASSWORD')
# FROM_NAME = os.environ.get('FROM_NAME', 'Your Company')

# Email Provider Presets
EMAIL_PROVIDERS = {
    'gmail': {
        'smtp_server': 'smtp.gmail.com',
        'smtp_port': 587,
        'instructions': 'Use App Password from https://myaccount.google.com/apppasswords'
    },
    'outlook': {
        'smtp_server': 'smtp-mail.outlook.com',
        'smtp_port': 587,
        'instructions': 'Use your regular Outlook password'
    },
    'yahoo': {
        'smtp_server': 'smtp.mail.yahoo.com',
        'smtp_port': 587,
        'instructions': 'Generate App Password from Yahoo account settings'
    },
    'office365': {
        'smtp_server': 'smtp.office365.com',
        'smtp_port': 587,
        'instructions': 'Use your Office 365 credentials'
    }
}

# Email Settings
DEFAULT_DELAY = 2  # Seconds between emails
DEFAULT_TEST_MODE = True  # Always test first!

# File Paths
DEFAULT_EXCEL_FILE = 'sample_customers.xlsx'
DEFAULT_SHEET_NAME = 0  # First sheet

# Email Templates
DEFAULT_SUBJECT = "Hello {Name}!"
DEFAULT_BODY = """
<html>
<body>
    <h2>Dear {Name},</h2>
    <p>Thank you for being a valued customer at <strong>{Company}</strong>.</p>
    <p>We appreciate your business!</p>
    <p>Best regards,<br>The Team</p>
</body>
</html>
"""

# Logging
ENABLE_LOGGING = True
LOG_FILE = 'email_agent.log'
