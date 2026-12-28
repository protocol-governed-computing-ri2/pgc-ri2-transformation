# RI-2

RI-2 is a reference realization of the Open Protocol-Governed Computing Standard, revision `v2`. People declare what a
system must do in artifacts they can read. RI-2 checks those artifacts, seals them into a snapshot, and runs only what the
snapshot declares.

This package installs every part of RI-2. It runs on macOS 11 or later, on Apple silicon. It needs Python 3.10 or later, and
no Rust.

```sh
pip install pgc-ri2
pgc-ri2 verify
pgc-ri2 demo
```

- **`pgc-ri2 verify`** seals RI-2 again on your machine, with a new operator key. It compares each snapshot identity with the
  published one. It works in a temporary folder, or in a new folder you name with `--keep <folder>`.
- **`pgc-ri2 demo`** serves four domains at `http://127.0.0.1:7879/`: contacts, mail, a wallet and a shop. The first start
  seals the snapshots and plays a short story, so you find people, wallets and orders. Ctrl-C stops the demo.
  `--fresh` restores the story's data, and `--empty` starts with nothing.

The demo keeps its keys and data in `~/.pgc-ri2/`, on your machine. Delete that folder to remove them.

RI-2 makes no claim of full conformance to `v2`. The
[instance record](https://github.com/protocol-governed-computing-ri2/.github/blob/main/INSTANCES.md) lists the requirements
that wait.

- [RI-2 on GitHub](https://github.com/protocol-governed-computing-ri2), with the source and the full regression
- [The standard](https://doi.org/10.5281/zenodo.25702150)
- [The archive of RI-2](https://doi.org/10.5281/zenodo.25704752)

`pip install protocol-governed-computing` installs RI-1, the earlier realization.

Apache-2.0.
