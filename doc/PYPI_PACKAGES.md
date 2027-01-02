# RI-2 on PyPI

RI-2 publishes the way RI-1 did: one package per repository, and one more that installs them all at one version.
Only the Rust programs need something new.

## 1. What a person gets

```sh
pip install pgc-ri2
pgc-ri2 verify
pgc-ri2 demo
```

- `pgc-ri2 verify` seals RI-2 again on the person's machine, with a new operator key. It compares all 23 snapshot identities
  with the published ones. The person needs no Rust and no Git.
- `pgc-ri2 demo` serves the four domains of the `web` federation at `http://127.0.0.1:7879/`. Its first start plays the
  federation's scenario, so the person finds people, wallets and orders. It keeps its keys and data in `~/.pgc-ri2/`.

`conform.sh` still needs the repositories and Rust, because it builds everything from source.

## 2. The packages

| Package | Holds | Commands |
|---|---|---|
| `pgc-ri2` | The pins of the six packages below | `pgc-ri2` |
| `pgc-ri2-transformation` | The Python tools and the catalogs | none of its own |
| `pgc-ri2-platforms` | The platform `signed_federated`: its registry, its proposal and its built components | none |
| `pgc-ri2-conformance` | The five domains, the federation, the cast and the demo, with their built components. `earlier/` holds release 0 of `web_contacts` and version 0 of `web` | none |
| `pgc-ri2-construction` | The program `construct` | `pgc-ri2-construct` |
| `pgc-ri2-snapshot` | The program `inspect` | `pgc-ri2-inspect` |
| `pgc-ri2-execution` | The programs `serve`, `run`, `ready`, `activate`, `roles`, `stand-in` and `run-federation-scenario` | one each, such as `pgc-ri2-serve` |

RI-2 holds all seven names on PyPI. `pgc-ri2` lives in `pgc-ri2-transformation/install/`, so RI-2 needs no new repository.

**RI-1 stays as it is.** `protocol-governed-computing` keeps installing RI-1. If RI-2 took that name, an upgrade would replace a
person's RI-1 without asking them.

## 3. The same as RI-1

- Each repository holds its own `pyproject.toml`, built with `setuptools`.
- One version covers all seven packages, and `pgc-ri2` pins each package to it.
- The licence, the author and the links to the site, the repository and the standard's DOI follow RI-1's.

The version is the instance number: instance 12 publishes `12.0.0`. A package can then be traced to its tag. An instance may go
without packages, as instances 13 and 14 do. Their files still carry their own version, so no trial build repeats a published one.

## 4. What differs, because of Rust

- **Wheels fit one kind of machine.** RI-1's packages run anywhere. A Rust program runs only where it was built for, so the first
  release supports macOS 11 or later on Apple silicon. On another system, pip finds no package and says so.
- **The three Rust packages publish wheels only.** Construction and execution build from the source of `pgc-ri2-snapshot` beside
  them, so a source package of one repository could not build. Zenodo and GitHub hold the source.
- **The build adds what Git leaves out.** Git holds no built component. It also holds no proposal for release 0 of `web_contacts` or
  version 0 of `web`, because the regression generates both. The build takes all of them from a passing regression.

- **The build compiles the programs again.** A Rust program records the folder names of the machine that compiled it. The build
  replaces those names. It also adds `THIRD_PARTY.txt`, with the licences of the crates inside each program.

**No package carries a secret or a person's data.** The build leaves out `signer/`, `data/` and `evidence/`. `pgc-ri2` makes each
key, token and secret on the person's machine.

## 5. Build them

`tools/release/build_packages.py` builds all seven packages. It takes the built components from the last regression, so run
`conform.sh --clean` first. It needs a Python environment that holds `build`, and it uploads nothing.

```sh
python3 -I pgc-ri2-transformation/tools/release/build_packages.py <new folder> --instance <N>
```

`--instance <N>` refuses a repository that differs from its tag, and a package whose version is not `<N>.0.0`. Leave it out for a
trial. The version stands in the seven `pyproject.toml` files, and the pins of `pgc-ri2` repeat it.

## 6. What was tested

Each test installed the packages with pip into an empty environment, with no Rust. Each ran on one Mac with Apple silicon.

| Question | Result |
|---|---|
| Does `pgc-ri2 verify` seal the published snapshots? | Yes. All 23 identities matched, in 7 seconds |
| Does `verify` notice a change? | Yes. Construction refused an altered artifact, and `verify` named an altered identity |
| Does `pgc-ri2 demo` run? | Yes. The first start took 14 seconds. It also starts again on the kept data, and on empty stores |
| Does a package hold a secret or this machine's folder names? | No. A search of every file in every package found none |

Linux has not been tested.

## 7. Steps

1. Set the version in the seven `pyproject.toml` files, run the clean regression, and cut instance `<N>`.
2. Build the packages with `--instance <N>`, and upload them to TestPyPI. Install from there and check again.
3. The owner uploads the same files to PyPI. PyPI never accepts the same file name twice, so a mistake needs a new version.

Linux follows in a later release, after the regression passes there.
