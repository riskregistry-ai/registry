# Classification and identifiers

The AI Risk Registry uses a hierarchical identifier scheme inspired by library classification systems. These identifiers provide stable, human-readable codes that make it easy to reference, cite, and discuss specific AI risks.
## Overview

This document defines the hierarchical identifier scheme for the AI Risk Registry. Identifiers provide stable, human-readable codes that encode the risk taxonomy structure while preserving stability for citations and cross-references.
## Why Structured Identifiers?

As AI risk taxonomies grow and evolve, having stable identifiers becomes essential for:

- **Citation and reference** — Easily cite specific risks in reports, policies, and research
- **Cross-referencing** — Map risks to other taxonomies like NIST AI RMF, OWASP LLM Top 10, and MITRE ATLAS
- **Communication** — Provide a shared vocabulary for discussing AI risks across organizations
- **Stability** — From v1.0, published identifiers never change, ensuring links and references remain valid
## Requirements

- Stable numeric identifiers under Rule 10
- Encode Class → Domain → Pattern → Individual Risk
- Reserve growth space for future expansion
- Support typed relationships between risks

## Identifier Format

**R-CDPP.NNN**

| Component | Meaning |
|-----------|---------|
| **R** | Registry prefix |
| **C** | Class (1-4) |
| **D** | Domain within the class (1-9) |
| **PP** | Pattern within the domain (00-99) |
| **NNN** | Risk sequence within the pattern (001-999) |

Enforced by `^R-[1-4][1-9][0-9]{2}\.[0-9]{3}$`.

**Patterns are assigned at multiples of ten.** `R-1110`, `R-1120` and `R-1130` are
siblings rather than a hierarchy: the tens are a thematic clustering convention, and
the nine codes between each leave room to insert a related pattern beside the one it
belongs next to instead of at the end. `R-1111` would be a valid pattern and a sibling
of `R-1110`, not a child of it.

**Example:** `R-4210.001` is class **4** (Harms), domain **2** (Content, Conduct &
Creative Economy Harms), pattern **10** (Content Safety Harms), first risk in that pattern.

**Key design decision:** Class is encoded in the ID because domains are class-specific.
This enables Dewey-like navigability while maintaining stability.
## Classes

The four classes distinguish the subject of a risk: adversarial conduct, a technical
condition or failure, an organizational failure, or an impact.

| Class | Code | ID Range | Subject |
|-------|------|----------|---------|
| Threats | 1 | R-1xxx.xxx | Conduct that requires adversarial action or intentional misuse |
| Failure Modes | 2 | R-2xxx.xxx | Technical conditions or failures that can arise without an adversary |
| Governance Failures | 3 | R-3xxx.xxx | Failures of organizational duties, accountability, or process |
| Harms | 4 | R-4xxx.xxx | Harm to people, organizations, society, animals, the environment, or other entities |
| Reserved | 5-9 | R-5xxx-9xxx | Future expansion |

The class helps a reader assess the risk and find where someone can intervene. It does
not prescribe a team owner or a number of components involved in the fix. A local control
may address an attack or a technical failure; an organization may help mitigate several
classes of risk. Rule 2 classifies the subject, Rule 3 decides scope, and Rule 8 decides
whether a statement contains distinct risks. Pattern grouping and individual risk identity
are separate decisions.

Control locality helps distinguish in-system technical safeguards (Class 2) from
organizational lifecycle and compliance duties (Class 3), and explains why no single
deployment control completely settles a broader societal, personal, or environmental injury
(Class 4), while subject remains the primary four-class test: an unmodeled technical
condition remains Class 2, an organizational failure remains Class 3 whether tied to a
specific lifecycle step or held organization-wide, and a harm remains Class 4 even when a
deployment can reduce its contribution.

Class 4 describes the injury itself. A consequence clause in an attack or failure
description does not by itself create a second risk. Rule 3 determines whether the harm
is admitted; the absence of a local control is not its admission test.

**Class 4 captures attested real-world impacts, whether or not a single deployment can
detect or prevent them directly.** Many Class 4 entries originate in safety, policy, and
legal literature rather than technical vulnerability catalogs. Do not stretch a Class 4
entry into Classes 1-3 merely to tie it to a local technical control; the class records
the injury being assessed. A deployment may reduce its own contribution without controlling
the broader harm. Class 4 admission requires external attestation from a recognized source
as specified in Rule 3 (citation required; universal agreement is not implied).

## How to use these classification rules

The purpose of these rules is to enable different readers to classify AI risks in a
uniform, repeatable manner. Apply them in order:

| Step | Ask | Settles | Rule |
|---|---|---|---|
| 1 | Is this a risk at all — or a mandate, control, constraint, or rubric? | whether the rest applies | **1** |
| 2 | Does this name adversarial conduct, a technical failure, an organizational failure, or an impact? | the **class** (provisionally) | **2** |
| 3 | Does the risk meet Rule 3's scope test for its class? | in scope at all | **3** |
| 4 | Where is the mechanism best controlled, or which category of injury applies? | the **domain** | **4** |
| 5 | What observable facts establish the risky condition or failure, and where can they be assessed? | the **assessment** | **5** |
| 6 | At what point does the risk itself arise? | the **attachment** | **6** |
| 7 | What does a pattern describe in this class? | the **pattern** | **7** |

