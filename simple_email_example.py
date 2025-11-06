"""
Simple example of using the EmailAgent to send bulk emails
"""

from email_agent import EmailAgent

# Configuration
SMTP_SERVER = "smtp.gmail.com"  # Change based on your email provider
SMTP_PORT = 587
SENDER_EMAIL = "your-email@gmail.com"  # Change to your email
SENDER_PASSWORD = "your-app-password"  # Use app password for Gmail
FROM_NAME = "Your Company Name"

# Initialize the email agent
agent = EmailAgent(SMTP_SERVER, SMTP_PORT, SENDER_EMAIL, SENDER_PASSWORD)

# Email templates with placeholders
subject_template = "Hello {Name}, Special Offer for {Company}!"

body_template = """
<html>
<body>
    <h2>Dear {Name},</h2>
    
    <p>We hope this email finds you well!</p>
    
    <p>We're reaching out to <strong>{Company}</strong> with an exclusive offer 
    on our <strong>{Product}</strong>.</p>
    
    <p>As a valued customer, we'd like to offer you a special discount on your 
    next purchase.</p>
    
    <h3>Your Current Plan: {Product}</h3>
    
    <p>If you have any questions, feel free to reply to this email or contact us at 
    support@yourcompany.com</p>
    
    <p>Best regards,<br>
    The Team</p>
    
    <hr>
    <p style="font-size: 10px; color: gray;">
    This email was sent to {Email}. If you wish to unsubscribe, please click here.
    </p>
</body>
</html>
"""

# Send bulk emails
result = agent.send_bulk_emails(
    excel_file='sample_customers.xlsx',
    subject_template=subject_template,
    body_template=body_template,
    from_name=FROM_NAME,
    attachment_path=None,  # Optional: add path to attachment
    delay=2,  # Wait 2 seconds between emails
    test_mode=True  # Set to False to actually send emails
)

# Print results
if result:
    print(f"\n✓ Process completed!")
    print(f"  Sent: {result['sent']}")
    print(f"  Failed: {result['failed']}")
