# YAgent · Agent Workflows

I designed the role boundaries, evidence handoffs, and human approval points for YAgent’s creative workflow. This deterministic Python demo traces one authored project and checks what each stage can pass forward.

The example uses a fictional Atlas Mini. The first work sample hides the grip point. Its authored revision reveals it. A passing critique leaves the decision with the human.

<!-- handoff-output-start -->
    Intake → Brief: Show Atlas Mini receiving an inspection probe beside a workbench.
    Knowledge stewardship → Source: atlas-mini-record (Atlas Mini)
    Reference stewardship → Reference: atlas-mini-reference for wrist geometry and surface finish
    Image production → Work sample [v1]: Wide three-quarter view of the handoff.
    Independent critique [v1]: REVISE
      Revision: Lower the camera so the transfer point is visible.
    Image production → Work sample [v2]: Lower the camera and keep the workbench in frame.
    Independent critique [v2]: PASS
    Human decision [v1]: delivery=held for revision, reuse=undecided
    Human decision [v2]: delivery=pending, reuse=undecided
<!-- handoff-output-end -->

## What the runner checks

| Stage | Inputs | Behavior demonstrated |
| --- | --- | --- |
| Intake | A written request and brief | Displays the supplied request and uses the brief’s criteria. |
| Knowledge stewardship | Model and source record | Checks that the source matches the model in the brief. |
| Reference stewardship | Reference record and source | Checks the link to the source. The fixture supplies the visual constraint. |
| Image production | Candidate records and shot descriptions | Checks reference links, supported claims, and unique version IDs. The fixture supplies both candidates. |
| Independent critique | Brief and supplied observations | Returns a verdict and specific revision request from the observations. |
| Human decision | An explicit CLI flag and a reviewed version | Prints the resulting state once that version has passed. Delivery and reuse are separate decisions. |

## Try the workflow

From the repository root with Python 3.9 or newer:

    python3 -m agent_workflows handoff
    python3 -m agent_workflows critique --version v1
    python3 -m agent_workflows handoff --approve-delivery v2
    python3 -m unittest discover -s tests -v

The standalone critique command runs the same rules directly against a brief and observations. The approval flag prints the delivery decision for v2 and leaves reuse undecided. The CLI displays the decision state for that run.

The CLI is a deterministic demonstration. The candidate descriptions and observations are authored fixtures. A hosted YAgent interface, model integration, and image files are outside the scope of this repository.

## Explore the project

- [Role cards and handoff boundaries](docs/roles.md)
- [Platform design and small tools](docs/platform-and-tools.md)
- [Runnable workflow and critique commands](agent_workflows/README.md)
- [Fictional scenario and task inputs](examples/README.md)
- [Verification cases](tests/README.md)

For the visual side of this project, see the companion portfolio case, **YAgent · Creative Review Loop**. It shows how art direction and revision decisions changed five robotics scenes.
