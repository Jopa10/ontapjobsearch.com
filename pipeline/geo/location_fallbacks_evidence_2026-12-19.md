# 19 December 2026 shared location fallback verification

The verified labels in the accompanying CSV are additions to the existing
`location_fallbacks.csv` contract. They do not replace the authoritative
Area/Cluster workbook, alter existing keys or activate a region/slice. Both
supplier adapters consume the same exact-place fallback register.
The separate review and outside-UK rows are evidence only; they are not
imported as selection rules.

Method: match the unknown structured location labels against the populated-place
extract of OS Open Names published by Alasdair Rae (13 May 2019). Confirm
the district or county against existing Ontap workbook assignments. Hold
cross-region homonyms, conflicting or absent cluster evidence, unknown labels
and known incomplete/generic gazetteer names. For Northern Ireland use
official district/council or government locality evidence and existing Ontap
regional anchors. Individual evidence is recorded in the CSV. Inactive
clusters stay inactive under the existing slice register. The 2019 GB dataset
is not exhaustive or current administrative-boundary evidence: no nearest-town
or largest-town guess is used.

Source: https://github.com/alasdairrae/gb-places
OS OpenData licence: http://os.uk/opendata/licence
Contains Ordnance Survey data © Crown copyright and database right 2017.
Contains Royal Mail data © Royal Mail copyright and database right 2017.
Contains National Statistics data © Crown copyright and database right 2017.
Council/official sources are linked in the per-location CSV.

All 384 distinct location labels were reviewed: 229 verified, 149
withheld for further evidence and six outside the UK. Geography-only replay
is not a full vacancy selection replay and is not a publication approval.
