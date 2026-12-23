# Product facts and safe descriptions

Use these descriptions as the factual baseline for sales, editorial and support copy. Confirm current behavior in the product documentation before describing version-specific details.

## Fresco

**Canonical description:** Fresco coordinates teams of agents with distinct roles, project tools, shared instructions and scheduled work.

**Short:** Program and coordinate a team of AI agents.

**Explain it:** Fresco gives agents roles and tools to implement, test and review changes. People can inspect the plan before applying it. The same workspace is available through terminal, desktop and command line.

**Do not imply:** agents always act safely or correctly; an agent can ship code without human review; a recorded run proves a result is correct; all providers, operating systems or tools are supported unless verified; the system runs entirely on the user's device; a particular privacy or security outcome.

## Mosaic

**Canonical description:** Mosaic is a language for describing model workflows. A program can express prompts, sequences, branches, mediation and numeric operations. A host supplies model calls and controls access to data and tools.

**Short:** A language for composing model workflows.

**Explain it:** Mosaic makes the structure of a workflow explicit: what to ask, how steps connect, where paths branch and how results are combined. Numeric operations can be evaluated without a model call. The host is responsible for connecting providers and supplying data or tools.

**Do not imply:** Mosaic itself is a model or provider; every program runs without a host; programs are automatically reliable; model output is deterministic; all steps use or avoid models; privacy, cost or latency improves by default.

## Relationship

Fresco runs coding agents and exposes their work for inspection. Mosaic describes model workflows as programs. They can be used together, but each has a distinct role and is open source under GNU AGPL-3.0-or-later.

The public release-review example uses Mosaic to describe two branches-code review and test checking-and a final mediator question. It demonstrates program structure and execution-plan output. It is not a validation that a real release is safe to ship.

## Services

FMZBL Studio can build custom software and AI systems, connect tools and APIs to workflows, build agents for project work, host or deploy an application, compare a workflow with current examples, document deployment and walk engineers through operation. Confirm scope and availability for each project.

Use “we can” for offered options when they depend on project fit. Do not promise a delivery date, outcome, performance gain, cost saving or ongoing support until it is agreed in writing.