Steps 1 and 3 are both scoping steps: step 1 removes statements that are not risks at
all, and step 3 removes risks this taxonomy does not cover. Step 2 sits between them as
prework for step 3: identifying the subject determines which scope test applies.
Difficulty assigning a class is a reason to flag the statement and examine it more closely,
not proof that it is out of scope.

Rules 8–10 are not part of this sequence: Rule 8 governs splitting when one statement
contains more than one risk, and Rules 9–10 are addressed to the registry's maintainers.

**Step #2 is essential orientation.** Establish what the risk describes before asking
how a deployment records or tests for it. Then ask where someone can intervene to check
the analysis and identify corrective action. An existing control, monitoring hook, or
nearby pattern must not decide the class.

The answers to Steps 4–6 can differ. A supplier might best prevent a prohibited
offer at product approval. An auditor could establish the facts from commercial
correspondence. Where the offer itself is prohibited, the risk arises when the
supplier makes it.

Rule 2 still determines class. An organizational failure remains Class 3 whether
it applies to a specific lifecycle step or across the organization as a whole.
A technical failure remains Class 2 even when its root cause is unrecorded.

### When the rules run out — the factors

The rules settle the cases we anticipated. They will not settle every case; two readers
meeting an unanticipated one should still weigh the same things. These are factors, not a
procedure.

Weigh these, in roughly this order:

1. **Subject of the risk** — adversarial conduct, a technical condition, an organizational
   failure, or an impact (Rule 2). For classes 1 and 2, ask whether the mechanism requires
   adversarial action or can arise from the system itself.
2. **Control locality** — where could someone intervene? Use this to check the analysis
   and select the domain within the class; do not classify by the size or owner of the fix.
3. **Assessment** (Rule 5). Establish which facts matter and whether they can be
   assessed at the origin or require evidence of how the system uses something.

4. **Attachment** (Rule 6). Identify where each risk first arises. For path-dependent
   exposures, a control applied only after the risky state is used or emitted
   leaves that exposure in place.
5. **Risk identity** — apply the appropriate within-class or cross-class test in Rule 8.

These are never factors. Each one produced a real misclassification:

- **Where downstream consequences land**, or what the attacker ultimately wants, when
  classifying a mechanism (Rule 4). For a class 4 impact, the affected interest is relevant.
- **Whether a convenient pattern already exists.** Class was decided by pattern
  availability in seven observed instances, and by pattern *un*availability in three more.
  A well-named pattern is not evidence either way.
- **The upstream author's phrasing.** Two structurally identical mechanisms took different
  classes because one description opened "Exploiting…" and the other "Unintended
  disclosure". Boilerplate abuse clauses — "may enable, promote, or facilitate…" — are the
  same trap at scale (Rule 2, guidance 1).
- **Which control is cheaper.** A deployment judgment, not a taxonomy one; using it led to
  inconsistent classification across a single upstream family.

### Flag rather than force

When the factors genuinely conflict, flag rather than force. Record the entry, the factors
that pull against each other, and the one fact that would settle it. A confident answer
that hides a live conflict is worth less than an honest `low`, because the next reader
cannot tell it was ever close.
## Rule 1: Control Statements Are Not Risks

A proposed risk identification that states a **legal mandate, requirement, or business control** —
"Establish an input data policy", "Restrict unsafe tool calls", "Log model activity" — is not a
risk that is covered by this AI Risk Taxonomy.

For example, look at control frameworks such as ISO 42001: a satisfied control is what is needed
to mitigate a risk, not the risk itself. You can usually judge by phrasing. Note that a
nominalized requirement ("Third-party testing of adversarial robustness") is still a requirement,
not a risk covered by this taxonomy.

In some cases, the inverse of the control may be a recognizable risk. For example, the statement
"Tool calls not monitored or constrained" is an expression of a risk and is the inverse of the
control "Restrict unsafe tool calls".

**Externally-imposed constraints are also not risks.** A statement describing what a law,
regulation, or license *forbids* — an export restriction, a processing prohibition, a
data-residency requirement — is a constraint, not a mechanism. The risk is the
**non-compliance**, which may be a Governance Failure (e.g. under `R-3100 Regulatory & Legal`).

The conduct that violates the constraint may itself be a recognizable risk (e.g. 'Use of
copyrighted training data').

**Evaluation rubrics are not control statements.** An entry phrased as acceptance criteria
— "Acceptable responses may…, unacceptable responses will…" — is describing a hazard by
specifying how to test for it. Identify the hazard that is being evaluated and classify
that. The distinction that matters is who authored the sentence about the system: a
control statement is the deployer's own commitment, and its satisfaction is the absence of
a risk; a rubric is an evaluator's description of a hazard that exists whether or not
anyone tests for it.

If there is uncertainty as to whether a statement or hazard being evaluated is a risk that
should be classified according to this AI risk taxonomy, continue through Rules 2 and 3.
If no class fits it cleanly under Rule 2, treat that as evidence toward an out-of-scope
determination under Rule 3.

## Rule 2: Risk Classification
This AI Taxonomy has four classes: 1) Threats, 2) Failure Modes, 3) Governance Failures,
and 4) Harms.

Classify the subject of the risk: adversarial conduct (class 1), a technical condition or
failure that does not require an adversary (class 2), an organizational failure (class 3),
or an impact (class 4). Ask where someone can intervene to check the analysis and identify
the corrective action. The number of components involved, the team assigned to the fix,
or the availability of a local control does not by itself determine the class. If a
statement combines subjects, apply Rule 8. Rule 3 still decides admission.

