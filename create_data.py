import pandas as pd
import numpy as np

np.random.seed(42)
n = 200

categories = ['Beverages', 'Snacks', 'Dairy', 'Personal Care', 'Household']
regions = ['North', 'South', 'East', 'West']

data = pd.DataFrame({
    'Category': np.random.choice(categories, n),
    'Region': np.random.choice(regions, n),
    'Units_Sold': np.random.randint(10, 500, n),
    'Unit_Price': np.round(np.random.uniform(20, 500, n), 2),
})

data['Sales'] = (data['Units_Sold'] * data['Unit_Price']).round(2)

data.to_csv('sales_data.csv', index=False)
print("Data created successfully!")
print(data.head())