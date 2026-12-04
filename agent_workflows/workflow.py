from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class Review:
    findings: Tuple[str, ...]

    @property
    def verdict(self) -> str:
        return "REVISE" if self.findings else "PASS"


def critique(brief: dict, evidence: dict) -> Review:
    return Review(tuple(
        criterion["revision"]
        for criterion in brief["criteria"]
        if evidence.get(criterion["id"]) != criterion["required"]
    ))


def handoff(
    project: dict, approve_delivery: Optional[str] = None, grant_reuse: Optional[str] = None
) -> Tuple[str, ...]:
    brief = project["brief"]
    source = project["source"]
    reference = project["reference"]
    observations = project["observations"]
    if source["model"] != brief["model"] or reference["source_id"] != source["id"]:
        raise ValueError("The brief and reference need a shared, checked model source.")

    trace = [
        f"Intake → Brief: {project['request']}",
        f"Knowledge stewardship → Source: {source['id']} ({source['model']})",
        f"Reference stewardship → Reference: {reference['id']} for {reference['constraint']}",
    ]
    reviews = {}

    for candidate in project["candidates"]:
        version = candidate["version"]
        if version in reviews:
            raise ValueError(f"Duplicate candidate version {version}.")
        if candidate["reference_id"] != reference["id"] or candidate["claim"] not in source["claims"]:
            raise ValueError(f"Work sample {version} has an unsupported claim or reference.")
        result = critique(brief, observations.get(version, {}))
        reviews[version] = result
        trace.append(f"Image production → Work sample [{version}]: {candidate['shot']}")
        trace.append(f"Independent critique [{version}]: {result.verdict}")
        trace.extend(f"  Revision: {finding}" for finding in result.findings)

    for version in (approve_delivery, grant_reuse):
        if version is not None and (version not in reviews or reviews[version].findings):
            raise ValueError(f"Work sample {version} needs a passing review before a human decision.")

    for version, review in reviews.items():
        delivery = "approved" if version == approve_delivery else "pending"
        reuse = "granted" if version == grant_reuse else "undecided"
        if review.findings:
            delivery = "held for revision"
        trace.append(f"Human decision [{version}]: delivery={delivery}, reuse={reuse}")
    return tuple(trace)