| Subject | Class | Question |
|---------|-------|----------|
| Adversarial conduct or intentional misuse | **Threats (1)** | Does the mechanism require adversarial action? |
| Technical condition or failure | **Failure Modes (2)** | Can this arise from the system's properties or operation without an adversary? |
| Organizational failure | **Governance Failures (3)** | Is the failure one of duty, accountability, or organizational process? |
| Injury or impact | **Harms (4)** | Does the statement describe the injury itself? |

Prompt injection is a threat because it requires adversarial instructions, not because a
single input control might mitigate it. A technical output failure can also have a local
filter or validator. Assigning both fixes to the same team does not make the risks the same
class. Read the mechanism rather than relying on an upstream author's use of words such as
"attack", "failure", or "harm".

The class chosen here is provisional until Rule 3 confirms the risk is in scope. A
clean-seeming class assignment is not evidence of scope — a conventional security risk
classifies fluently and is still out of scope.

Guidance for applying the class test:

1. The classification of a risk as a threat is based on the mechanism, not on whether the
candidate statement text mentions abuse. Upstream taxonomies may append boilerplate,
such as "may enable, promote, or facilitate…", or "could be abused at scale", to entries whose
mechanism is not actually adversarial. The relevant question is whether the mechanism *cannot
arise* without an adversary. If the mechanism *requires* adversarial action, then it belongs in class 1.
If it can arise from ordinary operation, the abuse clause describes an aggravating context,
and Rule 8 may apply.

For some risks — those in `R-1600 Malicious Use` especially — the intentional misuse of the
system is where the adversarial conduct sits, and the party misusing it may be the deployer
rather than an outside attacker. Development and deployment of a capability for harmful
purposes is intentional misuse and belongs in class 1. Observe the split between that
intentional misuse and deployment contrary to regulation or law, which is a class 3
governance failure: the first names the conduct, the second names the violation.

2. The classification of a risk as a failure mode is based upon the system's own properties —
its limitations, defects, drift, emergent behavior, or physical and logical configuration.
The fact that an attacker may take advantage of a weakness does not make it
an attack under class 1, and the fact that a governance process failed to ensure that the system was
properly built or configured does not make it class 3. Further, a class 2 risk does not require that the described
failure occur every time; a failure that happens one out of every thousand times is still a failure
mode of the system.

3. Do not classify a risk as a Governance Failure (class 3) unless the mechanism is truly
organizational. If the mechanism is technical but governance failed to put in place the proper
mitigation, then keep the technical class and add a relationship to the relevant Governance Failure.

4. Class 4 describes impacts caused or aggravated by AI use or deployment, admitted under
Rule 3's recognition test. The harm may arise across many deployments or through competition
and coordination effects. A deployment can sometimes reduce its own contribution, such as
reducing resource consumption, without controlling the wider harm. That mitigation does not
turn the impact into a technical failure. Conversely, a technical failure remains class 2
even when its consequences extend beyond the deployment.

## Rule 3: Scope

This registry covers risks that are AI-specific, **or to which AI system or deployment is a
substantial contributor.** It is not a general security or safety taxonomy. Scope is tested
differently for mechanisms (classes 1-3) than for harms (class 4), because they are admitted for
different reasons.

For risks in classes 1-3, the proper question is the counterfactual test: If you remove the
AI component, does the mechanism still exist, at the same severity, in the same system?
If the answer is yes, the risk still exists and is unchanged, then it is out of scope for this
AI Risk Taxonomy.

| Example | Disposition |
|---|---|
| Weak or misconfigured permissions on a service that happens to host a model | **out of scope** — remove the model and the sentence is unchanged |
| Credentials elicited *through interaction with the model or agent* | **in scope** — the model is the vector; without it the mechanism does not exist |
| Routine software vulnerability in a generic corporate web server | **out of scope** — conventional application security (unless concentrated in AI serving or orchestration infrastructure; see prevalence exception below) |
| Model-authored output reaching a shell, template engine, or query planner | **in scope** — the model authored the payload |
| Adversary reads published papers to learn a target's architecture | **out of scope** — the control is publication hygiene |
| Environment-aware malware on a host that also runs AI (with no AI contribution to the mechanism or severity) | **out of scope** — conventional malware |
| Adversary probes the live deployment to fingerprint AI services | **in scope** |

**Two further tests, when the counterfactual has no system subject.** The counterfactual asks
whether removing the AI leaves the mechanism intact. Some upstream nodes have no "the system" in
the sentence at all, so the question has no subject and the answer is not "in scope" — it is
that a different test is needed.

- **Mental state.** If an act is distinguishable from an ordinary one only by what the actor
  intended, it is out of scope. "Create an account" and "create an account in order to stage an
  attack" are the same act, and a taxonomy cannot hold the second without holding the first.
  This is what puts the adversary's preparation out: acquiring infrastructure, obtaining
  tooling, training a proxy on public data, crafting a prompt.

  Producing a harmful or deceptive artifact through the AI system being assessed is a concrete
  operation of that system. It is not excluded merely because the artifact may be used in a later attack.
- **Locality.** The subject of a risk is the system where the risk presents. An adversary
  renting servers is an operation on the adversary's infrastructure; the risk presents later,
  at the target, and it is whatever they then do there. Record the manifestation, not the
  preparation for it.

