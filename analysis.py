import pandas as pd

data_path = "EQUITY_L.csv"

# Loading and reading the file
df = pd.read_csv(data_path)

print(df.head())

print(df.columns.to_list())

required_symbols = ['5PAISA', 'ABB', 'ABFRL', 'ASIANPAINT']

print(df.loc[df['SYMBOL'].isin(required_symbols), [' ISIN NUMBER', ' FACE VALUE', ' DATE OF LISTING']])