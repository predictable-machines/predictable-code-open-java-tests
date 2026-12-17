---
predictable: spec
---
## Specification Details
- **ID:** SPEC-004
- **Name:** bank/Transaction.java

### Description
`Transaction.java` — Transaction. This project's call graph records DIRECT calls only, so a function passed to a container, destructured into an exported binding, or reached through a dynamic lookup is not one it can see. Within that limit it records no call to this module. At least one of its operations is exported. `Transaction` carries `type`, `fromAccountId`, `toAccountId`, `amount` and `timestamp`. No requirements recorded yet — 3 operations were examined and no obligation was decided about them.

### Types

`Transaction` — Declares 3 operations: `getType`(), `getAmount`() and `toString`().