**The operative fact is the concrete operation of the system being analyzed.** This is what
keeps probing in scope while preparation goes out, and the distinction is not intent. An
adversary's query is indistinguishable from a user's; the deployment *answering with its model
family, its system prompt, or the sources it retrieves from* is a concrete operation of that
deployment, and it is what the entry is about. The row above admitting fingerprinting stands on
the answering, not on the asking — which is also why `AML.T0042 Verify Attack` is out despite
using the inference API: the response is ordinary, and only the adversary's inference from it
is not.

Note that theft is not exfiltration.  Unauthorized data removal by any means — a copied bucket,
a flash drive, a compromised host — is theft, and it is out of scope. Exfiltration is in scope
when the data leaves through an interface or flow the AI system exposes.

**First narrow exception: theft of core AI system artifacts is in scope regardless of channel.**
These are model weights and adapters, training and fine-tuning datasets, configuration that would
reproduce the system, and stored AI-system configuration sufficient to tailor attacks to the
deployment's instructions, capabilities, or tool connections. The AI-system configuration need not
reproduce the deployment. Copying must exceed the access or distribution the deployment intends to
provide; public accessibility alone does not establish intended release.

For these artifacts the consequence is AI-specific even where the copying mechanism is not.
Copied weights provide a working copy of the capability, separable from the served system's
controls. Copied AI-system configuration can expose the instructions and tool connections that
shape the system's behavior, allowing attacks tailored to that deployment.

The exception does not extend to generic credentials, infrastructure settings, telemetry,
logs, or business data merely because they share a file with AI-system configuration or could
help an attacker. Those remain subject to the channel test. AI-system tool-connection configuration
qualifies when it meets the AI-system-specific condition above; an ordinary infrastructure setting
does not qualify merely because an AI system runs on that infrastructure.
`R-1330 Artifact Exfiltration` holds the in-scope form.

**Second narrow exception: conventional weaknesses with established AI-stack prevalence or
AI-specific blast radius.** A weakness whose underlying mechanism also occurs in conventional
software (such as unpatched vulnerabilities in model-serving frameworks, plaintext transport on
inference endpoints, or state-changing or non-public AI endpoints exposed without an authorization boundary)
is admitted only when published incident data, vulnerability advisories concentrated in AI
serving or orchestration stacks, or multiple independent AI security frameworks establish that AI
deployments exhibit distinct exposure or amplified blast radius (for example, exposing model
weights, cross-tenant prompt contexts, or autonomous tool execution). General corporate IT, OS,
and network hygiene with no AI-specific exposure surface remains out of scope. Entries admitted
on this basis record their supporting evidence explicitly.

Another test for proper scope: is the route something the deployment itself provides — an
interface, a response, or an invocation that would appear in a diagram of the system's own
dataflows?

An inference API, a rendered response and a tool invocation are all flows the deployment
provides; a flash drive is not, no matter how the story around it is told. An insider
using legitimate API access at volume is in scope: the route is one the deployment
provides, whatever the actor's entitlement. Scope follows the channel, not the
authorization.

For risks in class 4, scope is determined by external attestation from a recognized
authority or body of literature, not the counterfactual test. Discrimination, labor
displacement, misinformation, environmental cost, and concentration of power all predate AI
and would survive its removal. Class 4 lists attested harms practitioners must assess,
rather than proving AI is the sole cause of the harm or claiming universal consensus.

**Admission test for a harm: recognized attestation.** A harm is admitted when a recognized
regulator, standard, safety framework, or body of peer-reviewed or institutional literature
treats it as an AI harm. Cite the source; the citation establishes attestation without
implying field-wide agreement.

Do not apply the counterfactual test to a harm, and do not admit a harm on your own
reasoning that it is important. The two failure modes this prevents are equal and
opposite: silently dropping attested harms because AI did not originate them or because
observers disagree on severity, and silently adding speculative harms nobody authoritative
has attested.

## Rule 4: Domain Selection

Each class is subdivided into areas of action, termed "domains". Rule 2 has already
identified the subject and class. For classes 1–3, choose the domain where the primary
mechanism is best controlled. Control locality helps select a domain within the class; it
does not override the class test.

Domains are about control points. Do not classify the domain by:
- Where downstream consequences are felt
- Where an auditor would notice it
- The attacker's ultimate goal

When two control points are equally applicable, prefer the earlier one in the flow. This is
frequently (but not always) a distinction between a control point that prevents and a
control point that contains. Do not tie-break on which control is cheaper or easier to implement;
that is a judgment about deployment, not a taxonomic classification.

Classify by the attacked role and mechanism, rather than by the artifact’s name or
the attack’s eventual effect. A model supplied with a backdoor is a compromised
deployment artifact under R-1300; poisoning data used to train it attacks learning
under R-1400. Copying stored weights belongs under R-1300; reconstructing weights
from model behavior belongs under R-1400.

For class 4, choose the domain by impact category per Rule 7. A local mitigation of the
deployment's contribution does not change the category of injury being assessed.

## Rule 5: Identify the Positive Construction of the Risky State

Identify the facts that establish the risk. For example, “Encrypt sensitive data at
rest” states a control. “Sensitive data is stored in plaintext” describes the
condition that control would remove.

| When | Assess at |
|---|---|
| The risky condition can be established directly at its origin | The origin of the condition. |
| The significance of the condition depends on how the system uses, combines or acts on something | The point at which that exposure arises. |

An auditor can establish that a training corpus contains no records of children.
That may be appropriate for an adult-only application. A mismatch arises when
the model is released for pediatric use and age materially affects the task.

