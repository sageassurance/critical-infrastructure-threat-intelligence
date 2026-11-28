# Operation Grid Sentinel

Critical Infrastructure Threat Intelligence, IT/OT Security, and Governance Assessment

**Sage Assurance portfolio case study | Fictional scenario and synthetic evidence**

A vendor access broker terminates remote sessions in an industrial DMZ. An OT firewall separates the DMZ from the engineering zone. A passive sensor records engineering management events. The control-room shift lead owns decisions that can affect process visibility or control.

**Decision**. Suspend the affected remote identity pending review. Preserve the approved emergency access path under shift-lead control and require a valid change record at session admission.

| Deliverable | What it contains |
| --- | --- |
| [Plain-language reader guide](reader-guide.md) | A walkthrough of the evidence, alerts and decisions for readers new to cybersecurity |
| [Executive brief](executive-brief.md) | Decision request, accountable roles, approval gates and measures |
| [CTI assessment](cti-report.md) | Findings, confidence, chronology, competing hypotheses and defensive response |
| [Evidence and provenance](evidence/README.md) | Normalized telemetry, field definitions and limitations |
| [Detection rules](detections/README.md) | SQLite analytics, test cases, tuning guidance and triage |
| [MITRE mappings](mappings/mitre.md) | Technique-level evidence and mapping confidence limits |
| [Risk register](governance/risk-register.csv) | Inherent and target risk, owners, deadlines and closure evidence |
| [Governance and assurance plan](governance/assurance-plan.md) | Control crosswalk, stage gates and independent testing |

Run the defensive detection checks from the repository root with `python3 detections/validate.py`. The validator uses Python's standard library and the included offline fixture.

The organizations, identities, alerts and assets in the case study are fictional. The technical artifacts contain synthetic decision telemetry and defensive queries. Framework references describe applicable practices and techniques. Compliance status is outside the scope of the exercise.
