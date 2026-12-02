import pandas as pd

data_path = "EQUITY_L.csv"

# Loading and reading the file
df = pd.read_csv(data_path)

print(df.head())

