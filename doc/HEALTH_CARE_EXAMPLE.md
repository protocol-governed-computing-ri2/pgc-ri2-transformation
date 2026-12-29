# NHC-OS, a national health care system

NHC-OS is the large example RI-2's design was tested on. Nobody has built it. It joins domains of many owners in one
federation.

## 1. The longitudinal record

This section is a decision for NHC-OS. Other systems may choose differently. One logical authority
may still use regional partitions and replicas.

- One record domain owns each person's health record, from before birth to after death.
- Providers own only operational records: encounters, schedules and claims.
- Providers publish clinical facts as events, and the record domain files them.
- A provider's departure keeps every fact. A new provider reads what consent allows.
- Each fact keeps the snapshot it arrived under, in its envelope. Readers translate on read, and
  every old fact stays as it was filed.

## 2. The domains

| Subsystem | Domain | Owner | Subdomains |
|---|---|---|---|
| Civil registration | Person and identity | National registry | vital events, identity, relationships |
| Civil registration | Consent | National registry | consents, delegations |
| Financing | Coverage | National insurer | plans, eligibility, enrollment, provider assignment |
| Financing | Claims and payment | National insurer | claims, adjudication, payment |
| Regulation | Provider registry | Regulator | providers, credentials, offerings |
| Clinical record | Longitudinal record | National record service | clinical facts, documents, access log |
| Public health | Public health | Health authority | immunizations, surveillance, screening |
| Care delivery | Preventive care | Each provider | visits, schedules, programs |
| Care delivery | Therapeutic care | Each provider | admissions, treatments, orders |
| Care delivery | Geriatric care | Each provider | care plans, residential care, visits |
| Care delivery | Pharmacy | Each pharmacy | prescriptions, dispensing |

The first seven domains are core and stable. The last four come and go: each row stands for many
domains, one per provider, all implementing one service contract. The care delivery subsystem
groups every one of them. Governance treats each as a peer of the core domains, under its own
provider's authority.

## 3. Trace: newborn enrollment

| # | Trigger | Domain · subdomain | Atomic workflow | Authority | Announces |
|---|---|---|---|---|---|
| 1 | Midwife's command | `riverside_clinic.therapeutic_care` · admissions | `RECORD_BIRTH` | Command grant | `BIRTH_RECORDED` |
| 2 | `BIRTH_RECORDED` | `nhc.identity` · vital events | `REGISTER_BIRTH` | Statutory duty | `BIRTH_REGISTERED` |
| 3 | `BIRTH_REGISTERED` | `nhc.identity` · identity | `ISSUE_PERSON_ID` | Event grant | `PERSON_IDENTIFIED` |
| 4 | `PERSON_IDENTIFIED` | `nhc.identity` · relationships | `ESTABLISH_GUARDIANSHIP` | The mother is guardian at birth | `GUARDIANSHIP_ESTABLISHED` |
| 5 | `PERSON_IDENTIFIED` | `nhc.record` · clinical facts | `OPEN_RECORD` | Event grant | `RECORD_OPENED` |
| 6 | `GUARDIANSHIP_ESTABLISHED` | `nhc.coverage` · enrollment | `ENROLL_DEPENDENT` | The guardian's plan covers dependents | `DEPENDENT_ENROLLED` |
| 7 | `DEPENDENT_ENROLLED` | `nhc.coverage` · provider assignment | `ASSIGN_PRIMARY_CARE` | Policy and the guardian's consent | `PRIMARY_CARE_ASSIGNED` |
| 8 | `PRIMARY_CARE_ASSIGNED` | `oak_pediatrics.preventive_care` · visits | `ACCEPT_PATIENT` | Service contract and manifest | `PATIENT_ACCEPTED` |
| 9 | `PATIENT_ACCEPTED` | `nhc.public_health` · immunizations | `SCHEDULE_IMMUNIZATIONS` | Event grant | `IMMUNIZATIONS_SCHEDULED` |

What the trace shows:

- Steps 3 to 5 commit separately, in separate subdomains. Events join them.
- Step 6 uses only data the coverage domain owns.
- Step 7 picks among competing providers, and the pick is a coverage record.
- Step 8 is a service request across domains, which the manifest permits.
- When Oak Pediatrics leaves, step 7 runs again, and the record domain keeps every fact.

A person can start step 6 by command, and an event can start it too. The workflow holds both paths:

```yaml
declaration:
  operation_identity: coverage.enroll_dependent
  starts:
    - path: command
      command:
        normalization:
          - {input: dependent, from: "the dependent's person id"}
          - {input: guardian, from: "the guardian's person id"}
    - path: event_guardianship_established
      event:
        event: "nhc.identity::DBWF_ESTABLISH_GUARDIANSHIP#event/guardianship_established"
        inputs:
          - {input: dependent, carried: child}
          - {input: guardian, carried: guardian}
```
