-- Pending owner-approved migration; do not run automatically. No advert descriptions, salary or URLs retained.
CREATE TABLE ontap_shadow.whatjobs_duplicate_decisions (
  feed_run_id uuid NOT NULL REFERENCES ontap_shadow.feed_runs(id),
  provider_id text NOT NULL CHECK (length(provider_id)>0),
  candidate_id text NOT NULL CHECK (candidate_id ~ '^whatjobs-[0-9a-f]{64}$'),
  matched_id text NOT NULL CHECK (length(matched_id)>0),
  matched_source text NOT NULL CHECK (length(matched_source)>0),
  match_type text NOT NULL CHECK (match_type IN ('identity','exact_content','factual','similarity')),
  decision text NOT NULL CHECK (decision IN ('held','review')),
  reason text NOT NULL CHECK (reason IN ('id_collision_held','exact_content_held','possible_factual_match_held','strong_same_employer_content_match','possible_match_review','same_supplier_template_held')),
  similarity_score double precision CHECK (similarity_score BETWEEN 0 AND 1),
  created_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (feed_run_id,candidate_id),
  CHECK ((match_type='similarity' AND similarity_score IS NOT NULL AND ((decision='review' AND reason IN ('strong_same_employer_content_match','possible_match_review')) OR (decision='held' AND reason='same_supplier_template_held' AND matched_source='WhatJobs')))
      OR (match_type<>'similarity' AND decision='held' AND similarity_score IS NULL))
);
CREATE INDEX whatjobs_duplicate_candidate ON ontap_shadow.whatjobs_duplicate_decisions(candidate_id);
CREATE INDEX whatjobs_duplicate_matched ON ontap_shadow.whatjobs_duplicate_decisions(matched_source,matched_id);