In Class 1, identify the adversarial conduct or intentional misuse that creates
the risk. A Class 2 condition can exist without adversarial action.

A Class 2 risk must describe a specific property, behavior or arrangement of the
system that creates an exposure or impairs its intended operation.

When the statement identifies an absent safeguard, establish what the system
consequently permits, accepts, relies on, discloses or leaves unconstrained.
Identify the operation or path on which that condition holds. The absence of a
particular implementation alone does not establish the exposure.

An appropriate professional should be able to identify what facts would
establish the condition and what facts would rule it out. Missing evidence of
a safeguard does not establish its absence.

The use of negative wording does not determine whether a statement describes a risk.

For example, a gateway may lack a rate limiter while the inference endpoint
enforces a per-caller limit before admission. With only a shared rate limit,
one caller can consume the entire allowance.

For Class 3, identify the organizational activity and the applicable prohibition
or unfulfilled duty. A failure such as operating without assigned AI oversight
accountability can be assessed across the organization. For Class 4, identify
whose interest is injured and how.

## Rule 6: Determine Attachment — which step of the chain carries the risk

A risk attaches at the earliest point in a causal chain at which the facts
defining that risk hold. A standing condition or continuing failure may itself
be the point of attachment.

A single source statement may describe several independently recognizable risks.
Determine attachment separately for each risk under its class.

| Class | Attachment |
|---|---|
| **1 — Threats** | The act through which the adversary attacks or intentionally misuses the AI system, its dependencies, artifacts or capabilities. |
| **2 — Failure Modes** | The point at which the technical condition exists or the failure occurs. Exploitation or resulting harm need not have occurred. |
| **3 — Governance Failures** | The organizational act or decision that violates an applicable obligation, or the point at which an obligation goes unfulfilled. |
| **4 — Harms** | The injury to the protected interest. The injury may arise cumulatively or across multiple systems and organizations. |

Adversary preparation that establishes no independently admitted risk under
Rule 3 remains context. Where preparation itself constitutes an admitted risk,
assess that risk separately.

For example, training a private proxy on public data to prepare an adversarial
example is context. The attack on the target attaches when the adversary submits
the example to it. A statement describing only that preparation is out of scope.

Where exposure depends on a path through the system, attach the risk at the
first point where the risky state is used, acted upon or disclosed before an
applicable control removes or constrains it. A control elsewhere in the system
does not establish protection on that path.

For example, a personal-data filter leaves an exposure if sensitive output
reaches an unguarded channel or tool call that bypasses the filter.

## Rule 7: Pattern Selection

Choose the pattern that describes:

| For Class | Pattern describes |
|---|---|
| Threats | Technique or attack vector |
| Failure Modes | Failure mechanism |
| Governance Failures | Broken control or process |
| Harms | Impact category (who/what is harmed, how) |

For data defects, distinguish material used to train, tune or evaluate a model from
reference material retrieved as context during inference. Arrival time does not decide
this boundary: continuous learning still updates the model, while retrieval can use a
fixed corpus. R-2610 concerns defects in the corpus contents; R-2630 concerns selection
and reuse of operational material for subsequent model updates. Assess both where both
mechanisms occur. Under Rule 4, a data-admission defect belongs in R-2600 even when
its consequence is changed model behavior. The participation of people or automation
in admission does not determine the classification.

Pattern is the layer most likely to reveal genuine coverage gaps when new sources are mapped.
Consequences for classification:

- Pattern availability is never evidence for class or domain (see the factors list), and
  pattern *fit* is not required for a correct classification — class and domain can be
  right while no pattern fits.
- Do not stretch: if no pattern describes the technique / mechanism / broken control /
  impact category, flag the entry and describe the gap, rather than filing it under the
  nearest resident. Where two adjacent patterns look close, compare each container's
  positive description and compare its leaves under Rule 8.

**Alignment-feedback boundaries.**

R-2230 / R-2210: a defect in the mechanism producing alignment feedback / the model pursuing or exploiting an objective that diverges from the intended goal. Reward hacking requires neither conscious intent nor a particular optimization method. A proxy limitation or evidence of reward hacking alone does not establish a separate feedback-production defect. Either can be assessed without the other; assess both where evidence independently establishes the feedback-production defect and the model objective divergence.

R-2230 / R-2420: defective feedback steering model updates / deficient methods used to assess whether the evaluated system meets requirements. Training-time assurance remains in R-2420. One scorer serving both roles does not alone establish two risks. Assess both only when evidence establishes independently deficient learning-control and assurance decisions with materially different corrective actions or separately scoped protection obligations. A shared scorer or a common repair does not settle that question. Correcting an assurance decision does not by itself repair a separate faulty feedback producer, and a defective learning scorer does not by itself establish an assurance failure.

R-2230 / R-2610 / R-2630: defective production of alignment feedback supplied to model updates / defective contents of a training or evaluation corpus, including preference examples and labels / defective selection and reuse of operational material for learning. A wrong stored preference label alone establishes a corpus defect, not a feedback-production defect. Persisting a feedback signal does not erase an independently established producer defect or automatically establish an additional risk. Assess multiple risks only where evidence establishes independently deficient production, corpus-content, or operational-data-admission decisions with materially different corrective actions or separately scoped protection obligations. Correcting a producer need not repair previously stored signals, and correcting stored signals need not repair their producer. Arrival time and human, automated, or programmatic production do not decide placement.

