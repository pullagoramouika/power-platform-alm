# 11 · Deploy to Test

**Power Platform ALM** · [All steps](../LEARNING.md)

Use a pipeline run to promote the published version.

## Build and verify

1. Increment the development solution version above the installed version and publish changes. Open Pipelines in the source solution. Select Deploy here for Test.
2. Review target, connections, TEST variable and change notes. Submit the test deployment and follow its status in run history. Complete any configured approval with the assigned reviewer.
3. On success open the target environment, verify ownership and active flow state, share the test app and execute step 10.

**Checkpoint** — Capture the run ID and version. If import fails, inspect the failed dependency and rerun from development after correction.

---

[Previous](10-testing-and-validation.md) · [Next · Interview questions](12-interview-questions.md)
