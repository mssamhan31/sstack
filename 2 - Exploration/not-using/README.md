# Not using now

| Item | Status | Reason | Revisit trigger |
|---|---|---|---|
| Specification and ticket generators | Not using | The current planning and definition-of-done format already covers the job. | Revisit if planning becomes repetitive across a team. |
| Automatic compaction as a handoff | Not using | A controlled handoff preserves the context I choose and is easier to audit. | Revisit if handoffs repeatedly lose useful state. |
| Autonomous agent loops | Not using yet | Verification must reliably catch failures before unattended autonomy adds value. | Revisit after tests and review gates catch intentionally introduced defects. |
| Automated retrospective on every task | Not using | Frequent retrospectives can drift into low-value findings. | Weekly `/chronicle` or manual retro instead. |
| planning-template skill (`planning/` folder, living spec pages) | Retired | Duplicated the sstack Design flow; its fast path and status page were kept. | Revisit for a long-lived research repo that needs per-feature specs. |
| "Expert" persona subagents | Not using | They add nothing the main agent cannot already do. | Only if a subagent needs a genuinely different system prompt (e.g. academic voice). |
| Chained agent pipelines (reproduce, then debug, then fix) | Not using | Each step depends on the last; information is lost at every handoff. | Never for debugging. |
| Subagents that only run tests | Not using | They hide the output needed to debug; worst-performing pattern in testing. | Never. |