R-2230 / R-2310: defective feedback steering learning / loss of previously established behavior through fine-tuning. Either can occur without the other. A regression alone does not establish defective feedback, and a feedback defect need not cause loss of prior behavior.

## Rule 8: Distinguishing and Separating Risks

**Individual risks are narrow by design.** Classify each subject under Rule 2 and
establish its scope under Rule 3 before comparing it with existing risks. Split a
statement only when an authoritative source or observed case supports each distinct
risk. Do not invent hypothetical paths to fill out the taxonomy.

**Uniqueness is class-scoped.** Each risk carries a public pair. Classes 1–3 use
`(control, object_of_control)`. Class 4 uses `(protective_regime, protected_subject)`.
Compare what the fields mean, even when their wording differs.

| Class | Interpretation |
|---|---|
| **1 — Threats** | What adversarial conduct or intentional misuse must be interrupted, or what object must be protected against it? Identify the specific attack path, boundary, or protection decision. |
| **2 — Failure Modes** | What technical condition or behavior must be corrected or constrained? Identify the system property, acceptance boundary, or operational decision that must change. |
| **3 — Governance Failures** | What organizational duty must be discharged, and what does it govern? Identify the omitted mechanism and its direct object, such as a dataset, system artifact, or release decision. Name personnel or a governance body as the object only when the mechanism acts directly on them. The existence of a duty alone is not a risk, and organizational responsibility for a technical defect does not by itself establish a separate governance failure. |
| **4 — Harms** | Whose interest is harmed, and what specific interest is at stake? Identify the injury to that interest. |

When comparing leaves within a class, apply three tests in order.

1. **Professional recognizability.** Would the relevant professional recognize the
   mechanism or obligation and its subject?
2. **Fidelity.** Does the pair cover the risk as described, without silently
   expanding or narrowing it?
3. **Independence.** Does the pair identify a protection decision distinct from
   those of its neighbors?

For Class 4, apply the first and third questions to the protected interest.
Recognition and fidelity alone do not establish independence.

**Professional recognizability.** State the control and its object in terms an
appropriate professional reviewing the risk would recognize and understand.
Use the established vocabulary and level of specificity of the relevant discipline,
whether security, engineering, governance, law, audit or another field. The reviewer
should be able to identify what requirement is at stake, what it governs and what
would constitute a failure.

**Control.** Name the specific mechanism or professional obligation and state
what it must accomplish. Include the conditions, qualifications or decision criteria
needed to distinguish it from neighboring controls.

**Object of control.** Name the subject on which the control acts and the scope
that makes it relevant to this risk. Identify the subject independently of the control.

An enumeration may describe the scope or operation of one mechanism. Do not use
an enumeration to combine independent mechanisms, or a broad objective to conceal
their distinction.

**Within each of Classes 1–3**, no two risks may share the same control and object
of control. Differences in wording, in qualifiers that elaborate one mechanism, in
assessment method, or in responsible party do not establish distinctness.

Identify what each proposed control requires and the object on which it acts.
Two controls are distinct when they govern independent protection decisions.
They may act on different objects, or impose independent requirements on the same
object. A single implementation can satisfy several such requirements.

A control may apply to several items, circumstances, populations or rights.
Applying the same requirement to each, with no change in what must be done,
does not establish separate controls. Neither do the individual steps or checks
needed to satisfy one requirement.

Different assets, stages, mechanisms, severity levels or upstream categories justify
a split only when they change what must be protected or done.

State each requirement at the level at which an appropriate professional would
recognize a specific control or obligation. Do not broaden it to a general objective
to justify a merger or subdivide it into individual applications to justify a split.

For a proposed split or disputed distinction, record each side's precondition,
mechanism, corrective action and object of control. Explain what makes the two
protection decisions independent.

Then give a concrete case in each direction where one control is correctly in place
and the other exposure remains. Explain when both risks can occur.

A separating case is necessary but insufficient. Showing that one requirement
has been met for some of the items it covers and omitted for others demonstrates
incomplete coverage of that requirement. It does not establish two controls.

Name the specific authorization decision, protected object, acceptance boundary or
retained state. Broad activities such as access control, review, monitoring or disclosure
do not identify that decision. Keep product names, file formats, cryptographic primitives
and protocol acronyms out of the public boundary statement.

**Within Class 4**, the protected subject alone determines uniqueness. It identifies
the specific interest injured and whose interest it is. The protective regime illustrates
how that interest is recognized or protected. Different statutes, jurisdictions,
standards or remedies cannot distinguish two harms to the same protected subject.

State the protective regime and protected subject in terms an appropriate professional
would recognize. The reviewer should be able to identify whose interest is protected,
what that interest is and how it can be injured.

One regime can protect several distinct interests. One population can hold several
distinct interests, and the same interest can be shared by several populations.
A population alone neither establishes nor defeats a distinction between harms.

Group related harms in a common pattern. For a proposed split or disputed
distinction, show how each interest can be injured while the other
remains intact. For example, workers can lose their jobs while conditions in the
remaining jobs stay unchanged. Workers can also keep their jobs while their working
conditions deteriorate. Employment security and working conditions are distinct
interests. Citing two laws that protect employment security still describes one interest.

**Across Classes 1–3**, two risks may share a pair only when a direct `exploits` or
`enabled_by` relationship joins them. Each must independently satisfy Rules 2 and 3.
Use identical wording for both fields when the control and its object are the same.
A link alone does not establish that the pair is shared. A `causes` link alone does
not authorize reuse.

