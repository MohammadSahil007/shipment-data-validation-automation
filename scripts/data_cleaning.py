import pandas as pd

df = pd.read_csv("../data/raw_shipments.csv")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing delivery timestamps
df["delivery_time"] = df["delivery_time"].fillna("N/A")

df.to_csv("../data/cleaned_shipments.csv", index=False)

print("Data cleaning completed successfully.")
