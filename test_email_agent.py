"""
Test script for Email Agent
This script tests the email agent functionality without sending real emails
"""

from email_agent import EmailAgent
import pandas as pd

def test_excel_reading():
    """Test reading Excel file"""
    print("="*60)
    print("Test 1: Reading Excel File")
    print("="*60)
    
    agent = EmailAgent("smtp.gmail.com", 587, "test@test.com", "password")
    df = agent.read_excel('sample_customers.xlsx')
    
    if df is not None:
        print("✓ Excel file read successfully")
        print(f"  Rows: {len(df)}")
        print(f"  Columns: {', '.join(df.columns.tolist())}")
        print("\nFirst 3 rows:")
        print(df.head(3))
        return True
    else:
        print("✗ Failed to read Excel file")
        return False

def test_personalization():
    """Test message personalization"""
    print("\n" + "="*60)
    print("Test 2: Message Personalization")
    print("="*60)
    
    agent = EmailAgent("smtp.gmail.com", 587, "test@test.com", "password")
    
    template = "Hello {Name}, welcome to {Company}! Your product: {Product}"
    customer_data = {
        'Name': 'John Doe',
        'Company': 'Acme Corp',
        'Product': 'Premium Plan',
        'Email': 'john@example.com'
    }
    
    result = agent.personalize_message(template, customer_data)
    expected = "Hello John Doe, welcome to Acme Corp! Your product: Premium Plan"
    
    if result == expected:
        print("✓ Personalization works correctly")
        print(f"  Template: {template}")
        print(f"  Result: {result}")
        return True
    else:
        print("✗ Personalization failed")
        print(f"  Expected: {expected}")
        print(f"  Got: {result}")
        return False

def test_message_creation():
    """Test email message creation"""
    print("\n" + "="*60)
    print("Test 3: Email Message Creation")
    print("="*60)
    
    agent = EmailAgent("smtp.gmail.com", 587, "test@test.com", "password")
    
    msg = agent.create_message(
        to_email="recipient@example.com",
        subject="Test Subject",
        body="<html><body><h1>Test</h1></body></html>",
        from_name="Test Sender"
    )
    
    if msg:
        print("✓ Email message created successfully")
        print(f"  From: {msg['From']}")
        print(f"  To: {msg['To']}")
        print(f"  Subject: {msg['Subject']}")
        return True
    else:
        print("✗ Failed to create email message")
        return False

def test_bulk_send_test_mode():
    """Test bulk send in test mode"""
    print("\n" + "="*60)
    print("Test 4: Bulk Send (Test Mode)")
    print("="*60)
    
    agent = EmailAgent("smtp.gmail.com", 587, "test@test.com", "password")
    
    subject = "Hello {Name}!"
    body = """
    <html>
    <body>
        <h2>Dear {Name},</h2>
        <p>Welcome to {Company}!</p>
        <p>Your product: {Product}</p>
    </body>
    </html>
    """
    
    result = agent.send_bulk_emails(
        excel_file='sample_customers.xlsx',
        subject_template=subject,
        body_template=body,
        test_mode=True
    )
    
    if result and result['sent'] > 0:
        print("\n✓ Bulk send test completed successfully")
        print(f"  Total: {result['total']}")
        print(f"  Sent: {result['sent']}")
        print(f"  Failed: {result['failed']}")
        return True
    else:
        print("\n✗ Bulk send test failed")
        return False

def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("EMAIL AGENT TEST SUITE")
    print("="*60 + "\n")
    
    tests = [
        test_excel_reading,
        test_personalization,
        test_message_creation,
        test_bulk_send_test_mode
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"\n✗ Test failed with error: {e}")
            results.append(False)
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n✓ All tests passed! Email agent is working correctly.")
    else:
        print("\n✗ Some tests failed. Please check the output above.")
    
    print("="*60 + "\n")

if __name__ == "__main__":
    run_all_tests()
