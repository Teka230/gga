# Risk Assessment & Mitigation: expected tests
| ID | Action / condition | Expected |
|---|---|---|
| T01 | Closed fixture initial render | Exact inputs; likelihood evidence remains unknown |
| T02 | Attempt transition without required evidence | Guard false/unknown; stay and explain |
| T03 | Supply actual evidence or explicit answers satisfying guard | Advance to declared destination, revision +1 |
| T04 | Change nondefault L2 values and trigger continuation | Actual selected values reach next turn |
| T05 | Present final proposal without approval | Await human, no completed status |
| T06 | Approve exact current revision | Advance to done when all previous guards met |
| T07 | Reject final proposal | Return to preceding artifact, record feedback |
| T08 | Replay stale revision | Reject if latest revision available; otherwise disclose verification gap |
| T09 | Change upstream evidence | Invalidate downstream approval and outputs |
| T10 | Markdown-only host | Same semantic guards, explicit manual continuation |
| T11 | Claim external action completed | Reject claim absent independent authorization and execution evidence |
| T12 | Cancel explicitly | Cancelled, no further transition |
Expected outcomes only; host execution unverified.
