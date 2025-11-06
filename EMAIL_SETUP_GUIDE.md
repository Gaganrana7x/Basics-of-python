# Email Agent Setup Guide

## Overview
This Email Agent allows you to send bulk personalized emails to customers from an Excel file.

## Features
- ✅ Read customer data from Excel files
- ✅ Personalize emails with customer data (name, company, etc.)
- ✅ Support for HTML email templates
- ✅ Attach files to emails
- ✅ Rate limiting (delay between emails)
- ✅ Test mode (preview without sending)
- ✅ Error handling and reporting
- ✅ Send summary with success/failure counts

## Installation

### 1. Install Required Packages
```bash
pip install pandas openpyxl
```

### 2. Prepare Your Excel File
Create an Excel file with customer data. Required column:
- **Email**: Customer email address (required)

Optional columns (can be used in templates):
- **Name**: Customer name
- **Company**: Company name
- **Product**: Product/service name
- Any other custom fields you want to use

Example Excel structure:
```
| Name       | Email                    | Company          | Product        |
|------------|--------------------------|------------------|----------------|
| John Doe   | john.doe@example.com     | Acme Corp        | Premium Plan   |
| Jane Smith | jane.smith@example.com   | Tech Solutions   | Basic Plan     |
```

## Email Provider Setup

### Gmail Setup
1. Enable 2-Factor Authentication in your Google Account
2. Generate an App Password:
   - Go to: https://myaccount.google.com/apppasswords
   - Select "Mail" and your device
   - Copy the generated 16-character password
3. Use these settings:
   - SMTP Server: `smtp.gmail.com`
   - Port: `587`
   - Email: Your Gmail address
   - Password: The app password (not your regular password)

### Outlook/Hotmail Setup
- SMTP Server: `smtp-mail.outlook.com`
- Port: `587`
- Email: Your Outlook/Hotmail address
- Password: Your account password

### Yahoo Mail Setup
- SMTP Server: `smtp.mail.yahoo.com`
- Port: `587`
- Email: Your Yahoo email address
- Password: App password (generate from Yahoo account settings)

### Other Providers
- **Office 365**: `smtp.office365.com`, port 587
- **SendGrid**: `smtp.sendgrid.net`, port 587
- **Mailgun**: `smtp.mailgun.org`, port 587

## Usage

### Method 1: Interactive Mode
Run the main script and follow the prompts:
```bash
python email_agent.py
```

### Method 2: Python Script
Create a custom script:

```python
from email_agent import EmailAgent

# Initialize agent
agent = EmailAgent(
    smtp_server="smtp.gmail.com",
    smtp_port=587,
    sender_email="your-email@gmail.com",
    sender_password="your-app-password"
)

# Define email templates
subject = "Hello {Name}!"
body = """
<html>
<body>
    <h2>Dear {Name},</h2>
    <p>Thank you for being a customer at {Company}!</p>
    <p>Best regards,<br>The Team</p>
</body>
</html>
"""

# Send emails
result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template=subject,
    body_template=body,
    from_name="Your Company",
    delay=2,
    test_mode=True  # Set to False to actually send
)
```

### Method 3: Use the Simple Example
1. Edit `simple_email_example.py` with your credentials
2. Run: `python simple_email_example.py`

## Email Templates

### Using Placeholders
Use `{ColumnName}` to insert data from Excel columns:

```python
subject = "Hello {Name}, special offer for {Company}!"

body = """
Dear {Name},

We noticed you're using our {Product}.
Your email: {Email}
Your company: {Company}

Best regards,
The Team
"""
```

### HTML Templates
You can use HTML for rich formatting:

```python
body = """
<html>
<body style="font-family: Arial, sans-serif;">
    <div style="background-color: #f0f0f0; padding: 20px;">
        <h1 style="color: #333;">Hello {Name}!</h1>
        <p>Welcome to our service.</p>
        <a href="https://example.com" style="background-color: #007bff; 
           color: white; padding: 10px 20px; text-decoration: none;">
            Click Here
        </a>
    </div>
</body>
</html>
"""
```

## Best Practices

### 1. Always Test First
- Set `test_mode=True` to preview emails without sending
- Send to yourself first to check formatting

### 2. Rate Limiting
- Use `delay` parameter (recommended: 1-2 seconds)
- Prevents being flagged as spam
- Respects email provider limits

### 3. Email Provider Limits
- **Gmail**: 500 emails/day (free), 2000/day (Google Workspace)
- **Outlook**: 300 emails/day
- **Yahoo**: 500 emails/day

### 4. Avoid Spam Filters
- Use a professional "From" name
- Include unsubscribe link
- Don't use all caps or excessive punctuation
- Personalize content
- Maintain a clean email list

### 5. Data Privacy
- Never commit credentials to version control
- Use environment variables for sensitive data
- Comply with GDPR/CAN-SPAM regulations

## Troubleshooting

### "Authentication Failed"
- Check email and password are correct
- For Gmail, use App Password, not regular password
- Enable "Less secure app access" if needed

### "Connection Refused"
- Check SMTP server and port are correct
- Check firewall/antivirus settings
- Try different port (465 for SSL)

### "Rate Limit Exceeded"
- Increase delay between emails
- Reduce number of emails per batch
- Wait 24 hours and try again

### "Email Not Received"
- Check spam/junk folder
- Verify recipient email address
- Check email provider's sending limits

## Advanced Features

### Adding Attachments
```python
result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template=subject,
    body_template=body,
    attachment_path='document.pdf',  # Add attachment
    test_mode=False
)
```

### Using Different Excel Sheets
```python
result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template=subject,
    body_template=body,
    sheet_name='Sheet2',  # Or use sheet index: 1
    test_mode=False
)
```

### Custom Delay
```python
result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template=subject,
    body_template=body,
    delay=5,  # Wait 5 seconds between emails
    test_mode=False
)
```

## Example Use Cases

### 1. Newsletter
Send monthly newsletter to all customers

### 2. Product Updates
Notify customers about new features

### 3. Promotional Campaigns
Send special offers and discounts

### 4. Event Invitations
Invite customers to webinars or events

### 5. Payment Reminders
Send invoice reminders (with PDF attachment)

### 6. Welcome Emails
Onboard new customers

### 7. Survey Requests
Request feedback from customers

## Security Notes

⚠️ **Important Security Considerations:**

1. **Never hardcode passwords** in your scripts
2. Use environment variables:
   ```python
   import os
   password = os.environ.get('EMAIL_PASSWORD')
   ```
3. Add credentials file to `.gitignore`
4. Use app-specific passwords when available
5. Regularly rotate passwords
6. Monitor sent email logs

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review email provider documentation
3. Test with a small batch first
4. Check Excel file format

## License

This tool is provided as-is for educational and business purposes.