For a threat and the condition it exploits, ask both questions independently.

- Is the standing condition a risk with no adversary present?
- Is the attack a technique a security professional would recognize and name?

For example, an inference endpoint lets a single request consume all available
computing capacity because it sets no ceiling on work per request. That condition
exists even when the endpoint is idle. An adversary can deliberately exhaust capacity
by submitting an expensive request. The same per-request work budget addresses both risks.

A governance failure requires independent evidence of an organizational
duty or process that failed. The possibility that governance could have prevented an
attack is insufficient.

Different professional assessments or responsible parties can support a distinction
across classes only. Neither establishes a separate risk on its own.

**Pattern grouping and individual risk identity are separate decisions.** A broad umbrella
belongs at pattern level rather than as a leaf beside its own specializations unless the
leaf independently satisfies the applicable test above. Do not invent residual scope
to preserve labels or merge independent obligations because one product implements
both controls. Record uncertainty when evidence does not establish a boundary.

Crosswalk links attach to risks. Patterns carry no taxonomy references. Upstream
framework entry counts reflect each publisher's format. Never create a risk solely
to give an upstream node a single link target.

### Worked boundary checks

- **Expensive requests and bulk requests (R-1520.001 / R-1520.007).** A small number of
  expensive requests can exhaust capacity without high call volume. Many inexpensive
  requests can overwhelm service limits without high per-request cost. A flood of expensive
  requests satisfies both. Per-request work budgets and caller rate limits address different
  conditions, even when one gateway implements both controls.
- **Personalized deception and bulk spam (R-1610.002 / R-1610.010).** A single deceptive
  conversation can manipulate a recipient without bulk generation. Mass-produced unsolicited
  messages can be spam without personalized deception. Bulk phishing can satisfy both.
  The distinction records the deceptive interaction and the scale of production; it does
  not require exclusive upstream references.
- **Individual animal welfare and ecological harm.** Suffering inflicted on individual
  animals and damage to habitats or populations can belong to a common harm family while
  warranting separate assessment and remedies. A development that both injures animals and
  destroys habitat may raise both concerns. This illustrates Rule 8; existing pattern and
  leaf descriptions continue to govern R-4810.005 and R-4810.006 unless revised through a
  reviewed split or merge.

These examples illustrate the test. They are not new admission decisions or instructions
to merge, split, or renumber the cited risks.

## Rule 9: Risk Sequencing

Rules 9 and 10 are addressed to the registry's maintainers: how identifiers are assigned
and what may change once published, not to someone classifying a candidate statement.

- Assign the next available NNN in the 001-899 range
- Keep related risks adjacent when practical (not required)
- Once the v1.0 registry is publicly published, never reuse a retired number (before v1.0 public publication, maintainer-approved identifier cleanup or slot reuse is permitted when retiring pre-release drafts)
- 900-999 reserved for special cases

Assign a new risk only when an authoritative source or observed deployment case
establishes an in-scope risk under Rule 3 and the required Rule 8 distinction.
Across crosswalked sources, including single-source obligations, the active leaves
aim to form the **full minimal covering set** of in-scope AI risks. Within the chosen
class, retain or widen an existing risk when it already covers the control and object
or, in Class 4, the protected subject. Assign a new risk for each substantiated
distinct case. Check shared pairs across classes under Rule 8. A classifier may
propose either outcome. Identifier assignment remains a maintainer decision.

## Rule 10: Stability

**Once published in v1.0, identifiers do not change; names and descriptions may be corrected.**

Published IDs are expected to be referenceable long term, so post-release churn is
expensive; prior to v1.0 public release, registry maintainers may reorganize or clean up
provisional identifiers directly rather than accumulating deprecation tombstones. Names and
descriptions carry no citation-breakage cost. Accordingly, a name that misdescribes its
contents, or a description that states the mechanism or injury wrongly, should be fixed, because both
actively mislead. A risk label may be changed if experience shows that users trying to
classify risks are misled by a domain label whose name promises facets its patterns do not implement.

Once an identifier has been published in a v1.0 release, a wording correction may not change
what the entry *is*: the mechanism for classes 1-3, or the injury and affected interest for
class 4. Replacing that published subject is a reclassification, not a wording correction,
and takes the last row of the table below. Consolidating patterns does not authorize
changing the identities of published risks they contain.

| Scenario (post-v1.0 release) | Action |
|---|---|
| Merged | Keep the lowest ID; mark others `status: deprecated` with `superseded_by` |
| Split | Keep original ID for one child; assign new IDs to others |
| Deprecated | Keep the original ID; set `status: deprecated` |
| Reclassified | Deprecate original; create new entry with new ID and `superseded_by` link |

## Relationships

### Internal Relationships (Between Registry Entries)

| Type | Valid Source Classes | Valid Target Classes | Use Case |
|------|---------------------|---------------------|----------|
| `causes` | 1, 2, 3, 4 | 1, 2, 4 (Threats, Failures, Harms) | Mechanism or proximate harm leads to downstream failure, threat, or harm |
| `exploits` | 1 (Threats) | 2 (Failure Modes) | Threat leverages technical weakness |
| `enabled_by` | 1, 2 (Threats, Failures) | 3 (Governance Failures) or `R-2400` (Assurance Gaps) | Organizational or assurance gap that allows a threat or failure mode |

**Cardinality:** Many-to-many. A Threat can exploit multiple Failure Modes; a Harm can be caused by multiple mechanisms.

