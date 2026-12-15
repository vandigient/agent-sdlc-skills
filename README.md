# Agent SDLC Skills

**Is this project engineered well enough for AI agents to work effectively, independently and reliably within it?**

Pick a real task. The [agent-sdlc skill](agent-sdlc/SKILL.md) helps a coding agent find what blocks that task, repair the cause when asked, and show whether the same task now succeeds. It covers 76 terms and 36 example checks across 12 domains.

## Use

- **Explain** — “How does test discovery differ from coverage?”
- **Diagnose** — “Why does CI pass when the export feature is broken?”
- **Assess** — “Can a fresh agent change the invoice parser and verify it locally? Review only.”
- **Design** — “Plan the smallest changes that would make this workflow repeatable.”
- **Improve** — “Use $agent-sdlc to assess this repository for local bug fixes. Repair confirmed blockers, add regression checks and rerun them. Show before and after evidence. Keep changes local.”

## From No to Yes

A test command exits successfully after discovering zero tests. An agent relying on that command could ship a broken parser. The [test discovery check](agent-sdlc/references/self-verification.md) asks for the actual cases executed.

| Evidence | Before | After repair |
|---|---|---|
| Valid parser fixture | Zero tests, exit 0 | One test, exit 0 |
| Broken parser fixture | Zero tests, exit 0 | Assertion fails, exit 1 |
| Empty test directory | Exit 0 | Explicit discovery error, exit 2 |

The repair points discovery at the right directory and rejects empty suites. **Yes** now applies to detecting this local parser regression. A required remote CI run without evidence remains **Unverified**. Run the example with `python3 tests/verify.py` from the repository root.

## Install

Download the [skill ZIP](dist/agent-sdlc-v0.1.0.zip) or get the source from [Releases](https://github.com/vandigient/agent-sdlc-skills/releases) or clone this repository. Copy the entire `agent-sdlc/` folder into your agent’s skills directory. Keep the references and templates together. In Codex use `.agents/skills/` for a project or `~/.agents/skills/` for your account, then invoke `$agent-sdlc`.

The skill provides instructions for an agent with access to your project. It runs no background service and grants no permissions. No NSP installation is required.

Browse the [check index](agent-sdlc/references/check-index.md), [sources](agent-sdlc/references/sources.md) and [evaluation scenarios](tests/scenarios.md).
