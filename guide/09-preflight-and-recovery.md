# 9 · Preflight and recovery

**Power Platform ALM** · [All steps](../LEARNING.md)

Find missing dependencies before promotion.

## Build and verify

1. Publish changes and run solution checker where available. Review issues. Inspect dependencies and target connection mappings.
2. Open the solution’s Pipelines view and choose the test stage. Review preflight validation. If a reference is missing, repair the source or target mapping and rerun validation.
3. Prepare recovery instructions to stop automation and preserve logs. Prefer a tested forward fix. Avoid uninstalling a data-bearing solution as a routine rollback.

**Checkpoint** — Record any unresolved issue and stop before deploying if the destination is wrong.

---

[Previous](08-pipeline-permissions.md) · [Next · Testing and validation](10-testing-and-validation.md)
