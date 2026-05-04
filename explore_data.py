import pandas as pd

df = pd.read_csv("sales_data.csv")

print(df.head())

print(df.info())
print(df.describe())
print(df["region"].value_counts())

print(df.groupby("region")["revenue"].mean())
print(df.groupby("campaign_name")[["revenue", "campaign_cost"]].mean())

df["roi"] = df["revenue"] / df["campaign_cost"]

print(df.groupby("campaign_name")[["revenue", "campaign_cost", "roi"]].mean())
print(df.groupby("customer_type")["revenue"].mean())