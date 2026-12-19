# Payments service runbook

## Charge failures

When charge failures spike, check the upstream token provider status first, then
confirm that deployed pods rotated the latest API credentials.

## Charge timeouts

The default charge timeout is 10 seconds. If the upstream provider degrades,
lower the timeout through the service configuration instead of letting requests
queue, then watch the failure rate before restoring the default.

## Rollback

Reverting the payments client deployment is safe while no schema migration is in
flight. Coordinate with the on-call before rolling back during a release window.
