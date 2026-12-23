# RI-2 handoff · 2026-12-22 · Contract CRs: web_contacts and web_mail_client at CR_0

- `dev/8` replaces the legacy CR format with contract CRs. A change holds a parent contract, one
  child contract per workflow and a translation. Every binding clause carries a permanent name,
  such as `register_contact/rule.valid_names`, and every element of the package is keyed by one.
  `catalogs/CR_AUTHORING_GUIDELINES.md` states the rules, beside `CR_PARENT_TEMPLATE.md` and
  `CR_CHILD_TEMPLATE.md`.
- Names replace design 4b's numbered ids (`RU-1`, `RN-1`) and the numbered lines (`Q4.3`). A child's
  names are unique in its workflow. Every binding clause is named, and a clause that feeds no
  element is refused. Design 4b takes this at the slice's close.
- `tools/change_request/contract.py` reads the contracts and prints the owner review.
  `package_to_ledger.py`, `check_cr.py` and `draw_diagrams.py` read the contracts and the
  translation. The owner approves a digest of what binds and of the package, so editing a note
  above `## Authoritative` leaves the approval unchanged. `number_lines.py`, `cr_to_package.py` and
  the old templates are gone. RI-2 keeps no support for the legacy format.
- `web_contacts` holds only `CR_0`, as seven contracts and a translation of 74 elements. The
  conversion was mechanical: conditions, messages, inputs, outcomes and run cases equal the legacy
  build's. Only references in the ledger's answers changed, from ids and line numbers to names, so
  the seals changed: policy `91a6f11a…`, behavior `a48f29d5…`.
- `tools/tests/contract_cases.py` proves that every name survives a new note, heading, message and
  refusal, that the review shows the new refusal order, and that an untranslated, doubled or
  unnamed clause is refused.
- `web_mail_client` holds only `CR_0`, the owner's inbox, as five contracts and a translation of 83
  elements. Its conversion was exactly mechanical: its registry and proposals equal the legacy
  build's byte for byte, and its executable snapshot stays `1c27001e…`. Its `CR_1` to `CR_3` and the
  `send_notice` component return with the cross-member changes, from `instance-7`.
- `contract_cases.py` takes any domain, and runs on both.
- `conform.sh` covers both domains, each standalone at `CR_0`, and passes 26 of 26 checks.
  `conform.sh --clean` passed with `web_contacts` alone, and a second run reproduced every file.

**Open.** Law coverage reads 0 of 47: the explicit law identities came from the federation's planted
defects, which return with the federation. `web_wallet`, `web_shop`, the `conformance` federation
and the old `web_fun` folder still hold legacy CRs, and the suite leaves them out until each is
converted. `testdrive.sh` waits for the federation.

**Next: restore `web_wallet` at its standalone `CR_0`**, as the [Slice 2 plan](SLICE_2_PLAN.md)
step 3.2 orders. Take its legacy package from `instance-7`, build the baseline there, convert it by
name, and add it to `conform.sh`. A part of `CR_0` that listens to another member waits for step 3.3.
