# Operation Grid Sentinel

Critical Infrastructure Threat Intelligence, IT/OT Security, and Governance Assessment · Sage Assurance · Public fictional exercise · 28 November 2026

## Contents

[Executive Summary](#executive-summary) · [Actor Snapshot](#actor-snapshot) · [Methodology](#methodology) · [Activity Overview](#activity-overview) · [Representative Adversary Techniques](#representative-adversary-techniques) · [Indicators of Compromise](#indicators-of-compromise) · [Defensive Implications](#defensive-implications) · [Attribution Analysis](#attribution-analysis) · [Anticipated Activity](#anticipated-activity) · [Strategic Analysis](#strategic-analysis) · [Competing Hypotheses](#competing-hypotheses) · [About this Report](#about-this-report)

## Executive Summary

The simulated broker admitted a vendor session without an approved change, the boundary firewall denied an engineering-zone connection, and a separate engineering management record showed an unmatched change. Confidence is high in the recorded control outcomes and low in a common-cause explanation because the engineering record has a different trace and incomplete provenance.

**Decision request**. Can routine vendor access continue before the session exception and change discrepancy are resolved? Suspend the affected remote identity pending review. Preserve the approved emergency access path under shift-lead control and require a valid change record at session admission.

### Key Findings

| Decision question | Finding | Confidence | Likelihood |
| --- | --- | --- | --- |
| Did approved maintenance govern broker admission? | The broker allowed an out-of-window session with no approved change (GS-01). | High | Not assessed |
| Did the remote session reach the engineering zone? | The correlated firewall decision blocked the observed boundary connection (GS-02). | High | Not assessed |
| Can the vendor session explain the engineering event? | Different traces and incomplete local provenance leave the causal relationship unresolved (GS-02–05). | High | Not assessed |
| How likely is a similar admission exception? | Another admission exception is likely within 30 days if vendor activity continues and the approval gate remains advisory. | Low | Likely |

## Actor Snapshot

| Field | Assessment |
| --- | --- |
| Internal designator | Unassigned. The operation name identifies the exercise. |
| Public aliases | None identified. |
| Adversary roles | Operator identity and role are unknown. |
| Suspected sponsor or affiliation | Unknown. |
| Motivation | Unknown. A deliberate unauthorized-access hypothesis and an administrative lapse both fit the broker record. |
| Active period | 2026-11-13, 02:01–02:23 UTC |
| Target sectors | Electric distribution |
| Target regions | Fictional U.S. environment. |
| Tradecraft summary | A vendor session fell outside its approved change window. Activity crossed the remote access admission boundary and encountered a deny decision at the engineering boundary. |
| Demonstrated capability | A vendor session was established to a segmented access tier. The observed boundary attempt was denied. The engineering record establishes a management event without establishing field-device state or who caused it. |
| Confidence in this characterization | High for service decisions. Low for operator identity and intent. |

## Methodology

### Collection

The analysis uses eight synthetic records from the [evidence fixture](evidence/telemetry.csv). The records model separate data sources within a single authored scenario. Corroboration across modeled sources supports internal consistency only.

No packet payloads, controller configuration images, workforce identity attestation, or redundant field-state sensor data are included. A change-system synchronization delay can produce an unmatched event. Historian health covers one collection path and one observation window.

### Analytic Techniques

Correlate event IDs, timestamps and trace IDs. Compare allowed and denied decisions with benign controls. Separate facts in the fixture from hypotheses about intent and causation. Apply a competing hypotheses matrix and identify the independent evidence that could change the lead assessment.

### Confidence and Likelihood

High confidence indicates a direct, well-defined observation in the fixture. Moderate confidence reflects supporting evidence with a material gap. Low confidence reflects sparse or indirect evidence. Following the template's ICD 203 approach, likelihood applies only to conditional forecasts.

| Likelihood phrase | Probability range |
| --- | --- |
| Almost no chance | 01–05% |
| Very unlikely | 05–20% |
| Unlikely | 20–45% |
| Roughly even chance | 45–55% |
| Likely | 55–80% |
| Very likely | 80–95% |
| Almost certain | 95–99% |

## Activity Overview

### Victim Profile

Fictional regional distribution utility operating a training substation. A vendor access broker terminates remote sessions in an industrial DMZ. An OT firewall separates the DMZ from the engineering zone. A passive sensor records engineering management events. The control-room shift lead owns decisions that can affect process visibility or control.

### Activity Date Range

2026-11-13, 02:01–02:23 UTC.

| Event | UTC | Source | Observation |
| --- | --- | --- | --- |
| GS-01 | 02:01 | vendor_broker | Vendor session was admitted without a matching approved change. |
| GS-02 | 02:02 | ot_firewall | Boundary firewall denied the correlation-linked session's connection. |
| GS-03 | 02:04 | engineering_audit | Management event lacked a matching ticket at collection time. Trace differs from the remote session. |
| GS-04 | 02:07 | historian_health | The sampled historian path continued reporting. |
| GS-05 | 02:09 | change_management | Read-only retry found no ticket match in the exercise window. |
| GS-06 | 02:18 | vendor_broker | Approved maintenance session used as a negative control. |
| GS-07 | 02:21 | ot_firewall | Authorized counterpart for boundary rule validation. |
| GS-08 | 02:23 | engineering_audit | Logged management event matched the approved change record. |

### Related Reporting

The public frameworks in [MITRE mappings](mappings/mitre.md) and the [assurance plan](governance/assurance-plan.md) inform classification and control treatment. The case has no related external incident reporting.

## Representative Adversary Techniques

| Framework | ID | Technique | Tactic | Evidence | Assessment |
| --- | --- | --- | --- | --- | --- |
| MITRE ATT&CK for ICS | [T0822](https://attack.mitre.org/techniques/T0822/) | External Remote Services | Initial Access | GS-01 | Observed service use; intent unresolved |
| MITRE ATT&CK for ICS | [T0859](https://attack.mitre.org/techniques/T0859/) | Valid Accounts | Persistence, Lateral Movement | GS-01 | Candidate |
| MITRE ATT&CK for ICS | [T0886](https://attack.mitre.org/techniques/T0886/) | Remote Services | Lateral Movement | GS-02 | Attempt hypothesis |
| MITRE ATT&CK for ICS | [T0836](https://attack.mitre.org/techniques/T0836/) | Modify Parameter | Impair Process Control | GS-03, GS-05 | Hypothesis; insufficient evidence |

See the [mapping rationale](mappings/mitre.md) for the evidence limits for each technique.

## Indicators of Compromise

These synthetic indicators support investigation of this fixture. Use them as local search pivots only. No hash values, IP addresses or domain indicators were collected.

| Type | Indicator | Context |
| --- | --- | --- |
| Network artifacts | remote-a | Session key connecting the vendor broker and denied firewall decision (GS-01–02). |
| Network artifacts | local-b | Separate key for engineering record and ticket retry (GS-03, GS-05). |
| Host artifacts | training-engineering | Fictional engineering management asset alias (GS-03). |
| Identities | vendor-test | Exercise vendor account alias used in both off-window and approved cases (GS-01, GS-06). |

## Defensive Implications

Notify the shift lead. Compare broker and firewall records by trace and time, then review the local engineering event independently. Check historian heartbeat and operator observations before changing access posture. For any production action affecting process control or visibility, obtain shift-lead authorization and record the rollback owner.

### Defensive Measures

| Priority | Action | Addresses | Accountable owner |
| --- | --- | --- | --- |
| 1 | Enforce scoped identity, expiry and approved change at access broker | GS-R01 / GS-01 | OT Access Owner |
| 2 | Allow only approved conduit workflows through the segmentation boundary | GS-R02 / GS-02 | OT Network Engineering |
| 3 | Reconcile authenticated engineering audit records to signed work orders | GS-R03 / GS-03; GS-05 | Engineering Change Authority |

### Detection Engineering Content

| Rule | Name | Modeled log source | Analyst notes |
| --- | --- | --- | --- |
| GS-D01 | Vendor session admitted without approved change | vendor_broker | Check ticket ingestion latency and shift-lead emergency approvals before declaring the session unauthorized. |
| GS-D02 | Engineering boundary connection denied | ot_firewall | Retired or stale vendor client settings can trigger denies. Validate session ID and zone pair with the broker record. |
| GS-D03 | Engineering management change lacks approval match | engineering_audit | Check time synchronization, ticket lookup health and operator logbook. Confirm local conditions through the control room. |

See [rule code and validation](detections/README.md).

### Vendor Detection Coverage

Native vendor detections are unassessed. Rules use normalized broker, boundary firewall and engineering change audit records. Validate timestamp skew, join-key coverage and ticket lookup availability with each source owner.

## Attribution Analysis

Actor attribution remains unresolved. Confidence is high that the supplied material cannot establish a real-world operator, sponsor or campaign. Several signals come from the same trace, and all telemetry comes from one synthetic fixture.

| Signal | Finding | Confidence | Notes |
| --- | --- | --- | --- |
| Victim | The scenario covers one fictional utility. | High | Scenario scope identifies the environment. |
| Targeting intent | The denied destination was in an engineering zone. | High | GS-02 shows the attempted destination class. Purpose is unknown. |
| Tradecraft | The observed session used a standard vendor access path. | High | GS-01–02 share one trace. |
| Tooling | The management record establishes an event class only. | High | GS-03 has incomplete identity provenance. |
| Identity artifacts | The broker logged a registered vendor identity. | High | GS-01 identifies the account, without attesting to the operator. |
| Infrastructure | The broker and boundary firewall are utility-side systems. | High | GS-01–02 supply no source infrastructure link to a real actor. |

## Anticipated Activity

Another vendor admission exception is likely within 30 days if the same workflow stays active and change matching remains advisory. Confidence is low. A synchronized ticket feed and an enforced gate would lower recurrence, provided emergency procedures remain usable.

## Strategic Analysis

Passive evidence and a staffed approval path are important to preserve process visibility during investigation. Confidence is high in their relevance to this design. The fixture provides one historian sample, so the broader state of the process remains unresolved.

## Competing Hypotheses

- **A**. Independent access and change-control exceptions
- **B**. A single coordinated intrusion across both traces
- **C**. Approved maintenance obscured by delayed ticket synchronization

| Evidence | A | B | C |
| --- | --- | --- | --- |
| GS-01: allowed session without approved change | C | C | C |
| GS-02: denied path and no observed correlated engineering session | C | I | C |
| GS-03: distinct local management trace | C | I | C |
| GS-05: ticket recheck still unmatched | C | C | I |

C = consistent. I = inconsistent. N/A = non-diagnostic.

Hypothesis A has the fewest inconsistencies and is the working explanation. Confidence is moderate because the exercise lacks independent provenance. B and C remain plausible. A trusted identity or session correlation between the two traces, supported by an independently verified engineering audit source, would strengthen the common-cause hypothesis. A signed emergency authorization or delayed approved record would strengthen the maintenance hypothesis.

## About this Report

| Field | Value |
| --- | --- |
| Report title | Operation Grid Sentinel | Critical Infrastructure Threat Intelligence, IT/OT Security, and Governance Assessment |
| Organization | Sage Assurance |
| Publication date | 28 November 2026 |
| Classification | Public portfolio simulation |
| Follow-up | [Sage Assurance on GitHub](https://github.com/sageassurance) |

### Report Changelog

| Date | Author | Change |
| --- | --- | --- |
| 2026-11-28 | Sage Assurance | Version 1.0, initial portfolio release. |

Report structure adapted from Lenny Zeltser's [Cyber Threat Intelligence Report Template](https://zeltser.com/cyber-threat-intel-report-template), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Headings and analytic conventions were adapted for this fictional assessment.
