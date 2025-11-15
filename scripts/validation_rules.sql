-- Duplicate shipment check
SELECT shipment_id, COUNT(*) 
FROM shipments 
GROUP BY shipment_id 
HAVING COUNT(*) > 1;

-- Missing delivery timestamp
SELECT * FROM shipments WHERE status='Delivered' AND delivery_time IS NULL;

-- Pending without update
SELECT * FROM shipments WHERE status='Pending' AND delivery_time IS NOT NULL;

-- Future-dated shipments
SELECT * FROM shipments WHERE date > CURRENT_DATE();
