# Verification

Run `python3 -m unittest discover -s tests -v` from the repository root. [The suite](test_workflow.py) verifies the single-role revision, evidence requirements, source boundaries, unique version IDs, and separate decisions tied to a candidate version. [The README trace test](test_readme_trace.py) checks the printed walkthrough against the CLI.
