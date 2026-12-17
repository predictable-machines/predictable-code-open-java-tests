---
predictable: spec
---
## Specification Details
- **ID:** SPEC-002
- **Name:** bank/Bank.java

### Description
`Bank.java` — Bank. Called from `Main.main`, and possibly from places the call graph cannot see. At run time it reaches `Account`. `Bank` carries `accounts` and `transactions`. REFUTED: “`createAccount` fails with "Account already exists" unless `containsKey`(the `accounts` of the `Bank`, `id`) returns false.” “`createAccount` fails with "Initial balance must be non-negative" unless `containsKey`(the `accounts` of the `Bank`, `id`) returns true or `initialBalance` is at least 0.” “`transfer` fails with "Withdrawal must be positive" unless `amount` is greater than 0.” “`withdraw` fails with "Withdrawal must be positive" unless `amount` is greater than 0.” 8 requirements: 8 violated. 8 stated failures.

### Types

`Bank` — Declares 6 operations:
- `createAccount`(`id`, `initialBalance`) — requires `containsKey`(the `accounts` of the `Bank`, `id`) returns false [violated]; can fail with the error "IllegalArgumentException: Account already exists"; can fail with "Initial balance must be non-negative" unless `containsKey`(the `accounts` of the `Bank`, `id`) returns true or `initialBalance` is at least 0 — checked in `Account.constructor` [violated]
- `deposit`(`accountId`, `amount`) — can be rejected with the error "IllegalArgumentException: Unknown account:" — it delegates to `getAccount`, which enforces that precondition; can fail with "Deposit must be positive" unless `amount` is greater than 0 — checked in `Account.deposit` [stated-failure]
- `withdraw`(`accountId`, `amount`) — can be rejected with the error "IllegalArgumentException: Unknown account:" — it delegates to `getAccount`, which enforces that precondition; can fail with "Withdrawal must be positive" unless `amount` is greater than 0 — checked in `Account.withdraw` [violated]; can fail with "Insufficient funds" unless `amount` is at most 0 or the `balance` of `account` is at least `amount` — checked in `Account.withdraw` [stated-failure]
- `transfer`(`fromId`, `toId`, `amount`) — can be rejected with the error "IllegalArgumentException: Unknown account:" — it delegates to `getAccount`, which enforces that precondition; can fail with "Withdrawal must be positive" unless `amount` is greater than 0 — checked in `Account.withdraw` [violated]; can fail with "Insufficient funds" unless `amount` is at most 0 or the `balance` of `from` is at least `amount` — checked in `Account.withdraw` [stated-failure]
- `getAccount`(`id`) — internal; can be rejected with the error "IllegalArgumentException: Unknown account:" when `the account equals null`
- `printSummary`() — no requirement inferred

