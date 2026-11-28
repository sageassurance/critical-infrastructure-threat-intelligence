-- Engineering boundary connection denied
SELECT event_id, timestamp_utc, trace_id, asset, identity, reason
FROM telemetry
WHERE source = 'ot_firewall'
  AND event_type = 'boundary_connection'
  AND outcome = 'denied'
  AND policy_state = 'restricted_zone'
ORDER BY timestamp_utc, event_id;