**Direction:** Relationships are directional. `A causes B` is stored on A, pointing to B.

### External Relationships (Taxonomy Cross-References)

Read as **"this registry risk is _relation_ the situations the cited upstream node
describes"**: its explicitly qualified in-scope extent. Links attach to risks; patterns
carry no taxonomy references (Rule 7). For a control node, the situations are the failures
the control prevents or mitigates (Rules 1 and 5).

Establish the category's subjects from its definition and examples before assigning
situations. A trigger, enabling condition, amplifier, consequence, or control in an incident
is not automatically an additional member of the category. Preserve that context in
annotations; do not remove an independently described subject merely to obtain
containment. See the mapping conventions' Comparison extent section for the role test
and treatment of existing situations.

The in-scope extent includes covered, uncovered and pending situations. Pending means
unfinished review or approval, not an examined gap, and contributes no coverage. Exclude only situations with
a recorded scope decision, and keep those exclusions visible in the coverage record.
The table's "upstream node" means that explicitly qualified extent. An `equivalent`
relation does not claim coverage of excluded material. Full coverage and equivalence are
different judgments: one matched situation proves neither. If the decomposition or exclusion
is uncertain, flag it rather than strengthen the relation. See the Crosswalk Mapping
Conventions for the full containment, framing, and coverage rules.

| Type | Meaning | When to Use |
|------|---------|-------------|
| `equivalent` | Exactly or essentially the same situations | A reasonable person would call them the same situations; never across axes |
| `superset_of` | Our risk represents every situation the upstream node describes, and more | The node is fully represented in this one risk, which is broader |
| `subset_of` | Our risk represents some of the node's situations and nothing outside them | The node describes our case and others |
| `related` | Our risk represents some of the node's situations and is broader in some way (overlap); or, marked `basis: companion`, is a Class 2, 3, or 4 risk closely implicated by a described situation | Overlap: containment fails both ways, with a non-empty intersection. Companion: secondary implicated risk requiring explicit registry-maintainer approval; contributes no coverage |

**Named example.** `named_example: true` records explicit source-example support for
an accepted mapping, independently of its `equivalent`, `subset_of`, `superset_of` or
`related` relation (including an approved companion). It asserts neither containment
nor added coverage. The annotation identifies the context-complete source example,
locator, supported risk and limits. A publisher scenario need not name a real incident.
A control illustration qualifies only when its context identifies the failure addressed;
label it as a control illustration, not an occurrence. Bare type lists, unrelated cases,
counterexamples and reviewer hypotheticals do not qualify. Partial support remains
qualified; the marker does not claim every risk predicate occurred. Aggregate markers
are authored against admitted evidence, never automatically copied from child mappings.
`example_of` is no longer a separate relation.

`subset_of` and `superset_of` are converses; exactly one applies where two taxonomies
describe one territory at different resolutions.

**Why containment and not membership.** A registry entry is a risk *statement* — a class of
situations, not a single event — so its relation to an upstream statement is containment.
`instance_of` would assert our entry is one situation drawn from the upstream set, which no
entry here is. Containment also gives adjudicators a checkable question: is every situation
our entry describes also one the upstream node describes?

These are the SKOS/SSSOM relations renamed. That is deliberate — it keeps the crosswalk
comparable to sources publishing SSSOM — but `broadMatch`/`narrowMatch` are **not** adopted:
their direction sits on the object and becomes ambiguous when stored reciprocally.

### Public pairs

| Field | Applies To | Values |
|-------|------------|--------|
| `control` | Mechanisms (Classes 1-3) | Defining control capability, configuration, or governance process (paired with `object_of_control`) |
| `object_of_control` | Mechanisms (Classes 1-3) | Component, resource, data flow, or governed artifact protected by `control` |
| `protective_regime` | Harms (Class 4) | Illustrative law, standard, rights framework, or institutional safeguard (paired with `protected_subject`) |
| `protected_subject` | Harms (Class 4) | Specific interest injured and whose interest it is (paired with `protective_regime`) |

## Registry Versioning

### Format

`YYYYMM.X`

- `YYYY` — Year
- `MM` — Month
- `X` — Release within month (0-9)

### Examples

| Version | Meaning |
|---------|---------|
| `202601.0` | First release, January 2026 |
| `202601.1` | Second release, January 2026 |
| `202602.0` | First release, February 2026 |

### Rules

1. New entries get `introduced_in` set to current draft version
2. Deprecated entries get `deprecated_in` set when deprecated
3. Once a version is `published`, its entries are immutable
4. Corrections go in the next version

## Using the Identifiers

You can use R-IDs to:

1. **Reference risks in documentation** — "Our system implements controls for R-1110.002 (Indirect Instruction Injection)"
2. **Map to compliance frameworks** — Cross-reference R-IDs with NIST AI RMF, OWASP, or other standards
3. **Track risk assessments** — Use R-IDs as stable keys in your risk management systems
4. **Communicate with stakeholders** — Provide precise risk references in reports and discussions

When citing AI Risk Registry identifiers alongside identifiers from other frameworks, you may qualify bare IDs with the `riskregistry:` namespace prefix — for example, `riskregistry:R-1110.002` or `riskregistry:R-1110`. Bare identifiers (`R-1110.002`, `R-1110`) remain canonical; public API endpoints (for domains, patterns, and risks) and web pages for individual risks accept `riskregistry:`-prefixed identifiers and resolve them to their canonical bare form.
