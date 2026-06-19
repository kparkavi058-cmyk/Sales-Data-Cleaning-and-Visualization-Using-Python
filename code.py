import pandas as pd

df = pd.read_csv("sales_data_sample-selected-columns.csv")

print(df.head())
print(df.info())

print(df.isnull().sum())

print("Duplicates:", df.duplicated().sum())

import matplotlib.pyplot as plt

df['YEAR_ID'].value_counts().plot(kind='bar')
plt.title("Orders by Year")
plt.xlabel("Year")
plt.ylabel("Number of Orders")
plt.show()
import matplotlib.pyplot as plt

df.groupby('YEAR_ID')['SALES'].sum().plot(kind='line')
plt.title("Total Sales by Year")
plt.xlabel("Year")
plt.ylabel("Sales")
plt.show()
