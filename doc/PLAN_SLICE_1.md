# Plan: Slice 1 — Atoms and Subdomains Inside a Domain

Working plan. Delete it when slice 1 closes.

## 1. Goal

- Subdomains, laws M1 to M6, declared reads, references, owned members and D-77 work in RI-2.
- `collatz_conjecture` proves the plumbing with one subdomain.
- `web_wallet` proves two subdomains: identity and wallet, aligned with Ethereum.
- `crypto_wallet` is deleted after its regression coverage moves to `web_wallet`.
- `address_book` and `book_library` meet D-77.

**Done when:**
- `regression.sh --clean` passes;
- each new law has a planted defect that is refused;
- `web_wallet` runs every case as two subdomains.

## 2. Steps

| # | Step | Repositories |
|---|---|---|
| 1 | Platform: subdomain kind `DPSD`, `subdomain` fields, laws M1 to M6, `reads`, reference fields, owned-members rule. One genesis reseal (D19) | platforms, transformation, construction, snapshot, execution |
| 2 | Tools: ledger subdomain question with a one-subdomain default; generators write subdomains and `reads`; inspector atom view | transformation, snapshot |
| 3 | `collatz_conjecture`: regenerate with its default subdomain. Proves the plumbing | domains |
| 3b | Rename `state/` to `data/`. Each domain gets sample requests in `verification/`, and `regression.sh --live` and `--clean` replay them into `data/<domain>/`, so its records stay on disk | execution, transformation, .github, domains |
| 4 | `web_wallet` CR_0 redesign: the identity subdomain (section 3) | domains |
| 4b | The store keeps one folder per domain (section 5) | snapshot, construction, execution, transformation, .github |
| 4c | Each dossier lists its files in a manifest (section 6) | transformation, domains, platforms, .github |
| 5 | `web_wallet` CR_1: the wallet subdomain, `create_wallet`. First cross-subdomain read | domains |
| 6 | Move `crypto_wallet`'s coverage to `web_wallet` (section 4) | .github, domains |
| 7 | Delete `crypto_wallet`: folder, regression, runbook, docs | domains, .github, transformation |
| 7b | The canonical suite: `collatz_conjecture`, `address_book`, `book_library`, `web_wallet` and `web_mail`. `web_mail`'s chain becomes two signed CRs: `CR_1` opens, marks and sends a message. `book_library` stays, because moving its checks would reshape `address_book`'s contact and the generator. `regression.sh` prints each section's totals and time, prints a failed check in full, and lists the failures again at the end. `--verbose` prints every check, and `--domain <name>` runs only what one domain needs; the full run comes before a commit | domains, .github, transformation |
| 7c | Three layers, each with one job (D63): the snapshot holds what runs; the release adds the signed requirements and the proof; the inspector renders what people read and seals nothing. The release package drops `views/`. `inspect --view` prints an artifact's reading view from a snapshot, and `inspect --release <package> --view` from a release, byte for byte as `draw_reading_views.py` writes it (`tools/tests/view_cases.py`). Diagrams stay beside each signed CR, and the package carries none | transformation, snapshot, .github |
| 8 | `address_book`: one event per operation | domains |
| 9 | Turn on the D-77 law, with its planted defect. `book_library`'s `register book` announces one event, `book registered`, carrying the work, the book and the physical copy, in place of three: an atom whose events always happen together tells one fact. The regression's event-removal CR_2 renames the event instead, so each workflow keeps one | platforms, transformation, .github |
| 10 | Rename the WebAssembly unit from module to component. Docs: D-numbers in the design, runbook, architecture files | all |
| 10b | Close slice 1 against papers 02 and 03. The atom view: the inspector's `PBRO_OPERATIONS` read gives each atom its subdomain and its reads, and its page, Atoms, groups the atoms by subdomain and marks each read across a subdomain. The State Atom envelope (paper 03 §4.5): each stored record keeps its revision, state, the workflow and run that wrote it, and the snapshot that run executed under. The runtime adds the envelope and strips it before a component reads, so no component or identity changes | snapshot, execution, transformation, .github |

Steps 1 to 3 land as one batch, with one genesis reseal. The D-77 law waits for step 9, so `address_book` and `book_library` keep
building until then.

## 3. web_wallet: proposed design

### 3.1 Subdomains

