import numpy as np
import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt

df = pd.read_csv(r"D:\Inflation\Data\All_India_Index_Upto_Feb24.csv")

df['Month'] = df['Month'].str.strip()

print(df['Month'].unique())
df['Month'] = df['Month'].replace({'Marcrh': 'March'})
print(df['Month'].unique())

print("Starting Data")
print(df.head())
print("Data information")
print(df.info())
print("Descriptive Analysis")
print(df.describe())

Na_count = df.isna().sum()
print("Total Number of the NA Cells")
print(Na_count)

pivot_table = pd.pivot_table(df,values='General index',index='Month',columns='Year')
print("Pivot Table")
print(pivot_table)
category_table = pd.pivot_table(df,values='General index',index='Month',columns='Vegetables')
sector_pivot = pd.pivot_table(df,values='General index',index='Year',columns='Sector')


inflation = df.groupby('Year')['General index'].mean()
print("Inflation ")
print(inflation)
inflation_percentage_change = inflation.pct_change() * 100
print("Percentage Change in the Inflation over the Years")
print(inflation_percentage_change)

first_year = inflation.loc[2013]
last_year = inflation.loc[2024]

print(last_year)
print(first_year)
overall_pct_change = ((last_year - first_year)/first_year) * 100
print("Overall Percentage chnage in Inflation 2013-2024:")
print(overall_pct_change)

print("Worst and Best Year of inflation")
print(inflation_percentage_change.sort_values(ascending=False))


x1 = [inflation.loc[2013],inflation.loc[2024]]
y1 = ["2013","2024"]

sns.barplot(x=y1,y =x1,legend=x1)
plt.show()

sns.barplot(x=df["Year"],y=df["General index"],data=df,fill=True)
plt.show()


df.groupby("Year")['General index'].mean().plot(figsize=(12,6))
plt.show()

inflation_percentage_change.rolling(window=3).mean().plot()
plt.show()


sns.lineplot(data=df,x='Year',y='General index',hue='Sector')
plt.show()


sns.boxplot(data=df,x='Month',y='General index')
plt.show()

sns.heatmap(pivot_table,cmap="coolwarm")
plt.title("Month Vs Year")
plt.show()

sns.heatmap(category_table,cmap="coolwarm")
plt.title("Vegetable VS Month")
plt.show()

pivot_table.plot(figsize=(12,6))
plt.show()
sector_pivot.plot(figsize=(12,6))
plt.show()


