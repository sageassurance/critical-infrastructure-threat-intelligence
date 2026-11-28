-- Engineering management change lacks approval match
SELECT event_id, timestamp_utc, trace_id, asset, identity, reason
FROM telemetry
WHERE source = 'engineering_audit'
  AND event_type = 'change_event'
  AND outcome = 'recorded'
  AND policy_state = 'unmatched_change'
ORDER BY timestamp_utc, event_id;
