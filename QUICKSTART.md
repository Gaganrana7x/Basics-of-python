# Quick Start Guide - Email Agent

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install pandas openpyxl
```

### Step 2: Create Sample Excel File (Already Done!)
A sample file `sample_customers.xlsx` has been created with 8 test customers.

### Step 3: Test the Email Agent

#### Option A: Interactive Mode (Recommended for First Time)
```bash
python email_agent.py
```
Follow the prompts to configure your email settings.

#### Option B: Quick Test with Script
1. Edit `simple_email_example.py`
2. Update these lines:
   ```python
   SENDER_EMAIL = "your-email@gmail.com"
   SENDER_PASSWORD = "your-app-password"
   ```
3. Run:
   ```bash
   python simple_email_example.py
   ```

### Step 4: Understanding the Output

When you run in **test mode** (recommended first), you'll see:
```
============================================================
Starting bulk email send to 8 recipients
Test Mode: ON (emails will NOT be sent)
============================================================

[1/8] Sending to: john.doe@example.com
  Subject: Hello John Doe, Special Offer for Acme Corp!
  Body preview: <html>...
  ✓ Test mode - email not sent

[2/8] Sending to: jane.smith@example.com
  ...
```

### Step 5: Send Real Emails

Once you're satisfied with the test:
1. Change `test_mode=True` to `test_mode=False`
2. Run the script again
3. Emails will be sent!

## 📧 Gmail Setup (Most Common)

### Get Your App Password:
1. Go to: https://myaccount.google.com/apppasswords
2. Sign in to your Google Account
3. Select "Mail" and your device
4. Click "Generate"
5. Copy the 16-character password
6. Use this password in the script (NOT your regular Gmail password)

### Settings:
```python
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@gmail.com"
SENDER_PASSWORD = "xxxx xxxx xxxx xxxx"  # App password
```

## 📊 Excel File Format

Your Excel file should have these columns:

| Column Name | Required | Description |
|-------------|----------|-------------|
| Email       | ✅ Yes   | Customer email address |
| Name        | ❌ No    | Customer name (for personalization) |
| Company     | ❌ No    | Company name |
| Product     | ❌ No    | Product/service name |
| *Any other* | ❌ No    | Any custom field you want |

## 🎨 Customizing Email Templates

### Simple Text Template:
```python
subject = "Hello {Name}!"
body = "Dear {Name}, thank you for choosing {Product}."
```

### HTML Template:
```python
body = """
<html>
<body>
    <h1>Hello {Name}!</h1>
    <p>Your company: <strong>{Company}</strong></p>
    <p>Your product: <strong>{Product}</strong></p>
</body>
</html>
"""
```

## ⚙️ Common Configurations

### Gmail
```python
agent = EmailAgent("smtp.gmail.com", 587, "you@gmail.com", "app-password")
```

### Outlook/Hotmail
```python
agent = EmailAgent("smtp-mail.outlook.com", 587, "you@outlook.com", "password")
```

### Yahoo
```python
agent = EmailAgent("smtp.mail.yahoo.com", 587, "you@yahoo.com", "app-password")
```

## 🛡️ Safety Features

1. **Test Mode**: Preview emails without sending
2. **Rate Limiting**: Automatic delay between emails
3. **Error Handling**: Continues even if some emails fail
4. **Summary Report**: Shows success/failure counts
5. **Failed Email List**: Track which emails didn't send

## 📝 Example Use Cases

### 1. Welcome Email
```python
subject = "Welcome to {Company}, {Name}!"
body = "Thank you for signing up for {Product}!"
```

### 2. Invoice Reminder
```python
subject = "Invoice Reminder - ${Amount} Due"
body = "Dear {Name}, your invoice of ${Amount} is due..."
```

### 3. Newsletter
```python
subject = "Monthly Newsletter - {Month}"
body = "Hi {Name}, here's what's new at {Company}..."
```

### 4. Event Invitation
```python
subject = "{Name}, You're Invited to Our Webinar!"
body = "Join us for an exclusive webinar about {Product}..."
```

## 🔧 Troubleshooting

### "Authentication Failed"
- ✅ Use App Password for Gmail (not regular password)
- ✅ Enable 2FA first, then generate app password
- ✅ Check email and password are correct

### "Connection Refused"
- ✅ Check SMTP server and port
- ✅ Try port 465 instead of 587
- ✅ Check firewall settings

### "Emails Going to Spam"
- ✅ Use professional "From" name
- ✅ Add unsubscribe link
- ✅ Personalize content
- ✅ Don't use all caps or excessive punctuation

### "Rate Limit Exceeded"
- ✅ Increase delay between emails
- ✅ Send smaller batches
- ✅ Check provider's daily limits

## 📚 Next Steps

1. ✅ Read the full guide: `EMAIL_SETUP_GUIDE.md`
2. ✅ Customize email templates
3. ✅ Prepare your customer Excel file
4. ✅ Test with a small batch first
5. ✅ Monitor results and adjust

## 💡 Pro Tips

1. **Always test first** with `test_mode=True`
2. **Start small** - send to 5-10 people first
3. **Personalize** - use customer names and data
4. **Be respectful** - include unsubscribe option
5. **Monitor** - check spam reports and bounces
6. **Comply** - follow GDPR, CAN-SPAM laws

## 🆘 Need Help?

Check these files:
- `EMAIL_SETUP_GUIDE.md` - Detailed setup instructions
- `email_agent.py` - Main script with comments
- `simple_email_example.py` - Working example

## ⚠️ Important Reminders

- 🔒 Never commit passwords to Git
- 📊 Keep your email list clean and updated
- ⏱️ Respect rate limits
- 📧 Test emails before bulk sending
- 🎯 Personalize for better engagement
- 📝 Track results and improve

---

**Ready to send your first bulk email?** Start with test mode! 🚀
