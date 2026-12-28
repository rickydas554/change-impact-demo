BEGIN;
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_items_status_code
    ON items (status_code);
COMMIT;
