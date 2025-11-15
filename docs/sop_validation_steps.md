# SOP — Daily Shipment Data Validation

1. Receive raw shipment file from operations team.
2. Place file inside /data folder as raw_shipments.csv.
3. Run automation_pipeline.py.
4. Review validation_report.csv for:
   - Duplicates
   - Missing timestamps
   - Status mismatches
5. Validate exceptions with operations team.
6. Generate cleaned shipments dataset.
7. Load into Power BI dashboard.
8. Share daily summary with Ops Manager.
