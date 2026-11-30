# Self-Assessment
# 1.
# A boolean filter checks every row against a condition and only keeps the rows where the condition is True.
# For example, `df[df['region'] == 'South']` keeps only the rows where the region is South.
# 2.
# `df["revenue"]` returns a Series, which is a single column of values.
# `df[["revenue"]]` returns a DataFrame that has just one column.
# The distinction matters when a function expects a DataFrame, or when you want to keep the column name and table format.
# 3.
# The most compelling reason is that pandas can repeat the exact same analysis on thousands of rows in seconds with code that is easy to rerun and share.
# In Excel you would have to redo the filters and formulas by hand every time the data changes.

import pandas as pd

#Exercise 1
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#Exercise 2
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

#Exercise 3
top5 = df.sort_values('revenue', ascending=False).head(5)
print(top5)

#Exercise 4
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

#Exercise 5
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

#Exercise 6
print(df['region'].unique())
print(df['region'].value_counts())

#Exercise 7
subset = df[['region', 'product', 'revenue']]
print(subset.shape)

#Exercise 8
df.to_csv('data/explored.csv', index=False)
print("Saved data/explored.csv")
