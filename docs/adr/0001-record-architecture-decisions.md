# 1. Record architecture decisions

Date: 2026-12-19

## Status

Accepted

## Context

The service needs a durable record of why the payments client is shaped the way it
is, so that future changes do not silently undo past trade-offs.

## Decision

We keep architecture decision records in `docs/adr/`, numbered sequentially.

## Consequences

Every significant change to the payments client behavior updates or adds a record.
