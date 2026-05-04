import pandas as pd

# Load data
df = pd.read_csv("sales_data.csv")

# Group by region + campaign
grouped = df.groupby(["region", "campaign_name"])["revenue"].mean().reset_index()

print("\nAverage Revenue by Region and Campaign:\n")
print(grouped)

# Ask user input
region = input("\nEnter region (West/East/North/South): ")

# Filter for that region
region_data = grouped[grouped["region"] == region]

# Find best campaign
best = region_data.sort_values(by="revenue", ascending=False).iloc[0]

print("\nPrediction:\n")
print(f"Best campaign for {region} is {best['campaign_name']} with avg revenue {best['revenue']:.2f}")