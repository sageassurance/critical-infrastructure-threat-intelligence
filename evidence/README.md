# Synthetic Evidence

[telemetry.csv](telemetry.csv) contains eight authored exercise events. Each row represents one application or OT decision record normalized to a common schema. Each timestamp is UTC. Identifiers and assets are fictional.

| Field | Interpretation |
| --- | --- |
| event_id | Stable event identifier used by the report, mapping and register. |
| timestamp_utc | Simulated event occurrence time, ISO 8601 UTC. |
| source / event_type | Modeled producer and normalized activity class. |
| asset / identity | Resource alias and recorded principal. Identity is insufficient for operator attribution. |
| trace_id | Scenario correlation key. Shared keys support ordering and source correlation. |
| outcome / policy_state / reason | Recorded result, interpreted policy context, and source reason code. |
| description | Analyst-readable context for the fixture. |

Evidence review should preserve the original normalization source, record collection time and track transformations. In a live deployment, retain originals under the applicable policy and verify the export's integrity before downstream review.

No packet payloads, controller configuration images, workforce identity attestation, or redundant field-state sensor data are included. A change-system synchronization delay can produce an unmatched event. Historian health covers one collection path and one observation window.
