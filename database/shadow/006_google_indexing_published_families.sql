-- Apply as Production owner before enabling the new analytics writer.
-- NULL denotes historical attempts without recorded family memberships.
ALTER TABLE ontap_shadow.google_indexing_submissions
  ADD COLUMN IF NOT EXISTS published_families text[];
