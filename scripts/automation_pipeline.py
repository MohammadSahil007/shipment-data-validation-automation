import pandas as pd

raw = pd.read_csv("../data/raw_shipments.csv")

validation_rows = []

# Duplicate detection
dupes = raw[raw.duplicated(["shipment_id"], keep=False)]
for idx, row in dupes.iterrows():
    validation_rows.append(["Duplicate", row["shipment_id"], "Duplicate entry detected"])

# Missing delivery time
missing = raw[raw["delivery_time"].isna()]
for idx, row in missing.iterrows():
    validation_rows.append(["Missing Delivery Time", row["shipment_id"], "Delivery timestamp missing"])

# Save validation report
pd.DataFrame(validation_rows, columns=["issue_type","shipment_id","description"]) \
    .to_csv("../data/validation_report.csv", index=False)

# Clean data
cleaned = raw.drop_duplicates()
cleaned["delivery_time"] = cleaned["delivery_time"].fillna("N/A")
cleaned.to_csv("../data/cleaned_shipments.csv", index=False)

print("Automation pipeline completed.")