### Notation

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, violated]` — the analysis found a case where the condition fails.
`[implemented, stated-failure]` — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented. A row that refuses through a function it calls names it under Enforced by.

**Enforced by** names the function that performs the check, on whatever row carries it: the tag says what the analysis could settle, not whether a check exists.
`[violated]` on the card above and `[implemented, violated]` on a row below are one state;
likewise for the other one.

On the cards: `internal` — nothing outside this file can reach the operation (a `private` member, or a declaration the module does not export), so a requirement here is not addressed to anybody outside it. `no requirement inferred` — no requirement on this page is about the operation. Either nothing was decided about it, or what was decided is not addressed to a caller (see `internal`); neither means nothing is needed. Where the analysis could not finish, the description above says so by name. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Requirements

#### Bank.createAccount <!-- predictable:group -->

##### REQ-0001 [implemented, stated-failure]
Calling `createAccount` can fail with the error "IllegalArgumentException: Account already exists".

<!-- predictable:inferred -->

<!-- predictable:subject=Bank.createAccount -->

- **Code locations:** [src/main/java/bank/Bank.java:10-15](../../src/main/java/bank/Bank.java#L10-L15)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/REQ-0001.md -->

#### Bank.getAccount <!-- predictable:group -->

##### REQ-0002 [implemented, stated-failure]
When `getAccount` is called, if `the account equals null` then the call is rejected with the error "IllegalArgumentException: Unknown account:".

<!-- predictable:inferred -->

<!-- predictable:subject=Bank.getAccount -->

- **Code locations:** [src/main/java/bank/Bank.java:54-60](../../src/main/java/bank/Bank.java#L54-L60)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/REQ-0002.md -->

#### Bank.deposit <!-- predictable:group -->

##### REQ-0003 [implemented, stated-failure]
Calling `deposit` can be rejected with the error "IllegalArgumentException: Unknown account:" — it delegates to `getAccount`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=Bank.deposit -->

- **Code locations:** [src/main/java/bank/Bank.java:17-26](../../src/main/java/bank/Bank.java#L17-L26)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/REQ-0003.md -->

#### Bank.transfer <!-- predictable:group -->

##### REQ-0004 [implemented, stated-failure]
Calling `transfer` can be rejected with the error "IllegalArgumentException: Unknown account:" — it delegates to `getAccount`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=Bank.transfer -->

- **Code locations:** [src/main/java/bank/Bank.java:39-52](../../src/main/java/bank/Bank.java#L39-L52)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/REQ-0004.md -->

#### Bank.withdraw <!-- predictable:group -->

##### REQ-0005 [implemented, stated-failure]
Calling `withdraw` can be rejected with the error "IllegalArgumentException: Unknown account:" — it delegates to `getAccount`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=Bank.withdraw -->

- **Code locations:** [src/main/java/bank/Bank.java:28-37](../../src/main/java/bank/Bank.java#L28-L37)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/REQ-0005.md -->

### Analysis

#### Bank.createAccount <!-- predictable:group -->

##### ANL-0005 [implemented, violated]
`createAccount` fails with "Account already exists" unless `containsKey`(the `accounts` of the `Bank`, `id`) returns false.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.createAccount -->

<!-- predictable:vc=il1.self-guard -->

<!-- predictable:throws=Account already exists -->

<!-- predictable:canonical=`Bank.createAccount` only works when `containsKey`(the `accounts` of the `Bank`, `id`) returns false. -->

- **Code locations:** [src/main/java/bank/Bank.java:10-15](../../src/main/java/bank/Bank.java#L10-L15)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/ANL-0005.md -->

##### ANL-0006 [implemented, violated]
`createAccount` fails with "Initial balance must be non-negative" unless `containsKey`(the `accounts` of the `Bank`, `id`) returns true or `initialBalance` is at least 0.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.createAccount -->

<!-- predictable:vc=il2.self-guard -->

<!-- predictable:throws=Initial balance must be non-negative -->

<!-- predictable:canonical=`Bank.createAccount` only works when `containsKey`(the `accounts` of the `Bank`, `id`) returns true or `initialBalance` is at least 0. -->

- **Code locations:** [src/main/java/bank/Bank.java:10-15](../../src/main/java/bank/Bank.java#L10-L15)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/ANL-0006.md -->

- **Enforced by:** `Account.constructor`

##### ANL-0012 [implemented, violated]
`Bank.createAccount` is only called when `initialBalance` is one of 1000 and 500.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.createAccount -->

#### Bank.deposit <!-- predictable:group -->

##### ANL-0007 [implemented, stated-failure]
`deposit` fails with "Deposit must be positive" unless `amount` is greater than 0.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.deposit -->

<!-- predictable:vc=il1.self-guard -->

<!-- predictable:throws=Deposit must be positive -->

<!-- predictable:canonical=`Bank.deposit` only works when `amount` is greater than 0. -->

- **Code locations:** [src/main/java/bank/Bank.java:17-26](../../src/main/java/bank/Bank.java#L17-L26)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/ANL-0007.md -->

- **Enforced by:** `Account.deposit`

##### ANL-0013 [implemented, violated]
`Bank.deposit` is only called when `amount` is one of 200.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.deposit -->

#### Bank.transfer <!-- predictable:group -->

##### ANL-0008 [implemented, violated]
`transfer` fails with "Withdrawal must be positive" unless `amount` is greater than 0.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.transfer -->

<!-- predictable:vc=il1.self-guard -->

<!-- predictable:throws=Withdrawal must be positive -->

<!-- predictable:canonical=`Bank.transfer` only works when `amount` is greater than 0. -->

- **Code locations:** [src/main/java/bank/Bank.java:39-52](../../src/main/java/bank/Bank.java#L39-L52)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/ANL-0008.md -->

- **Enforced by:** `Account.withdraw`

##### ANL-0009 [implemented, stated-failure]
`transfer` fails with "Insufficient funds" unless `amount` is at most 0 or the `balance` of `from` is at least `amount`.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.transfer -->

<!-- predictable:vc=il2.domain-guard -->

<!-- predictable:throws=Insufficient funds -->

<!-- predictable:canonical=`Bank.transfer` only works when `amount` is at most 0 or the `balance` of `from` is at least `amount`. -->

- **Code locations:** [src/main/java/bank/Bank.java:39-52](../../src/main/java/bank/Bank.java#L39-L52)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/ANL-0009.md -->

- **Enforced by:** `Account.withdraw`

##### ANL-0014 [implemented, violated]
`Bank.transfer` is only called when `amount` is one of 300.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.transfer -->

#### Bank.withdraw <!-- predictable:group -->

##### ANL-0010 [implemented, violated]
`withdraw` fails with "Withdrawal must be positive" unless `amount` is greater than 0.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.withdraw -->

<!-- predictable:vc=il1.self-guard -->

<!-- predictable:throws=Withdrawal must be positive -->

<!-- predictable:canonical=`Bank.withdraw` only works when `amount` is greater than 0. -->

- **Code locations:** [src/main/java/bank/Bank.java:28-37](../../src/main/java/bank/Bank.java#L28-L37)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/ANL-0010.md -->

- **Enforced by:** `Account.withdraw`

##### ANL-0011 [implemented, stated-failure]
`withdraw` fails with "Insufficient funds" unless `amount` is at most 0 or the `balance` of `account` is at least `amount`.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.withdraw -->

<!-- predictable:vc=il2.domain-guard -->

<!-- predictable:throws=Insufficient funds -->

<!-- predictable:canonical=`Bank.withdraw` only works when `amount` is at most 0 or the `balance` of `account` is at least `amount`. -->

- **Code locations:** [src/main/java/bank/Bank.java:28-37](../../src/main/java/bank/Bank.java#L28-L37)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-002/ANL-0011.md -->

- **Enforced by:** `Account.withdraw`

##### ANL-0015 [implemented, violated]
`Bank.withdraw` is only called when `amount` is one of 100.

<!-- predictable:analysis -->

<!-- predictable:subject=Bank.withdraw -->
