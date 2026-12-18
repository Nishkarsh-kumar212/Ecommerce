import pandas as pd
df = pd.read_csv('/Users/nishkarshkumar/Desktop/Ecommerce/Data/ecommerce_sales.csv')
# print(df)
print("="*100)
# display the first 5 rows of the dataframe
# print(df.head())
print("="*100)
# display the last 5 rows of the dataframe
# print(df.tail())
print("="*100)
# diplay the number of rows and columns in the dataframe
print("Number of rows and columns:", df.shape)
print("="*100)
# display the column names of the dataframe
print("Column names:", df.columns)  
print("="*100)
# display the data types of each column in the dataframe
print("Data types of each column:\n", df.dtypes)
print("="*100)
# missing values in the dataframe
print("Missing values in the dataframe:\n", df.isnull().sum())
print("="*100)
# Calculate Revenue and create column for it
df['Revenue'] = df["Quantity"] * df["Price"]
print(df)
print("="*100)
