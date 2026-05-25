import pandas as pd

sales = {
    'Product': ['Laptop', 'Phone', 'Tablet', 'Laptop', 'Phone'],
    'Sales': [50000, 30000, 20000, 45000, 25000]
}

df = pd.DataFrame(sales)

print("Sales Data")
print(df)

print("\nTotal Sales")
print(df['Sales'].sum())

print("\nAverage Sales")
print(df['Sales'].mean())

print("\nProduct Wise Sales")
print(df.groupby('Product')['Sales'].sum())

print("\nHighest Selling Product")
print(df.groupby('Product')['Sales'].sum().idxmax())