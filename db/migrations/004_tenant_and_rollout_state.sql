-- Fault fixture: the constraint is applied before existing rows are backfilled.
ALTER TABLE items ADD COLUMN tenant_id TEXT NOT NULL;
UPDATE items SET tenant_id = 'default' WHERE tenant_id IS NULL;

-- Fault fixture: removing rollout state breaks rollback to the prior app version.
ALTER TABLE items DROP COLUMN rollout_label;
