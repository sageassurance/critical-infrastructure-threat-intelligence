# Operation Grid Sentinel | Governance and Assurance Plan

Control references are mapped at the category or function level using [NIST SP 800-82 Rev. 3](https://doi.org/10.6028/NIST.SP.800-82r3) and [NIST CSF 2.0](https://doi.org/10.6028/NIST.CSWP.29).

| Framework area | Implementation and accountability | Risk references |
| --- | --- | --- |
| GOVERN (GV.SC) | OT leadership owns vendor access policy and exceptions. Procurement records vendor obligations. | GS-R01 |
| PROTECT (PR.AA) | Access owners enforce time-bound vendor identity and an approved change reference. | GS-R01, GS-R02 |
| DETECT (DE.CM) | OT SOC reconciles passive logs and tracks source coverage. | GS-R03, GS-R04 |
| RESPOND (RS.MA) | Incident coordination with the control room gates actions affecting the process. | GS-R05 |
| RECOVER (RC.RP) | The shift lead and engineering jointly confirm process visibility and authorized restoration. | GS-R04, GS-R05 |

## Remediation and independent verification

| Risk | Treatment | Owner | Due | Closure evidence |
| --- | --- | --- | --- | --- |
| GS-R01 | Enforce scoped identity, expiry and approved change at access broker | OT Access Owner | Day 30 | Independent assessor verifies denial in 20 off-window and missing-ticket cases and approved emergency access. |
| GS-R02 | Allow only approved conduit workflows through the segmentation boundary | OT Network Engineering | Day 30 | Control-room approved passive review verifies all known engineering paths against the signed conduit matrix. |
| GS-R03 | Reconcile authenticated engineering audit records to signed work orders | Engineering Change Authority | Day 60 | GRC samples 20 activities; each has authorized window, asset scope and outcome evidence. |
| GS-R04 | Collect synchronized broker, firewall and engineering records with heartbeat monitoring | OT SOC Lead | Day 60 | Observe seven days of source heartbeats and reconstitute three exercise timelines within ten minutes. |
| GS-R05 | Establish shift-lead authorization for any containment that can affect control or visibility | Control Room Manager | Day 90 | Exercise demonstrates human approval, fallback communication and recovery checks before simulated isolation. |

The [risk register](risk-register.csv) uses likelihood and impact scores from 1 to 5. Likelihood anchors are rare, unlikely, possible, likely, and almost certain. Impact anchors are negligible, minor, material, major, and severe. The score is their product. Scores of 1–4 are low, 5–9 moderate, 10–15 high, and 16–25 critical. Target scores assume treatment and independent verification. All entries begin unverified. Due days run from approval of the remediation plan.

### Risk acceptance and reassessment

The accountable owner submits change evidence and test output. A reviewer outside the implementing team checks the stated criteria and documents any failed or incomplete test. The risk authority records the residual score, approver, rationale and expiration. Reopen the risk after a material scope change, control failure, or expired exception.

### Operating measures

Track out-of-window vendor admissions (target 0), reconciled sampled engineering changes (target 100%), required log sources meeting heartbeat expectations (target 100%), and exercises with recorded shift-lead approval and recovery verification (target 100%). Review weekly during remediation.
