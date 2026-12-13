# KnowBase development context

Read spec.md and the supplied Python capstone brief. The project uses Claude Code for the AI development lifecycle and Claude as an optional runtime answer selector. The Spring AI shopping guide illustrates a different application.

- Keep FastAPI, LangChain, local MiniLM and Chroma.
- Use only approved public material for demo runs. Keep secrets in environment variables.
- Maintain one readable module per responsibility. Verify evidence IDs and quote text before returning answers.
- Update the relevant tests and run python -m pytest -q. Run python -m evaluation.run for quality evidence.
- Record real peer review, test output, CI status and open issues. Human review and approval require actual human participation.

## Development roles

- Delegate design checks to capstone-architect with capstone-design. Compare findings with docs/architecture.md and docs/data-model.md.
- Delegate approved stories to capstone-builder with capstone-build. Give the agent the approved acceptance criteria and files in scope.
- Delegate independent review to capstone-reviewer with capstone-check. Record actual findings and command results.
- Follow docs/claude-code-workflow.md for the handoff and docs/company-claude-prompts.md for a clean company build.
