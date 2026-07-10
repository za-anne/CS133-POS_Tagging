import pandas as pd
add = pd.read_csv("additional-english.csv")
add.columns = add.columns.str.strip()
print(add.columns.tolist())