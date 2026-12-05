# Reflection Questions
#1. If I use a boolean filter I am able to choose rows depending on a certain condition. It is great if I want to find every sale from the South in the data set.
#2. df["revenue"] will return a single column as a Series, while df[["revenue"]] will return a DataFrame. This is important depending on if I want to work with several columns or just keep the DataFrame format.
#3. I'd tell my colleague that pandas are better than Excel mainly because it can analyze and work through things much faster than Excel, which takes a lot longer and time is money.

print ("--- Exercise 1 ---")
import pandas as pd

# Load the retail sales data
df = pd.read_csv('data/retail_sales.csv')

# Print the first 5 rows
print(df.head())

# Print the number of rows and columns
print(df.shape)

# Print the column names
print(df.columns.tolist())

# Print the data types
print(df.dtypes)

print("--- Exercise 2 ---")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

print("--- Exercise 3 ---")

top5= df.sort_values('revenue', ascending=False).head(5)

print(top5)

print("--- Exercise 4 ---")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

print("--- Exercise 5 ---")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())

print(df['per_unit'].mean())

print("--- Exercise 6 ---")

print(df['region'].unique())

print(df['region'].value_counts())

print("--- Exercise 7 ---")

selected = df[['region', 'product', 'revenue']]

print(selected.shape)

print("--- Exercise 8 ---")

df.to_csv('data/explored.csv', index=False)

print("File saved successfully!")