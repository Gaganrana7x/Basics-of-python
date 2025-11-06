"""
Create a sample Excel file with customer data
"""

import pandas as pd

# Sample customer data
customers = {
    'Name': [
        'John Doe',
        'Jane Smith',
        'Bob Johnson',
        'Alice Williams',
        'Charlie Brown',
        'Diana Prince',
        'Edward Norton',
        'Fiona Green'
    ],
    'Email': [
        'john.doe@example.com',
        'jane.smith@example.com',
        'bob.johnson@example.com',
        'alice.williams@example.com',
        'charlie.brown@example.com',
        'diana.prince@example.com',
        'edward.norton@example.com',
        'fiona.green@example.com'
    ],
    'Company': [
        'Acme Corp',
        'Tech Solutions',
        'Global Industries',
        'Startup Inc',
        'Innovation Labs',
        'Digital Ventures',
        'Smart Systems',
        'Future Tech'
    ],
    'Product': [
        'Premium Plan',
        'Basic Plan',
        'Enterprise Plan',
        'Premium Plan',
        'Basic Plan',
        'Enterprise Plan',
        'Premium Plan',
        'Basic Plan'
    ],
    'Amount': [
        299.99,
        99.99,
        999.99,
        299.99,
        99.99,
        999.99,
        299.99,
        99.99
    ]
}

# Create DataFrame
df = pd.DataFrame(customers)

# Save to Excel
output_file = 'sample_customers.xlsx'
df.to_excel(output_file, index=False, sheet_name='Customers')

print(f"✓ Sample Excel file created: {output_file}")
print(f"  Total customers: {len(df)}")
print(f"\nPreview:")
print(df.head())
