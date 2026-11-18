# PPIV_BOUNDARY_NEUTRAL_V0 — How a request arrived changes nothing

identity: `platform::PPIV_BOUNDARY_NEUTRAL_V0`

**Nothing about how an interaction arrived, such as its protocol, port or transport, is visible to
the steps of a run.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-13 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

If the protocol could shape the run, the same request would mean different things on different
transports.

## How construction keeps it

The interaction boundary turns every request into the same declared form before the run starts.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The runtime's code | No step can read the protocol, port or transport of the interaction |
| **Comparative** | The same request arriving through two different bindings | Both runs take the same path to the same consequence |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_BOUNDARY_NEUTRAL_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-13]
  form: property
  checked: execution
  discharge:
    structural:
      absent: arrival_detail_visible_to_a_step
    comparative:
      vary: transport_binding
      unchanged: path_and_consequence
```
