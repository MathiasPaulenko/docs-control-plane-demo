# Payments service runbook

## Charge failures

When charge failures spike, check the upstream token provider status first, then
confirm that deployed pods rotated the latest API credentials.

## Rollback

Reverting the payments client deployment is safe while no schema migration is in
flight. Coordinate with the on-call before rolling back during a release window.
