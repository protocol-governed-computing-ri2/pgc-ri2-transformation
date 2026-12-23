# RI-2 handoff · 2026-12-22 · Contract CRs: the four members at standalone CR_0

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
- `web_wallet` holds only `CR_0`, its identity and wallet subdomains, as seven contracts and a
  translation of 67 elements. Its conversion was mechanical, as for `web_contacts`: only the
  references in explanatory `reason` texts and the clarify trail changed, so the seals changed:
  policy `3a96489d…`, behavior `5a541e5d…`. Its `CR_1` to `CR_3` return with the cross-member changes.
- `web_shop` holds only `CR_0`, the shop and the wait for payment, as ten contracts and a translation
  of 97 elements. Its conversion was exactly mechanical: its executable snapshot stays `d8638182…`.
  Its `CR_1` and its scenario, which signs a shopper in through web_contacts, return with the
  cross-member changes.
- `contract_cases.py` takes any domain and any refusal, and runs on all four.
- `conform.sh` covers the four domains, each standalone at `CR_0`, and passes 34 of 34 checks.

**Open.** Law coverage reads 0 of 47: the explicit law identities came from the federation's planted
defects, which return with the federation. The `conformance` federation
and the old `web_fun` folder still hold legacy content, and the suite leaves them out until each is
converted. `testdrive.sh` waits for the federation.

**Next: step 3.3 of the [Slice 2 plan](SLICE_2_PLAN.md)**, the cross-member changes. Restore each
member's later CR in the order the federation took them, with the federation change that pins it,
under the name `web`. Take each legacy CR and the tools that read it from `72f0415`, through a
temporary worktree of `pgc-ri2-transformation`, as the four `CR_0`s were. Bring back the federation's
planted defects with it, and the law coverage returns.
