---
predictable: spec
---
## Specification Details
- **ID:** SPEC-001
- **Name:** bank/Account.java

### Description
`Account.java` — Account. Called from `Bank.deposit`, `Bank.printSummary`, `Bank.transfer` and `Bank.withdraw`, and possibly from places the call graph cannot see. `Account` carries `id` and `balance`. REFUTED: “`withdraw` fails with "Withdrawal must be positive" unless `amount` is greater than 0.” “`withdraw` fails with "Insufficient funds" unless `amount` is at most 0 or the `balance` of the `Account` is at least `amount`.” 4 requirements: 2 violated, 2 verified. 2 stated failures.

### Types

`Account` — Declares 4 operations:
- `getId`() — no requirement inferred
- `getBalance`() — no requirement inferred
- `deposit`(`amount`) — requires `amount` is greater than 0 [verified]
- `withdraw`(`amount`) — requires `amount` is greater than 0 [violated]; `amount` is at most 0 or the `balance` of the `Account` is at least `amount` [violated]; can fail with the error "IllegalStateException: Insufficient funds" when the `balance` of the `Account` is less than `amount`

A `[verified]` requirement is one the operation checks itself.

Requires of its callers (1) — a `[verified]` one the operation checks itself, or the analysis proved:
- for `new`: `initialBalance` is at least 0 [verified]

### Notation

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, verified]` — the operation checks this and refuses when it fails.
`[implemented, violated]` — the analysis found a case where the condition fails.
`[implemented, stated-failure]` — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented.
`[verified]` on the card above and `[implemented, verified]` on a row below are one state;
likewise for the other 2.

On the cards: `no requirement inferred` — no requirement on this page is about the operation. Either nothing was decided about it, or what was decided is not addressed to a caller (see `internal`); neither means nothing is needed. Where the analysis could not finish, the description above says so by name. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Requirements

#### Account.constructor <!-- predictable:group -->

##### REQ-0001 [implemented, stated-failure]
When `initialBalance` is less than 0, `Account.constructor` fails saying "IllegalArgumentException: Initial balance must be non-negative".

<!-- predictable:inferred -->

<!-- predictable:subject=Account.constructor -->

- **Code locations:** [src/main/java/bank/Account.java:8-14](../../src/main/java/bank/Account.java#L8-L14)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-001/REQ-0001.md -->

#### Account.withdraw <!-- predictable:group -->

##### REQ-0002 [implemented, stated-failure]
When the `balance` of the `Account` is less than `amount`, `Account.withdraw` fails saying "IllegalStateException: Insufficient funds".

<!-- predictable:inferred -->

<!-- predictable:subject=Account.withdraw -->

- **Code locations:** [src/main/java/bank/Account.java:31-39](../../src/main/java/bank/Account.java#L31-L39)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-001/REQ-0002.md -->

### Analysis

#### Account.deposit <!-- predictable:group -->

##### ANL-0001 [implemented, verified]
`deposit` fails with "Deposit must be positive" unless `amount` is greater than 0.

<!-- predictable:analysis -->

<!-- predictable:subject=Account.deposit -->

<!-- predictable:vc=il1.self-guard -->

<!-- predictable:throws=Deposit must be positive -->

<!-- predictable:canonical=`Account.deposit` only works when `amount` is greater than 0. -->

- **Code locations:** [src/main/java/bank/Account.java:24-29](../../src/main/java/bank/Account.java#L24-L29)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-001/ANL-0001.md -->

#### Account.new <!-- predictable:group -->

##### ANL-0002 [implemented, verified]
`new` fails with "Initial balance must be non-negative" unless `initialBalance` is at least 0.

<!-- predictable:analysis -->

<!-- predictable:subject=Account.new -->

<!-- predictable:vc=il1.self-guard -->

<!-- predictable:throws=Initial balance must be non-negative -->

<!-- predictable:canonical=`Account.new` only works when `initialBalance` is at least 0. -->

- **Code locations:** [src/main/java/bank/Account.java:8-14](../../src/main/java/bank/Account.java#L8-L14)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-001/ANL-0002.md -->

#### Account.withdraw <!-- predictable:group -->

##### ANL-0003 [implemented, violated]
`withdraw` fails with "Withdrawal must be positive" unless `amount` is greater than 0.

<!-- predictable:analysis -->

<!-- predictable:subject=Account.withdraw -->

<!-- predictable:vc=il1.self-guard -->

<!-- predictable:throws=Withdrawal must be positive -->

<!-- predictable:canonical=`Account.withdraw` only works when `amount` is greater than 0. -->

- **Code locations:** [src/main/java/bank/Account.java:31-39](../../src/main/java/bank/Account.java#L31-L39)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-001/ANL-0003.md -->

##### ANL-0004 [implemented, violated]
`withdraw` fails with "Insufficient funds" unless `amount` is at most 0 or the `balance` of the `Account` is at least `amount`.

<!-- predictable:analysis -->

<!-- predictable:subject=Account.withdraw -->

<!-- predictable:vc=il2.self-guard -->

<!-- predictable:throws=Insufficient funds -->

<!-- predictable:canonical=`Account.withdraw` only works when `amount` is at most 0 or the `balance` of the `Account` is at least `amount`. -->

- **Code locations:** [src/main/java/bank/Account.java:31-39](../../src/main/java/bank/Account.java#L31-L39)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-001/ANL-0004.md -->
