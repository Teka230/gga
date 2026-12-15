---
name: relationship-graph
version: "0.3.0"
description: Explore explicitly known relationships
type: pattern
conformance:
  minimum: L1
  target: L3
  required:
  - L0
  - L1
  desired:
  - L2
  - L3
uses: []
---

## Purpose
Explore explicitly known relationships

## Input contract
Node IDs, directed/undirected edges, labels, provenance and optional weights.

## Visual contract
Graph with direction markers; do not infer missing connections.

## Composition
May share node ID with entity-explorer.

## Interaction contract
Select node; show incident edges, optionally filter direction.

## State contract
node_id,direction; edge IDs immutable.

## Inference contract
Analyze selected relationship and source; no inferred causality.

## Fallback
Adjacency list with direction.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
