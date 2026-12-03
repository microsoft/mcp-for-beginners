-- Synthetic data only. Run as the dedicated database provisioning superuser.
BEGIN;
INSERT INTO retail.stores VALUES ('seattle', 'Seattle'), ('redmond', 'Redmond');
INSERT INTO retail.products VALUES
('seattle', 1, 'Rain jacket', 'Waterproof jacket for outdoor work', 80, 10),
('seattle', 2, 'Work boots', 'Waterproof boots for garden work', 90, 12),
('redmond', 1, 'Garden gloves', 'Protective gloves for gardening', 12, 30);
INSERT INTO retail.customers VALUES
('seattle', 1, 'Synthetic Seattle customer'), ('redmond', 1, 'Synthetic Redmond customer');
INSERT INTO retail.sales VALUES
('seattle', 1, 1, '2026-06-01'), ('redmond', 1, 1, '2026-06-01');
INSERT INTO retail.sale_items VALUES
('seattle', 1, 1, 2, 80), ('redmond', 1, 1, 3, 12);
COMMIT;
