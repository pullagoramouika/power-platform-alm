# 5 · Canvas smoke test

**Power Platform ALM** · [All steps](../LEARNING.md)

A small diagnostic app proves where a write landed.

## Build and verify

1. Add a blank canvas app to the solution. Connect Release Probes from the current environment.
2. Insert a gallery with Items set to `'Release Probes'` and a label showing `ThisItem.'Probe Name'`. Add a button and a refresh icon.
3. Set the button OnSelect to `IfError(Patch('Release Probes', Defaults('Release Probes'), {'Probe Name': Text(GUID())}), Notify(FirstError.Message, NotificationType.Error))`. Set the icon OnSelect to `Refresh('Release Probes')`.

**Checkpoint** — Save and publish. Click once and confirm one new development row. Record its ID for comparison.

---

[Previous](04-solution-components.md) · [Next · Environment variables](06-environment-variables.md)
