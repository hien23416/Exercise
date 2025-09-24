import pandas as pd

df = pd.read_csv("../datasets/SalesTransactions.txt",
                 sep='\t')
print(df)