# How the registry is built

The registry describes the situations in which an AI risk arises. Each risk has a stable reference within a release. The class identifies the subject, the domain locates the protection decision or interest, and the pattern groups related risks.

## Classifying a statement

Start with the subject of the statement. An actor's deliberate conduct belongs to Threats. A technical condition that can be present during ordinary use belongs to Failure Modes. An organization's action or omission belongs to Governance Failures. For Harms, identify the injured interest and the source that recognizes it as an AI harm.

Consider a service that accepts an expensive inference request. One caller deliberately exhausts its capacity. The action and the standing absence of a limit answer different questions. In a deployment that has never been attacked, the missing limit can still matter.

Use Rules 1 through 7 to place an entry. Rule 8 explains when to separate entries and when a shared control and object belong in different classes. Rules 9 and 10 govern numbering and stability. Until the registry makes its v1.0 commitment, cite a release with each identifier.

## Independent judgment and reconciliation

Reviewers read the source and reach their own conclusions before comparing answers. A proposal identifies the situation, possible placements, nearby risks and the evidence for the chosen boundary. A disagreement can reveal a missing fact, a difference in scope or a distinction the current wording obscures. Reviewers return to the source and test each interpretation against concrete cases. Maintainers record the decision and its rationale.

A source can describe several risks at once. For each crosswalk, reviewers identify what the publisher covers, what falls outside registry scope, and which risks represent the remaining situations. They test the relation in both directions. The crosswalk shows the reasoning for the links selected for that edition. Coverage describes the correspondence between texts. It offers no assurance that a particular organization complies with a requirement.

## Reading a release

A release pins one core and a selection of crosswalk editions. An absent crosswalk conveys no judgment about its source. The statutory references in Class 4 illustrate the protected interest. The relationship notes give plausible paths between risks. The same risk can arise through other paths.

To report an error, supply the release, the risk or node identifier, the source passage or a concrete counterexample, and a proposed correction. Maintainers review corrections through the same process and record accepted changes in a new distribution.
