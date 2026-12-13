# KnowBase development context

Read spec.md and the supplied Python capstone brief. The project uses Claude Code for the AI development lifecycle and Claude as an optional runtime answer selector. The Spring AI shopping guide illustrates a different application.

- Keep FastAPI, LangChain, local MiniLM and Chroma.
- Use only approved public material for demo runs. Keep secrets in environment variables.
- Maintain one readable module per responsibility. Verify evidence IDs and quote text before returning answers.
- Update the relevant tests and run python -m pytest -q. Run python -m evaluation.run for quality evidence.
- Record real peer review, test output, CI status and open issues. Human review and approval require actual human participation.
