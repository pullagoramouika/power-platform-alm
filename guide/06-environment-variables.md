# 6 · Environment variables

**Power Platform ALM** · [All steps](../LEARNING.md)

Environment-specific configuration belongs outside hard-coded formulas.

## Build and verify

1. In the solution select New → More → Environment variable. Create a text variable called Lab Label. Leave the default empty and set the development current value to DEV.
2. Prepare the solution for deployment without carrying the DEV current value into Test. Supply TEST through the target configuration. Never store passwords in this text variable.

**Checkpoint** — Inspect the target configuration before submitting. A missing value must block sign-off.

---

[Previous](05-canvas-smoke-test.md) · [Next · Connection references and flow](07-connection-references-and-flow.md)
