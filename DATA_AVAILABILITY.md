# Data availability

This is a curated public research release. It makes the derived material
needed to inspect the headline results available while keeping source records
that carry rights, privacy, provenance, linkage, or conservation risks out of
the repository. **The raw study data are not all publicly available.**

## Publicly available

The repository contains:

- the frozen Markdown manuscript source;
- six main tables and 18 supplementary tables in Markdown and CSV form;
- aggregate primary, sensitivity, retrieval-information, and calibration
  summaries;
- `results/primary/anonymized_external_pair_losses.csv`, with 252 anonymized
  external loss records sufficient to recompute the primary weighted Brier
  point estimates;
- public-safe figure source data containing aggregate values or other reviewed
  non-linking fields;
- PNG and PDF versions of Figures 2–8 and the graphical abstract;
- public checksum and provenance records; and
- the standard-library verifier and tests for the frozen public results.

The public loss table contains no pair IDs, image IDs, linkage keys, reviewer
IDs, image paths, source URLs, or raw all-889 rows. The included summaries are
frozen values; they are not a release of the underlying linked records.

## Restricted or withheld

The following are not distributed in public release v1:

- original wildlife photographs;
- image URLs and detailed image-provenance records;
- exact geographic locations or other sensitive locality information;
- identity mappings and identity labels that could reconstruct them;
- individual review records and free-text review material;
- reviewer identity mappings or reviewer-attributable records;
- raw pair-level linked records;
- raw embeddings and model-linkage material;
- row-level prediction records, including `frozen_predictions.csv` or
  equivalent files;
- photo-selection manifests and current photo-rights manifests; and
- Figure 1 and Supplementary Figure S1, including their photo-containing
  panels and source data.

The photo-containing panels are withheld pending a public-safe attribution
package. They remain part of the frozen manuscript/reviewer package, so their
absence from this repository is a rights and provenance decision rather than a
scientific deletion from the study record. No manuscript PDF is included in
this initial release; the Markdown manuscript source is provided instead.

## Why access is restricted

Restrictions reflect four independent responsibilities:

1. **Rights and provenance:** third-party photographs and their source records
   require item-level permission and attribution decisions that are not
   transferred by this repository's licenses.
2. **Reviewer privacy:** individual decisions and reviewer mappings should not
   be used to identify or profile reviewers.
3. **Conservation and data governance:** exact locations and identity-linked
   wildlife records can create risks for animals, sites, or custodians.
4. **Linkage control:** pair, image, embedding, and prediction linkages could
   reconnect otherwise anonymized records to restricted sources.

Requests concerning restricted material, if considered, must be handled under
the relevant source licenses, custodial permissions, reviewer protections, and
conservation safeguards. This repository does not grant access to those
materials.

## Relationship to the licenses

Original public text, tables, public derived data, and wholly original figures
are covered by CC BY 4.0 as described in `CONTENT_LICENSE.md`. Original code
is covered by the MIT License in `LICENSE`. Neither license applies to
third-party photographs or other excluded material.
