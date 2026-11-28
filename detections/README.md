# Defensive Detection Rules

The SQL rules operate on normalized synthetic telemetry in SQLite. Run all checks with `python3 detections/validate.py` from the repository root. The validator loads an in-memory database and checks each rule's complete result set against the expected alert. The expected negative case must be present and absent from the result.

| Rule | Query | Positive | Negative | Tuning and investigation |
| --- | --- | --- | --- | --- |
| Vendor session admitted without approved change | [GS-D01](GS-D01.sql) | GS-01 | GS-06 | Check ticket ingestion latency and shift-lead emergency approvals before declaring the session unauthorized. |
| Engineering boundary connection denied | [GS-D02](GS-D02.sql) | GS-02 | GS-07 | Retired or stale vendor client settings can trigger denies. Validate session ID and zone pair with the broker record. |
| Engineering management change lacks approval match | [GS-D03](GS-D03.sql) | GS-03 | GS-08 | Check time synchronization, ticket lookup health and operator logbook. Confirm local conditions through the control room. |

When adapting these queries to a SIEM, confirm source field semantics and collector coverage first. Preserve event and trace IDs in alerts and monitor ingestion failures. Query matches are investigation leads. A missing match can reflect missing telemetry.

Notify the shift lead. Compare broker and firewall records by trace and time, then review the local engineering event independently. Check historian heartbeat and operator observations before changing access posture. For any production action affecting process control or visibility, obtain shift-lead authorization and record the rollback owner.