| Subdomain | Record types | Atoms | CR |
|---|---|---|---|
| identity | `user`, `email_fingerprint`, `issued_handle`; links `claims`, `holds_handle` | `register_user`, `accept_user`, `reject_user`, `list_users` | CR_0 |
| wallet | `eth_account`, which refers to its `user` through a field | `create_wallet` | CR_1 |

This keeps `crypto_wallet`'s shape: four identity atoms and one wallet atom.

### 3.2 KYC, lightweight

- A new user starts `awaiting review`. A compliance officer signs off KYC: `accept_user` moves the
  user to `accepted`, and `reject_user` to `rejected`, each with grounds.
- The sign-off is a ceremony for now. It checks only that the registration holds together: the
  user awaits review, and the officer gives grounds. A fuller KYC process is a later CR.
- `list_users` lets the officer see who waits for a sign-off.
- `create_wallet` reads `identity::user` and refuses unless the user is `accepted`. This is the
  first cross-subdomain read.

### 3.3 Ethereum alignment

| Concept | Ethereum | web_wallet |
|---|---|---|
| Person | Not on chain | `identity::user`. Assigned id, names, email, handle |
| Wallet | Keys held by a wallet app (BIP-32/39/44) | None. The user's wallet app holds the keys, so the service keeps no wallet record until it holds keys |
| Account | Address from the public key: last 20 bytes of keccak-256, EIP-55 checksum | `wallet::eth_account`. Identified by its address; keeps the key in one form and refers to its `user` |
| Balance, nonce, transactions | On chain | Out of scope. A later chain subdomain |

### 3.4 What changes from today

- Today's `account` mixes identity and wallet: it is a user identified by an Ethereum-style address.
- The split renames it `user`, identified by an assigned id.
- The Ethereum address moves to `eth_account` in the wallet subdomain.
- `eth_account.user` is a reference field, unique within the service: one account per user, for now.
  A link may not cross subdomains (M3), so the field carries the reference.
- `create_wallet` records the account. A transform a developer writes works out its address
  (keccak-256, EIP-55) and the key in one form. More accounts per user wait for a later CR.

### 3.5 Owner decisions (agreed)

| # | Decision |
|---|---|
| D1 | The user supplies a public key. Business custody waits for a platform key door |
| D2 | Lightweight KYC in CR_0: a ceremonial sign-off that checks the registration holds together. A wallet needs an accepted user. Fuller KYC is a later CR |
| D3 | `account` becomes `user`. "Account" means an Ethereum address |
| D4 | Replaced by D6 and D7 |
| D6 | The service keeps `eth_account`, identified by its address, which refers to its user. No wallet record until custody |
| D7 | One account per user in CR_1. A later CR allows many, each with a kind such as personal or business |
| D8 | `eth_account` keeps the public key in one form, so anyone can check the address against it |
| D5 | CR_0 changes in place. The owner re-signs it |

## 4. Coverage that moves from crypto_wallet

| Check today (crypto_wallet) | New home (web_wallet) |
|---|---|
| First release, then a CR built on it | CR_0, then CR_1 |
| A transform a developer wrote, checked against run cases | `create_wallet`'s address transform (keccak-256, EIP-55) |
| Planted transform modules caught at run time | Planted defects of the address transform |
| Rebase of a CR onto its predecessor | CR_1 rebase |
| A CR that removes an event, and the refused removals | A CR_2 test copy that removes the user-rejected event |
| Release tag; one successor per chain | The CR_1 release |
| Promotion to the signed platform | CR_0 promoted to `signed_federated` |
| Ledger defects: computations, finds, one-to-one links, patterns | `web_wallet` ledger defects |

Each check keeps its meaning. Its counts change to `web_wallet`'s.

## 5. The store: one folder per domain

### 5.1 Today

Construction writes one folder per release: `web_mail.0/` to `web_mail.3/` sit side by side. Each
release folder stores the leaves its release first sealed (D43). Acceptance finds a leaf by walking
the release folders down the seal's baseline chain. A domain with 50 change requests gets 50 sibling
folders, and a person opens each one to follow an artifact.

### 5.2 The new layout

