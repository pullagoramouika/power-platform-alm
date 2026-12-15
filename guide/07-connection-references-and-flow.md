# 7 · Connection references and flow

**Power Platform ALM** · [All steps](../LEARNING.md)

A connection reference maps a solution component to an authorised connection in each environment.

## Build and verify

1. Add a Dataverse connection reference in the solution. Create an automated cloud flow in the solution using that reference.
2. Trigger on Added rows in Release Probes. Update that same row by its trigger row ID. Set Result to the Lab Label environment variable from dynamic content.
3. Save and run a new probe. Show ThisItem.Result in the gallery after refreshing.

**Checkpoint** — Development should show DEV. Use Added only so the update does not trigger another run.

---

[Previous](06-environment-variables.md) · [Next · Pipeline permissions](08-pipeline-permissions.md)
