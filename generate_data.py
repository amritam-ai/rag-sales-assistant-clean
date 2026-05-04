import pandas as pd
import random
from datetime import datetime, timedelta

regions = ["West", "East", "North", "South"]
products = ["Product A", "Product B", "Product C"]

campaigns = {
    "Summer Sale": {"cost": 5000, "multiplier": 1.5},
    "Discount Blast": {"cost": 8000, "multiplier": 0.8},
    "Email Promo": {"cost": 3000, "multiplier": 1.1}
}

customer_types = ["new", "returning"]
segments = ["18-25", "25-34", "35-50", "50+"]
feedback_options = [
    "Great pricing",
    "Average experience",
    "Poor service",
    "Loved the product",
    "Too expensive"
]

data = []

start_date = datetime(2024, 1, 1)

for i in range(200):  # number of rows
    date = start_date + timedelta(days=random.randint(0, 120))
    
    region = random.choice(regions)
    product = random.choice(products)
    campaign_name = random.choice(list(campaigns.keys()))
    
    campaign_info = campaigns[campaign_name]
    campaign_cost = campaign_info["cost"]
    
    base_revenue = random.randint(5000, 20000)
    
    # REGION PATTERN
    if region == "West":
        base_revenue *= 1.4
    elif region == "South":
        base_revenue *= 0.7
    
    # CAMPAIGN PATTERN
    revenue = base_revenue * campaign_info["multiplier"]
    
    customer_type = random.choice(customer_types)
    segment = random.choice(segments)
    feedback = random.choice(feedback_options)
    
    customer_id = f"CUST{random.randint(1000,9999)}"
    
    data.append([
        date.strftime("%Y-%m-%d"),
        region,
        product,
        campaign_name,
        campaign_cost,
        int(revenue),
        customer_id,
        customer_type,
        segment,
        feedback
    ])

columns = [
    "date",
    "region",
    "product",
    "campaign_name",
    "campaign_cost",
    "revenue",
    "customer_id",
    "customer_type",
    "customer_segment",
    "feedback"
]

df = pd.DataFrame(data, columns=columns)

# Save inside data folder
df.to_csv("sales_data.csv", index=False)
print("Dataset created!")