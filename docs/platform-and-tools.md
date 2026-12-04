# Platform design and small tools

| Product surface | Design responsibility | Evidence here |
| --- | --- | --- |
| Intake workbench | Turn a short user request into a task that can be inspected and routed | A sample request, its brief, and a handoff trace |
| Review workbench | Show what was observed, what needs revision, and which version is ready to review | Independent critique output and version-scoped delivery decision |
| Reference permissions | Make delivery approval and reuse permission independently visible | Separate CLI actions and verification tests |
| Single-agent critique tool | Evaluate a work sample against a brief without running the full handoff | The standalone critique command |

The [workflow CLI](../agent_workflows/README.md) is the small runnable tool included here. The workbench rows describe interface and interaction decisions from the broader platform design.
