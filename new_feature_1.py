import pandas as pd

path = "F:/Languages Learning/python/python for ai/data/historic_data.csv"

new_file = pd.read_csv(path, sep='\t')
print(new_file.head())