---
predictable: overview
---
## Project overview

`main-staging` — “A small vanilla Java banking application (accounts, deposits, withdrawals,.” 5 modules. 2 carry an inferred requirement, 12 requirements: 10 violated, 2 verified. 10 stated failures. Here `verified` means the operation performs that check in its own code, read from the code — nothing in this run was proved as a theorem.

Needs attention: 10 violated requirements, all in `bank`. The analysis produced 15 obligations in all: 8 not known to be reached by any caller, 2 at entry points nothing in the project calls and 5 the operations state and check as requirements. The requirements and the observed behaviours are on the specification pages themselves, and Needs attention below lists one finding per class of defect, so a class with several findings gets one row and the rest are on the pages below.

`obligation` — one thing this run had to settle about one operation, most often that a particular failure cannot be reached. The 85 above are counted in these, and an obligation is not a finding: one the run could not settle reaches a page only when it can be stated as something a caller could act on.
`class of defect` — the family a row stands for, not one occurrence. A class can hold several distinct checks, so one row can stand for several findings. The module list further down gives each file's own counts.

### How these numbers reconcile

7 of the stated failures on those pages come from the deterministic inference rather than from this analysis, so they are counted in the module census at the top of this page and not in the obligation total above. The rest name a throw and the condition that reaches it, and no caller this analysis can see is known to meet that condition — so they are counted here rather than stated as something a caller must do. 3 of those 8 are on their own pages as failures the operation can raise, each naming the function that performs the check; the other 5 are among the findings in Predictable Code (the Control Center, or your editor).

2 of 5 modules produced an inferred requirement. The other 3 produced none — that is not evidence they are correct. Here, a module is a translated source file with at least one declaration; test files are not counted. This analysis looked at 18 functions: 10 carry an obligation it could not discharge, 8 came back clean,. 3 of those 10 do not reach a page: an obligation this analysis cannot state in a way a reader could act on is counted here and withheld there. Every one of the 8 had no recorded obligation, so nothing was established about any of them. Here `clean` means this analysis refuted nothing, never that nothing is wrong. No requirement was proved in this run: `verified` means the operation performs the check in its own code, read from that code, and nothing here was discharged as a theorem.

Modules: Account · Bank · Main · Transaction and 1 more

- `Account.java` — Provides `getId`, `getBalance`, `deposit` and `withdraw`. Requires for `deposit`: `amount` is greater than 0 [verified]; for `new`: `initialBalance` is at least 0 [verified]; for `withdraw`: `amount` is greater than 0 [violated] and 1 more rule. `constructor` can fail with the error "IllegalArgumentException: Initial balance must be non-negative" when `initialBalance` is less than 0; `withdraw` can fail with the error "IllegalStateException: Insufficient funds" when the `balance` of the `Account` is less than `amount`. 4 requirements: 2 violated, 2 verified. 2 stated failures.
- `Bank.java` — Provides `createAccount`, `deposit`, `withdraw`, `transfer` and 1 more. Requires for `createAccount`: `containsKey`(the `accounts` of the `Bank`, `id`) returns false [violated] and 7 more rules. `createAccount` can fail with the error "IllegalArgumentException: Account already exists"; `getAccount` can be rejected with the error "IllegalArgumentException: Unknown account:" when `the account equals null`; `deposit`, `transfer` and `withdraw` can be rejected with the error "IllegalArgumentException: Unknown account:" — it delegates to `getAccount`, which enforces that precondition; `createAccount` can fail with "Initial balance must be non-negative" unless `containsKey`(the `accounts` of the `Bank`, `id`) returns true or `initialBalance` is at least 0 — checked in `Account.constructor`; `deposit` can fail with "Deposit must be positive" unless `amount` is greater than 0 — checked in `Account.deposit`; `transfer` and `withdraw` can fail with "Withdrawal must be positive" unless `amount` is greater than 0 — checked in `Account.withdraw`; `transfer` can fail with "Insufficient funds" unless `amount` is at most 0 or the `balance` of `from` is at least `amount` — checked in `Account.withdraw`; `withdraw` can fail with "Insufficient funds" unless `amount` is at most 0 or the `balance` of `account` is at least `amount` — checked in `Account.withdraw`. 8 requirements: 8 violated. 8 stated failures.

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

**verified** — the operation checks this and refuses when it fails.
**violated** — the analysis found a case where the condition fails.

**stated failure** — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented.
