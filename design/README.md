# RI-2's design documents

These documents describe the design of RI-2, the reference implementation of the Open PGC
Standard. They state what holds now. Each change to the design updates the documents it touches in
the same commit, and records the decision in `DESIGN.md`. Every release carries them as they stand.

A citation names a design document with the word "design", as in "design 2a §7.4". A bare label,
such as `6c` §7, names a part of the PGC standard.

## Reading order

Read design 1c first. It explains the whole model in plain English, through one small shop. Then read
design 1b for the terms, design 1a for the theory, and design 2a for how independently governed domains
form one system. Parts 3 and 4 serve implementers.

## The set

Each part changes for its own reason, and that reason sets how long its documents stay as they are.

| Document | Covers | Changes when |
|---|---|---|
| **Part 1 — The model** | | The model itself changes |
| `1a_design_model_and_foundation.md` | How a system is partitioned and who owns each part; policy and behavior; transactions; completeness and closure; stated in words and in set notation | A new model replaces this one |
| `1b_design_terms.md` | One name for each thing, how to cite documents, and every retired name | A new concept needs a name. Retired names stay listed for good |
| `1c_design_model_layers.md` | The model's five layers in plain English, told through one small shop: what a specification can say, the rules it obeys, what a release holds, what happens when it runs, and who and what makes it real | An idea in the model changes |
| **Part 2 — Composition** | | The way parts combine changes |
| `2a_design_systems_subsystems_and_federations.md` | The stakeholder and governance views; authority; communication between domains; manifests, acceptance, joining and leaving; NHC-OS as the test case | A federation mechanism changes, such as service contracts or consent |
| `2b_design_domains_and_subdomains.md` | What a domain owns; subdomain laws; promoting a subdomain to a domain | Ownership or subdomain rules change |
| `2c_design_system_actors_framework.md` | The roles that plan, govern, deliver, use and operate a system; which role leads each part of a change request; how a principal signs in and acts in a role it holds | A role is added, the change request's parts change, or admission by role changes |
| **Part 3 — Workflows** | | A mechanism is redesigned |
| `3a_design_atomic_workflows.md` | One atomic workflow: declaration, triggers, authorization, ownership and lifecycle | Workflow rules change |
| `3b_design_state_workflows_and_records.md` | The eight state workflows; records and their identity; transactions, concurrency, erasure and readiness | The runtime's storage and concurrency mature |
| `3c_design_events.md` | The event contract, its envelope, delivery guarantees and parallel listening | Delivery mechanics change |
| `3d_design_transports.md` | Ingress paths, joins and deadlines; egress; the run record | Activation mechanics change |
| **Part 4 — Process and formats** | | The tools change |
| `4a_design_dossier_process.md` | How a designer and a worker answer a ledger and write a change request | The dossier process changes |
| `4b_design_change_requests.md` | How a change request is written: numbered lines and the package under them | The change request format changes |
| `4c_design_condition_language.md` | The language every cross-artifact rule is written in | The condition language changes |
| `4d_design_release_package.md` | What a release package holds, and what the verifier checks | The release package changes |

Two documents stand beside the set.

| Document | Covers | Changes when |
|---|---|---|
| `DESIGN.md` | The principles, the determination contract, the lanes, and every decision with its reason | Each slice adds its decisions. Every decision stays, so the log also keeps the design's history |
| `README.md` | This index | A document joins the set or changes its name |

`../catalogs/CR_SCHEMA.md` gives each change request block kind's fields and values.
`template_to_schema.py` draws it from RI-2's templates, so only that tool writes it.

## Working material

`../doc/` holds the work in progress, and each piece lives only as long as its purpose:

- `SOTU.md`, the state of the current work, replaced at the end of every session;
- `ROADMAP.md`, the open work and ideas, updated with each slice;
- a slice's working plan, deleted when the slice closes;
- `model/`, the five exact lists behind design 1c, and `DESIGN_SCOPE.md`, the register of what the
  design settled and what it asks of RI-2. They go once the artifacts and designs 2a to 4d hold their content;
- `PROPOSED_STANDARD_REVISION.md`, the changes RI-2 asks of the standard, kept until the standard's
  next revision.

`pgc-ri2-transformation/doc/RUNBOOK.md` gives every command, and `.github/INSTANCES.md` records what each
instance holds.
