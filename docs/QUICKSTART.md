# Try GGA with a cost estimate

You need an agent that can read the [skill directory](../gga). Keep its relative paths intact. If your chat only accepts attachments, supply [SKILL.md](../gga/SKILL.md), the [catalog](../gga/CATALOG.md), the [simulator](../gga/patterns/scenario-simulator/GGA.md) and its [editor](../gga/patterns/parameter-editor/GGA.md) together with their paths. Include any further references the agent requests. No MCP server or workflow library is required.

## Try a direct request

Paste this into a conversation with access to those files.

> Read gga/SKILL.md and use scenario-simulator@0.3.0 directly in your response. This is a synthetic estimate. Start with 10 units at EUR 20 each. Both inputs accept whole numbers from 1 to 100. Total cost equals quantity times unit cost. Show the original total, current total and change in EUR. Let me edit both values, reset them and explicitly request “Optimize this estimate”. Keep quantity fixed during optimization. Identify the unit price needed to reach the original budget. Do not invent supplier offers. If the chat cannot send the edited values, give me a follow-up I can copy.

The baseline is **EUR 200**. Change the quantity to **13** and unit cost to **17**. The result should read **EUR 221**, up **EUR 21**. Editing alone should never request advice.

Select **Optimize this estimate**. At 13 units, the highest whole-euro price within budget is EUR 15. That gives EUR 195. EUR 16 would cost EUR 208. These are hypothetical prices.

If you only have text, send the following manually.

> Optimize this synthetic estimate. Keep 13 units fixed at a current EUR 17 each. Budget EUR 200. Find the highest whole-euro unit cost from 1 to 100 within budget. Recalculate the total and explain the trade-off.

This preserves the task. Record the handoff as manual.

## Try automatic selection

In a fresh chat with the skill enabled, omit the pattern name.

> I buy 10 units at EUR 20 each. I want to try different quantities and prices between 1 and 100 and see how far I am from my original budget before asking for advice.

Compare this with a separate request for “What is 10 × EUR 20?” A short answer is appropriate for the second request. Record pattern selection separately from rendering quality. Attaching the simulator directly gives the agent a hint, so exclude that run from spontaneous discovery results.

Next, [adapt the example to a business skill](AUTHORING.md) or [test the interaction](HOST-TESTING.md).
