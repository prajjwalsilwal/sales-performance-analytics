"""
Sales Dataset Generator
Generates a synthetic dataset of 10,000+ sales transactions
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
NUM_TRANSACTIONS = 12000  # 10,000+ transactions
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2024, 12, 31)

# Define regions
REGIONS = ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'Middle East & Africa']

# Define product categories
PRODUCT_CATEGORIES = [
    'Electronics', 'Clothing', 'Food & Beverages', 'Home & Garden',
    'Sports & Outdoors', 'Books', 'Toys & Games', 'Health & Beauty',
    'Automotive', 'Office Supplies'
]

# Generate transaction IDs
transaction_ids = [f'TXN-{i:06d}' for i in range(1, NUM_TRANSACTIONS + 1)]

# Generate dates
date_range = (END_DATE - START_DATE).days
dates = [START_DATE + timedelta(days=random.randint(0, date_range)) for _ in range(NUM_TRANSACTIONS)]
dates = sorted(dates)  # Sort by date for realistic progression

# Generate regions (with some weighting for realism)
region_weights = [0.35, 0.30, 0.20, 0.10, 0.05]  # North America and Europe more common
regions = np.random.choice(REGIONS, size=NUM_TRANSACTIONS, p=region_weights)

# Generate product categories
product_categories = np.random.choice(PRODUCT_CATEGORIES, size=NUM_TRANSACTIONS)

# Generate units sold (realistic distribution)
units_sold = np.random.lognormal(mean=2.5, sigma=1.2, size=NUM_TRANSACTIONS).astype(int)
units_sold = np.clip(units_sold, 1, 500)  # Cap at reasonable maximum

# Generate unit prices (varies by product category)
unit_price_base = {
    'Electronics': (50, 2000),
    'Clothing': (10, 200),
    'Food & Beverages': (2, 50),
    'Home & Garden': (15, 500),
    'Sports & Outdoors': (20, 800),
    'Books': (5, 50),
    'Toys & Games': (10, 150),
    'Health & Beauty': (5, 100),
    'Automotive': (30, 1500),
    'Office Supplies': (3, 200)
}

unit_prices = []
for category in product_categories:
    min_price, max_price = unit_price_base[category]
    price = np.random.uniform(min_price, max_price)
    unit_prices.append(round(price, 2))

unit_prices = np.array(unit_prices)

# Calculate revenue
revenue = units_sold * unit_prices

# Calculate cost (with realistic margins by category)
margin_by_category = {
    'Electronics': 0.25,  # 25% margin
    'Clothing': 0.40,
    'Food & Beverages': 0.30,
    'Home & Garden': 0.35,
    'Sports & Outdoors': 0.30,
    'Books': 0.35,
    'Toys & Games': 0.40,
    'Health & Beauty': 0.45,
    'Automotive': 0.20,
    'Office Supplies': 0.35
}

costs = []
for i, category in enumerate(product_categories):
    margin = margin_by_category[category]
    # Add some variance to margins
    actual_margin = margin + np.random.uniform(-0.05, 0.05)
    actual_margin = max(0.10, min(0.50, actual_margin))  # Keep between 10-50%
    cost = revenue[i] * (1 - actual_margin)
    costs.append(round(cost, 2))

costs = np.array(costs)

# Calculate profit
profit = revenue - costs

# Create DataFrame
df = pd.DataFrame({
    'transaction_id': transaction_ids,
    'date': dates,
    'region': regions,
    'product_category': product_categories,
    'units_sold': units_sold,
    'unit_price': unit_prices,
    'revenue': revenue,
    'cost': costs,
    'profit': profit
})

# Round revenue and profit to 2 decimal places
df['revenue'] = df['revenue'].round(2)
df['profit'] = df['profit'].round(2)

# Save to CSV
df.to_csv('sales_data.csv', index=False)

print(f"Dataset generated successfully!")
print(f"Total transactions: {len(df):,}")
print(f"Date range: {df['date'].min()} to {df['date'].max()}")
print(f"Total revenue: ${df['revenue'].sum():,.2f}")
print(f"Total profit: ${df['profit'].sum():,.2f}")
print(f"File saved as: sales_data.csv")