```text
snapshots/
  names.json
  local_unsigned.0/
    genesis/                                     the platform, in the same shape
    web_mail/                                    one folder per domain
      artifacts/web_mail/WORKFLOW/DBWF_SEND_MESSAGE/
        0.json                                   the bytes release 0 first sealed
        2.json                                   the bytes release 2 first sealed
      components/web_mail/DBCS_SEND_MESSAGE/0.wasm
      releases/0/policy/                         root.json and projections
      releases/0/behavior/
      releases/0/binding/
      releases/1/…
```

- **Each artifact gets one folder,** named after it. The folder holds one file per version, named
  by the release that first sealed those bytes.
- **A release folder holds only its seals:** each seal's `root.json` and projections.
- **The genesis takes the same shape,** with the platform's release number. One rule then places
  every leaf.
- **Names and identities stay as they are.** A root lists names and digests, never paths, so every
  identity is unchanged. The regression's `--clean` comparison proves it.
- **The owner prefix waits for slice 3.** It renames `web_mail/` to `<owner>.web_mail/` and changes
  nothing inside.

### 5.3 What changes

| Repository | Change |
|---|---|
| `pgc-ri2-snapshot` | `SPECIFICATION.md` §3.4 and §3.5. `layout::leaf_path` takes the release number. `names::folder` gives `<domain>/releases/<m>/<part>`. `accept::holders` walks releases inside one domain folder. The totality check reads the domain folder. The inspector's release reader |
| `pgc-ri2-construction` | `seal.rs`: where a seal and its leaves go, and the clean-up when a development seal is replaced |
| `pgc-ri2-execution` | The runtime finds a component leaf the same way acceptance does. `check_store` |
| `pgc-ri2-transformation` | `snapshot_to_package.py` mirrors `leaf_path` and `holders`. `build.py` and the acceptance cases use the new paths. Design D42 and D43, `RELEASE_PACKAGE.md` |
| `.github` | `regression.sh` paths, the runbook, `../reference/01_architecture_pgc_federated_systems.md` §11 and `CLAUDE.md` |

### 5.4 Order

1. The format crate and its specification, with tests for the new paths.
2. Construction, then the runtime and checks.
3. The Python mirror and the acceptance cases.
4. Paths in the build, the regression, the runbook and the docs.
5. `regression.sh --clean`: every identity matches, and every planted defect is still refused.

## 6. The dossier manifest

### 6.1 Today

Tools find a domain's requirement files by their names. `check_cr.py` takes the last full ledger
from a sorted list of file names, so at ten change requests it picks `CR_9` over `CR_10`.
`snapshot_to_package.py` scans `dossier/` and keeps the files whose names start `CR_<k>_`. A stray
or misnamed file changes what a release carries.

### 6.2 The manifest

Each dossier holds one manifest, `MANIFEST_<SYSTEM>.yaml`. It lists every change request in order,
and for each one the files that make it:

```yaml
system: web_mail
decisions: DOMAIN_DECISIONS_WEB_MAIL.md
also: []                                   # other dossier files a release carries, such as a problem statement
changes:
  - cr: 0
    request: change_requests/cr_0/CR_0_REQUEST_WEB_MAIL.md
    ledger: CR_0_FULL_DOMAIN_LEDGER_WEB_MAIL.md
  - cr: 1
    request: change_requests/cr_1/CR_1_REQUEST_WEB_MAIL.md
    diff: CR_1_DIFF_WEB_MAIL.md
    ledger: CR_1_FULL_DOMAIN_LEDGER_WEB_MAIL.md
```

- **The tools read only what the manifest lists.** The build, `check_cr`, packaging and the
  derivation record take each file from it, and never from a file name pattern.
- **The manifest names files, and the evidence keeps their digests.** The derivation record and
  the release package already record each file's sha256.
- **A machine writes the entries it projects.** `package_to_ledger.py` adds or updates the entry of
  the change request it projects. A domain with a hand-kept ledger, such as `address_book`, writes
  its manifest once, by hand. A platform's manifest lists its ledger, decisions and seeds.
- **A check keeps it whole.** `check_ledger.py manifest <dossier>` refuses a listed file that is
  missing, a change request out of order, and a dossier file the manifest does not list.

## 7. Risks

| Risk | Control |
|---|---|
| A coverage gap while checks move | Delete `crypto_wallet` only after step 6 passes |
| Two genesis reseals in one slice | Step 9's law joins step 1's batch if steps 4 to 8 finish first |
| The owner's signed CRs | The owner signs `web_wallet` CR_0 and CR_1. The worker drafts them |
