"""
Email Agent - Send bulk emails to customers from Excel file

This script reads customer data from an Excel file and sends personalized emails
to each customer using SMTP.

Requirements:
- pandas: for reading Excel files
- openpyxl: for Excel file support
- smtplib: for sending emails (built-in)
- email: for email formatting (built-in)

Excel file format should have columns:
- Name: Customer name
- Email: Customer email address
- Subject: Email subject (optional, can use default)
- Message: Custom message or template variables
"""

import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import time
from datetime import datetime


class EmailAgent:
    """Email automation agent for bulk email sending"""
    
    def __init__(self, smtp_server, smtp_port, sender_email, sender_password):
        """
        Initialize the email agent
        
        Args:
            smtp_server (str): SMTP server address (e.g., 'smtp.gmail.com')
            smtp_port (int): SMTP port (e.g., 587 for TLS)
            sender_email (str): Sender's email address
            sender_password (str): Sender's email password or app password
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.sent_count = 0
        self.failed_count = 0
        self.failed_emails = []
        
    def read_excel(self, file_path, sheet_name=0):
        """
        Read customer data from Excel file
        
        Args:
            file_path (str): Path to Excel file
            sheet_name (str/int): Sheet name or index (default: 0)
            
        Returns:
            pandas.DataFrame: Customer data
        """
        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            print(f"✓ Successfully loaded {len(df)} records from {file_path}")
            print(f"  Columns: {', '.join(df.columns.tolist())}")
            return df
        except Exception as e:
            print(f"✗ Error reading Excel file: {e}")
            return None
    
    def create_message(self, to_email, subject, body, from_name=None, attachment_path=None):
        """
        Create email message
        
        Args:
            to_email (str): Recipient email address
            subject (str): Email subject
            body (str): Email body (can be HTML)
            from_name (str): Sender's display name (optional)
            attachment_path (str): Path to attachment file (optional)
            
        Returns:
            MIMEMultipart: Email message object
        """
        msg = MIMEMultipart()
        msg['From'] = f"{from_name} <{self.sender_email}>" if from_name else self.sender_email
        msg['To'] = to_email
        msg['Subject'] = subject
        msg['Date'] = datetime.now().strftime("%a, %d %b %Y %H:%M:%S %z")
        
        # Attach body
        msg.attach(MIMEText(body, 'html'))
        
        # Attach file if provided
        if attachment_path and os.path.exists(attachment_path):
            try:
                with open(attachment_path, 'rb') as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename= {os.path.basename(attachment_path)}'
                    )
                    msg.attach(part)
            except Exception as e:
                print(f"  Warning: Could not attach file {attachment_path}: {e}")
        
        return msg
    
    def send_email(self, to_email, subject, body, from_name=None, attachment_path=None):
        """
        Send a single email
        
        Args:
            to_email (str): Recipient email address
            subject (str): Email subject
            body (str): Email body
            from_name (str): Sender's display name (optional)
            attachment_path (str): Path to attachment (optional)
            
        Returns:
            bool: True if sent successfully, False otherwise
        """
        try:
            msg = self.create_message(to_email, subject, body, from_name, attachment_path)
            
            # Connect to SMTP server
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # Enable TLS encryption
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
            
            return True
        except Exception as e:
            print(f"  ✗ Failed to send to {to_email}: {e}")
            return False
    
    def personalize_message(self, template, customer_data):
        """
        Personalize email message with customer data
        
        Args:
            template (str): Email template with placeholders like {Name}, {Email}, etc.
            customer_data (dict): Customer data dictionary
            
        Returns:
            str: Personalized message
        """
        try:
            return template.format(**customer_data)
        except KeyError as e:
            print(f"  Warning: Missing placeholder {e} in template")
            return template
    
    def send_bulk_emails(self, excel_file, subject_template, body_template, 
                        from_name=None, attachment_path=None, delay=1, 
                        sheet_name=0, test_mode=False):
        """
        Send bulk emails to all customers in Excel file
        
        Args:
            excel_file (str): Path to Excel file
            subject_template (str): Email subject template (can use {Name}, {Email}, etc.)
            body_template (str): Email body template (can use placeholders)
            from_name (str): Sender's display name (optional)
            attachment_path (str): Path to attachment file (optional)
            delay (int): Delay in seconds between emails (default: 1)
            sheet_name (str/int): Excel sheet name or index (default: 0)
            test_mode (bool): If True, only print emails without sending (default: False)
            
        Returns:
            dict: Summary of sent/failed emails
        """
        # Read Excel file
        df = self.read_excel(excel_file, sheet_name)
        if df is None:
            return None
        
        # Validate required columns
        if 'Email' not in df.columns:
            print("✗ Error: Excel file must have 'Email' column")
            return None
        
        # Reset counters
        self.sent_count = 0
        self.failed_count = 0
        self.failed_emails = []
        
        print(f"\n{'='*60}")
        print(f"Starting bulk email send to {len(df)} recipients")
        print(f"Test Mode: {'ON (emails will NOT be sent)' if test_mode else 'OFF'}")
        print(f"{'='*60}\n")
        
        # Send emails
        for index, row in df.iterrows():
            customer_data = row.to_dict()
            
            # Skip if email is missing or invalid
            if pd.isna(customer_data.get('Email')) or not customer_data.get('Email'):
                print(f"[{index+1}/{len(df)}] ⊘ Skipping row {index+1}: No email address")
                self.failed_count += 1
                continue
            
            to_email = str(customer_data['Email']).strip()
            
            # Personalize subject and body
            subject = self.personalize_message(subject_template, customer_data)
            body = self.personalize_message(body_template, customer_data)
            
            print(f"[{index+1}/{len(df)}] Sending to: {to_email}")
            
            if test_mode:
                print(f"  Subject: {subject}")
                print(f"  Body preview: {body[:100]}...")
                print(f"  ✓ Test mode - email not sent")
                self.sent_count += 1
            else:
                # Send email
                success = self.send_email(to_email, subject, body, from_name, attachment_path)
                
                if success:
                    print(f"  ✓ Email sent successfully")
                    self.sent_count += 1
                else:
                    self.failed_count += 1
                    self.failed_emails.append(to_email)
                
                # Delay between emails to avoid rate limiting
                if index < len(df) - 1:  # Don't delay after last email
                    time.sleep(delay)
        
        # Print summary
        print(f"\n{'='*60}")
        print(f"Email Send Summary")
        print(f"{'='*60}")
        print(f"Total recipients: {len(df)}")
        print(f"Successfully sent: {self.sent_count}")
        print(f"Failed: {self.failed_count}")
        
        if self.failed_emails:
            print(f"\nFailed email addresses:")
            for email in self.failed_emails:
                print(f"  - {email}")
        
        print(f"{'='*60}\n")
        
        return {
            'total': len(df),
            'sent': self.sent_count,
            'failed': self.failed_count,
            'failed_emails': self.failed_emails
        }


def main():
    """Example usage of EmailAgent"""
    
    print("="*60)
    print("Email Agent - Bulk Email Sender")
    print("="*60)
    print()
    
    # Configuration
    print("Step 1: Configure SMTP Settings")
    print("-" * 60)
    
    # Example configurations for popular email providers
    print("\nPopular SMTP configurations:")
    print("  Gmail: smtp.gmail.com, port 587")
    print("  Outlook: smtp-mail.outlook.com, port 587")
    print("  Yahoo: smtp.mail.yahoo.com, port 587")
    print()
    
    smtp_server = input("Enter SMTP server (e.g., smtp.gmail.com): ").strip()
    smtp_port = int(input("Enter SMTP port (e.g., 587): ").strip())
    sender_email = input("Enter your email address: ").strip()
    sender_password = input("Enter your email password/app password: ").strip()
    from_name = input("Enter sender name (optional, press Enter to skip): ").strip() or None
    
    # Initialize agent
    agent = EmailAgent(smtp_server, smtp_port, sender_email, sender_password)
    
    print("\n" + "="*60)
    print("Step 2: Configure Email Content")
    print("-" * 60)
    
    # Excel file
    excel_file = input("\nEnter path to Excel file: ").strip()
    
    # Email templates
    print("\nYou can use placeholders like {Name}, {Email}, {Company}, etc.")
    print("These will be replaced with actual values from Excel columns.\n")
    
    subject_template = input("Enter email subject template: ").strip()
    
    print("\nEnter email body template (HTML supported):")
    print("(Type 'END' on a new line when finished)")
    body_lines = []
    while True:
        line = input()
        if line.strip() == 'END':
            break
        body_lines.append(line)
    body_template = '\n'.join(body_lines)
    
    # Optional attachment
    attachment_path = input("\nEnter path to attachment file (optional, press Enter to skip): ").strip() or None
    
    # Delay between emails
    delay = int(input("Enter delay between emails in seconds (default: 1): ").strip() or "1")
    
    # Test mode
    test_mode_input = input("\nRun in test mode? (y/n, default: y): ").strip().lower()
    test_mode = test_mode_input != 'n'
    
    # Send emails
    print("\n" + "="*60)
    print("Step 3: Sending Emails")
    print("-" * 60 + "\n")
    
    result = agent.send_bulk_emails(
        excel_file=excel_file,
        subject_template=subject_template,
        body_template=body_template,
        from_name=from_name,
        attachment_path=attachment_path,
        delay=delay,
        test_mode=test_mode
    )
    
    if result:
        print("\n✓ Bulk email send completed!")
        if test_mode:
            print("\nNote: This was a test run. Set test_mode=False to actually send emails.")


if __name__ == "__main__":
    main()
