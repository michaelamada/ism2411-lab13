import pandas as pd

# EXERCISE 1: 
df = pd.read_csv('data/retail_sales.csv')
print("--- Exercise 1 ---")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:\n", df.dtypes)

# EXERCISE 2: 
south = df[df['region'] == 'South']
print("\n--- Exercise 2 ---")
print("South row count:", len(south))
print(south.head())

# EXERCISE 3: 
print("\n--- Exercise 3 ---")
print(df.sort_values('revenue', ascending=False).head(5))

# EXERCISE 4: 
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("\n--- Exercise 4 ---")
print("Big South row count:", len(big_south))
print(big_south.head())

# EXERCISE 5: 
df['per_unit'] = df['revenue'] / df['quantity']
print("\n--- Exercise 5 ---")
print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())

# EXERCISE 6: 
print("\n--- Exercise 6 ---")
print("Unique regions:", df['region'].unique())
print("Region value counts:\n", df['region'].value_counts())

# EXERCISE 7: 
subset = df[['region', 'product', 'revenue']]
print("\n--- Exercise 7 ---")
print("Subset shape:", subset.shape)

# EXERCISE 8: 
df.to_csv('data/explored.csv', index=False)
print("\n--- Exercise 8 ---")
print("Saved to data/explored.csv")