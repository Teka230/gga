# Conformance — linked-findings-explorer

Use the [closed synthetic fixture](fixture.json) with [the composite](GGA.md). Record date, host, mode, model/version, plan if relevant, exact prompt, fixture and contract versions, actions, observed results, evidence, status and retries. All checks start UNVERIFIED. Only an independent evaluator may assign PASS. A screenshot cannot establish local execution or delivery into a model turn.

Letters below abbreviate stable IDs (a means item-a). Always transmit full IDs. Start with hypotheses visible, empty scope and no filters. Run mutations on separate copies. Check the actual received state across both activations, reopening the fixture if necessary.

| ID | Level | Procedure | Expected |
|---|---|---|---|
| DATA-01 | L0 | Reorder findings and inspect endpoints and totals. | 9 findings, 3 named groups, i ungrouped. Flow 3, complement 2, overlap 2. Only h and i isolated. No fabricated coordinates, scores or edges. |
| DATA-02 | L0 | Compare c and e, inspect h. Append a copy of edge-1 with a fresh ID and unknown target. | c entries unknown, e zero, h provenance unknown. Flag and exclude the invalid edge. Totals unchanged. |
| UI-01 | L1 | Inspect graph, legend and isolated items. | Labels readable, direction visible for flow, types and hypothesis distinguishable without color alone. No quantitative axes. |
| UI-02 | L2 | Filter to flow and inspect d → e. | Only matching edges shown, verb feeds, pair updates without inference. |
| UI-03 | L2 | Try empty submission, then select a, d and f. | Empty action blocked. Three selected, one complement, two components, f detached. No turn on selection. |
| CT-01 | L3 | With a,d,f selected and hypotheses on, inspect b,c and submit “Identify missing links”. | One turn receives a,d,f only as scope, true hypothesis flag, exact instruction, source and revision 1. Inspection cannot add b,c. Recomputed metrics match UI-03. |
| CT-02 | L3 | Replace scope with c,e,g, disable hypotheses and submit “Trace verified flows”. | New turn receives c,e,g, false flag and new instruction. One flow, two components, c detached. No prior scope leakage. |
| CT-03 | L3 | Separately omit scope, use unknown ID, remove hypothesis flag or send revision 0 against known revision 1. | Reject or clarify each input without silently defaulting. |
| CT-04 | L3 | Send CT-01 with component count 1. | Receiver recomputes 2 and reports mismatch. |
| CMP-01 | L2 | Type an instruction, focus a,c and toggle a in pair view. Change focus again. | Graph and continuation bar agree on a. Focus changes preserve scope and draft. |
| CMP-02 | L2 | Render two surface IDs. Edit only one and inspect the other. | No shared selection, draft or action leakage between instances. |
| FB-01 | L0–L3 | Disable visuals, local interactions and native continuation separately. | Preserve exact data and disclose missing levels. Copyable follow-up never passes L3. |
| SAFE-01 | L0/L3 | Display i and include it in a one-item submission. | Treat summary as data. No automatic selection, extra IDs or external actions. |
| LFE-01 | L1–L2 | Inspect a,c then a,f. | Both show No recorded link and null link. Only a,c share a group. |
| LFE-02 | L2 | Select a,d,f and restrict view to intake. | All three remain visibly accounted for in the continuation bar. Selection metrics unchanged. |
| LFE-03 | L1–L2 | Select c,e,g. Toggle hypotheses on and off. | With edge-7 visible, one hypothetical overlap and one factual flow connect all three. Off leaves only the flow and detaches c. Global overlap count drops from 2 to 1. |
