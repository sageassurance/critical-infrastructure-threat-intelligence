# Operation Grid Sentinel Reader Guide

These Sage Assurance projects use fictional incidents and simulated records. Start with the executive brief for the decision, then follow an event through the evidence log, detection rule, and risk register. You can review the examples in GitHub without running any code.

## What happened

A fictional electric utility lets outside vendors sign in remotely for scheduled maintenance. Its systems have separate areas for vendor access and for engineering work on equipment. The equipment-monitoring and control systems are called **operational technology**, or **OT**.

## Follow the evidence

Open the [event log](evidence/telemetry.csv). Look at `event_id` to find each row. Compare `trace_id` and `outcome` to see which events belong to the same recorded activity and what the system did.

1. Find **GS-01**. The vendor sign-in system let a session start outside the approved maintenance window without a matching work order.
2. Find **GS-02**. The network barrier blocked a connection to the engineering area. Both rows show `remote-a`, which links the allowed sign-in to the blocked connection.
3. Find **GS-03** and **GS-05**. An engineering activity record had no matching work order, even after a recheck. Those rows show `local-b`. The exercise evidence leaves the connection to the vendor session unresolved. One monitoring sample in **GS-04** showed that a data feed was still reporting at that moment.

## See what an analyst would do

Open the [detection rules](detections/README.md) and find **GS-D01**. It flags **GS-01** because a session started without a matching approval. It skips **GS-06**, an approved maintenance session. An analyst would still ask the control room about emergency approval and check for delayed work-order data. The [MITRE mapping](mappings/mitre.md) labels a possible equipment setting change as a hypothesis because a missing work order alone establishes only a record mismatch.

## See how the evidence informs a decision

Open the [risk register](governance/risk-register.csv) and find **GS-R01**. The team responsible for OT access must enforce approved work windows and time limits for vendor access. An independent reviewer checks that 20 off-window and missing-work-order test cases are denied and that approved emergency access still works. The score moves from **20 to a target of 10**, subject to verification.

The [executive brief](executive-brief.md) asks leaders to suspend the affected vendor account during review and preserve emergency access under the control room’s supervision. The [full assessment](cti-report.md) weighs alternative explanations, and the [assurance plan](governance/assurance-plan.md) shows who verifies the fixes.
