-- Rollback rebuilds status from the reduced status_code domain.
ALTER TABLE items ADD COLUMN status TEXT NOT NULL DEFAULT 'active';
UPDATE items SET status = 'inactive' WHERE status_code = 'INACTIVE';
ALTER TABLE items DROP COLUMN status_code;
