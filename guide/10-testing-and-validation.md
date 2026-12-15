# 10 · Testing and validation

**Power Platform ALM** · [All steps](../LEARNING.md)

Write the acceptance plan before running deployment.

## Build and verify

1. Run the development probe and capture its code and DEV result. Record the target’s existing version and a baseline row count.
2. After step 11 create a new probe in Test and refresh until the flow completes. Check that its code is absent from development.
3. Inspect the target solution type and run history. Record the result in the checklist.

**Checkpoint** — The target shows TEST and a managed solution. Any DEV result requires investigation.

---

[Previous](09-preflight-and-recovery.md) · [Next · Deploy to Test](11-deploy-to-test.md)
