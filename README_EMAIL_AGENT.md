# Email Agent - Bulk Email Sender from Excel

A Python-based email automation tool that sends personalized bulk emails to customers from an Excel file.

## 📋 Table of Contents
- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Examples](#usage-examples)
- [Configuration](#configuration)
- [Documentation](#documentation)
- [Security](#security)

## ✨ Features

- 📊 **Excel Integration**: Read customer data directly from Excel files
- 🎨 **Personalization**: Use placeholders like {Name}, {Company} in templates
- 📧 **HTML Support**: Send rich HTML formatted emails
- 📎 **Attachments**: Attach files to your emails
- ⏱️ **Rate Limiting**: Automatic delays to prevent spam flags
- 🧪 **Test Mode**: Preview emails without actually sending
- 📈 **Reporting**: Detailed success/failure reports
- 🛡️ **Error Handling**: Robust error handling and recovery
- 🔄 **Batch Processing**: Send to hundreds of recipients
- 📝 **Logging**: Track all sent emails

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Install Dependencies
```bash
pip install pandas openpyxl
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

## ⚡ Quick Start

### 1. Create Sample Excel File
```bash
python create_sample_excel.py
```

This creates `sample_customers.xlsx` with test data.

### 2. Configure Your Email Settings

Edit `simple_email_example.py`:
```python
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@gmail.com"
SENDER_PASSWORD = "your-app-password"
```

### 3. Run in Test Mode
```bash
python simple_email_example.py
```

### 4. Send Real Emails
Change `test_mode=True` to `test_mode=False` in the script.

## 📖 Usage Examples

### Basic Usage
```python
from email_agent import EmailAgent

# Initialize
agent = EmailAgent(
    smtp_server="smtp.gmail.com",
    smtp_port=587,
    sender_email="you@gmail.com",
    sender_password="your-app-password"
)

# Send emails
result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template="Hello {Name}!",
    body_template="Dear {Name}, welcome to {Company}!",
    test_mode=True
)
```

### With HTML Template
```python
html_body = """
<html>
<body>
    <h1>Hello {Name}!</h1>
    <p>Thank you for choosing <strong>{Product}</strong></p>
    <p>Best regards,<br>The Team</p>
</body>
</html>
"""

result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template="Welcome {Name}!",
    body_template=html_body,
    from_name="My Company",
    test_mode=False
)
```

### With Attachment
```python
result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template="Your Invoice",
    body_template="Please find attached invoice.",
    attachment_path="invoice.pdf",
    test_mode=False
)
```

### Custom Delay
```python
result = agent.send_bulk_emails(
    excel_file='customers.xlsx',
    subject_template="Newsletter",
    body_template="Monthly updates...",
    delay=3,  # 3 seconds between emails
    test_mode=False
)
```

## ⚙️ Configuration

### Email Provider Settings

#### Gmail
```python
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
# Use App Password: https://myaccount.google.com/apppasswords
```

#### Outlook/Hotmail
```python
SMTP_SERVER = "smtp-mail.outlook.com"
SMTP_PORT = 587
```

#### Yahoo
```python
SMTP_SERVER = "smtp.mail.yahoo.com"
SMTP_PORT = 587
# Use App Password from Yahoo account settings
```

#### Office 365
```python
SMTP_SERVER = "smtp.office365.com"
SMTP_PORT = 587
```

### Excel File Format

Required column:
- **Email**: Recipient email address

Optional columns (for personalization):
- **Name**: Recipient name
- **Company**: Company name
- **Product**: Product/service name
- Any other custom fields

Example:
```
| Name       | Email                  | Company      | Product      |
|------------|------------------------|--------------|--------------|
| John Doe   | john@example.com       | Acme Corp    | Premium Plan |
| Jane Smith | jane@example.com       | Tech Inc     | Basic Plan   |
```

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)**: Get started in 5 minutes
- **[EMAIL_SETUP_GUIDE.md](EMAIL_SETUP_GUIDE.md)**: Comprehensive setup guide
- **[email_agent.py](email_agent.py)**: Main script with detailed comments

## 🔒 Security

### Best Practices

1. **Never hardcode passwords**
   ```python
   import os
   password = os.environ.get('EMAIL_PASSWORD')
   ```

2. **Use App Passwords**
   - Gmail: Generate at https://myaccount.google.com/apppasswords
   - Yahoo: Generate from account settings
   - Never use your main account password

3. **Add to .gitignore**
   ```
   *.env
   config.py
   credentials.json
   ```

4. **Environment Variables**
   ```bash
   export EMAIL_PASSWORD="your-app-password"
   export SENDER_EMAIL="your-email@gmail.com"
   ```

5. **Rotate Passwords Regularly**

## 📊 Features in Detail

### Test Mode
Preview emails without sending:
```python
result = agent.send_bulk_emails(..., test_mode=True)
```

Output shows:
- Email recipients
- Subject lines
- Body previews
- No actual emails sent

### Rate Limiting
Automatic delays prevent spam flags:
```python
result = agent.send_bulk_emails(..., delay=2)  # 2 seconds
```

### Error Handling
Continues even if some emails fail:
```python
result = agent.send_bulk_emails(...)
print(f"Sent: {result['sent']}")
print(f"Failed: {result['failed']}")
print(f"Failed emails: {result['failed_emails']}")
```

### Personalization
Use any Excel column in templates:
```python
subject = "Hi {Name}, special offer for {Company}!"
body = "Dear {Name}, your {Product} subscription..."
```

## 🎯 Use Cases

1. **Marketing Campaigns**: Send promotional emails
2. **Newsletters**: Monthly updates to subscribers
3. **Invoices**: Send payment reminders with PDF
4. **Welcome Emails**: Onboard new customers
5. **Event Invitations**: Invite to webinars/events
6. **Surveys**: Request customer feedback
7. **Product Updates**: Announce new features
8. **Appointment Reminders**: Send calendar invites

## 📈 Email Provider Limits

| Provider | Free Limit | Paid Limit |
|----------|------------|------------|
| Gmail | 500/day | 2000/day (Workspace) |
| Outlook | 300/day | 10,000/day (365) |
| Yahoo | 500/day | - |
| SendGrid | 100/day | Custom |

## 🛠️ Troubleshooting

### Authentication Failed
- Use App Password, not regular password
- Enable 2FA first (for Gmail)
- Check email/password spelling

### Connection Refused
- Verify SMTP server and port
- Check firewall settings
- Try port 465 (SSL) instead of 587 (TLS)

### Emails in Spam
- Use professional sender name
- Include unsubscribe link
- Personalize content
- Avoid spam trigger words

### Rate Limit Exceeded
- Increase delay between emails
- Send smaller batches
- Wait 24 hours

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional email providers
- Better error messages
- Email templates library
- GUI interface
- Scheduling features

## 📄 License

This project is provided as-is for educational and business use.

## ⚠️ Disclaimer

- Use responsibly and ethically
- Comply with anti-spam laws (CAN-SPAM, GDPR)
- Obtain consent before sending emails
- Include unsubscribe options
- Respect recipient privacy

## 🆘 Support

For issues:
1. Check [QUICKSTART.md](QUICKSTART.md)
2. Review [EMAIL_SETUP_GUIDE.md](EMAIL_SETUP_GUIDE.md)
3. Test with small batch first
4. Verify Excel file format

## 📞 Contact

For questions or feedback, please open an issue or contact the maintainer.

---

**Made with ❤️ for email automation**
