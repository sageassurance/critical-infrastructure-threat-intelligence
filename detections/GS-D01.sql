-- Vendor session admitted without approved change
SELECT event_id, timestamp_utc, trace_id, asset, identity, reason
FROM telemetry
WHERE source = 'vendor_broker'
  AND event_type = 'remote_session'
  AND outcome = 'allowed'
  AND policy_state = 'no_approved_change'
ORDER BY timestamp_utc, event_id;
