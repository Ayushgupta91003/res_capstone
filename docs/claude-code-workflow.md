# Claude Code development workflow

This repository has two branches. The original reference is on `main`. The Claude Code development setup and presentation documents live on `capstone/claude-code-sdlc`. These agents are development roles. The running application uses a retrieval pipeline described in [Architecture](architecture.md).

| Role | Agent | Preloaded skill | Evidence to keep |
| --- | --- | --- | --- |
| Design | `capstone-architect` | `capstone-design` | Findings, acceptance criteria and design decisions |
| Implementation | `capstone-builder` | `capstone-build` | Files changed, focused tests and branch diff |
| Review | `capstone-reviewer` | `capstone-check` | Independent findings, test results and evaluation gaps |

The main Claude Code session reads `CLAUDE.md` and coordinates the agents. Agents preload their own skills through frontmatter. See the [Claude Code subagent configuration](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents). Invoke `/capstone-check` in the main session before handoff if you want the same checklist there. The PostToolUse hook validates the syntax of Python files modified by Claude's Edit or Write tools.

## Run the design and implementation phases

Start `claude` in the company checkout using your approved login. Open `/agents` in the Claude session to inspect the available project roles. Paste each phase separately so Ayush and Param can review the actual changes between phases.

### Phase 1 · Design

```text
Read CLAUDE.md, the supplied Project 1 brief, spec.md and both design files.
Use the Agent tool to delegate the design review to capstone-architect,
with its preloaded capstone-design skill. Ask it to verify the flows and
data contracts against the code, and propose one small implementable story.
Show me its findings, proposed acceptance criteria and impacted files.
Wait for us to review the spec and approve the story before implementation.
```

A ready-to-use story is to improve the unsupported-question UI so a provider outage is distinguishable from an ordinary lack of evidence while retaining the current API. Another option is to investigate and improve a scored failure from the golden set. Pick one according to the team's priorities and keep the actual approval record.

### Phase 2 · Implement and independently review

```text
Implement the story we approved, on the Claude Code SDLC branch. Use the
Agent tool to assign the named files and acceptance criteria to capstone-builder
with capstone-build. After it finishes, delegate independent review of the
actual diff to capstone-reviewer with capstone-check. Keep the agents'
observed results and correct any reproducible review findings. Run pytest.
Rerun the real evaluation if retrieval or answer behavior changed. Summarize
what the agents did, the commands and results, and unresolved issues. Include
a concise Markdown work log with the date, branch, agent and skill names,
and the actual evidence. Keep credentials and unrelated conversation out.
```

If the course requires an entirely new Claude-led build, begin in the approved company checkout with the [rebuild prompts](company-claude-prompts.md). Have the three roles lead design, implementation and review for that build.

## Local evidence so far

- The prior working reference was built using Codex. It included a Claude Code reviewer and skill configuration.
- Codex performed the branch setup and delegated preparation of the presentation design documents to two Codex agents.
- Claude Code is installed. The personal-PC CLI reported `loggedIn: false` and a direct Claude test returned `Not logged in · Please run /login`. Claude model calls, real Claude agent/skill executions and Claude-led implementation remain pending.
- Formal human review and approval are recorded only when Ayush and Param actually complete them. Follow the company evidence requirements for the PR and CI run.
