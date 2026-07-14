import pandas as pd
df = pd.read_csv('data.csv')
print('number of rows:', len(df))
print('mean price:', df['price'].mean())
