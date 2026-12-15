# 4 · Solution components

**Power Platform ALM** · [All steps](../LEARNING.md)

An unmanaged development solution groups customisations for downstream managed deployment.

## Build and verify

1. Inside the solution create a Release Probe table with primary name Probe Name and a text column Result. Use the generated plural Release Probes.
2. Include the canvas app and flow from the next steps. For existing components use Add existing and inspect required objects.
3. Inventory tables, choices, forms, roles, flows and connection references. Record any seed data separately.

**Checkpoint** — Open the solution object list. Missing components can make a target import fail even when development works.

---

[Previous](03-environment-setup.md) · [Next · Canvas smoke test](05-canvas-smoke-test.md)
