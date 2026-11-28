# Operation Grid Sentinel | MITRE Mappings

Framework labels describe behaviors and hypotheses. A blocked or suspected case is labeled at the row level. Review source descriptions before converting a mapping to a coverage claim.

| Framework | ID | Technique | Tactic | Evidence | Status | Rationale |
| --- | --- | --- | --- | --- | --- | --- |
| MITRE ATT&CK for ICS | [T0822](https://attack.mitre.org/techniques/T0822/) | External Remote Services | Initial Access | GS-01 | Observed service use; intent unresolved | Remote broker logged an off-window third-party session. The fixture establishes admission outside the change gate. |
| MITRE ATT&CK for ICS | [T0859](https://attack.mitre.org/techniques/T0859/) | Valid Accounts | Persistence, Lateral Movement | GS-01 | Candidate | Broker acceptance under a registered vendor identity is consistent with use of a valid account. Misuse and operator identity remain unresolved. |
| MITRE ATT&CK for ICS | [T0886](https://attack.mitre.org/techniques/T0886/) | Remote Services | Lateral Movement | GS-02 | Attempt hypothesis | Denied traffic reached the segmentation control. The fixture records no established engineering session for this trace. |
| MITRE ATT&CK for ICS | [T0836](https://attack.mitre.org/techniques/T0836/) | Modify Parameter | Impair Process Control | GS-03, GS-05 | Hypothesis; insufficient evidence | Ticket mismatch alone cannot establish that a process parameter changed. A trusted configuration comparison would be required. |

Evidence IDs resolve to [telemetry.csv](../evidence/telemetry.csv).
