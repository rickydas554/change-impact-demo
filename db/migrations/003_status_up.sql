-- Expand, backfill, then contract the legacy status field.
ALTER TABLE items ADD COLUMN status_code TEXT;
UPDATE items
SET status_code = CASE status
  WHEN 'active' THEN 'ACTIVE'
  WHEN 'inactive' THEN 'INACTIVE'
  ELSE 'UNKNOWN'
END
WHERE status_code IS NULL;
ALTER TABLE items ALTER COLUMN status_code SET NOT NULL;
ALTER TABLE items DROP COLUMN status;
