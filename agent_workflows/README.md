# Workflow CLI

Run these commands from the repository root:

    python3 -m agent_workflows handoff
    python3 -m agent_workflows critique --version v1

[The entry point](__main__.py) loads the fictional fixtures and prints a trace. [The workflow rules](workflow.py) validate source relationships, compare observations with brief criteria, and enforce the human decision boundary. The package uses only the Python standard library.

Use `--approve-delivery v2` with the handoff command to print the resulting delivery state for v2. Use `--grant-reference-reuse v2` to print the independent reuse decision. Each run computes its own state from the fixture and explicit flags. Try `--approve-delivery v1` to see why a candidate marked REVISE cannot be approved here.
