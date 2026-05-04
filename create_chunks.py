import pandas as pd

# Load data
df = pd.read_csv("sales_data.csv")

chunks = []

# Convert each row to text
for _, row in df.iterrows():
    text = f"""
    Date: {row['date']}.
    Region: {row['region']}.
    Product: {row['product']}.
    Campaign: {row['campaign_name']} with cost {row['campaign_cost']}.
    Revenue: {row['revenue']}.
    Customer: {row['customer_type']} in segment {row['customer_segment']}.
    Feedback: {row['feedback']}.
    """
    
    chunks.append(text.strip())

# Save chunks
with open("chunks.txt", "w") as f:
    for chunk in chunks:
        f.write(chunk + "\n\n")

print("Chunks created!")