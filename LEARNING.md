# Power Platform ALM · Guided build

[Project home](README.md) · [Microsoft Learn](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/solution)

## 1 · Run the baseline

1. Download the repository with Code → Download ZIP, extract it and open a terminal in the folder containing app.py.
2. Run the two commands in the README. On Windows you can substitute py for python. Compare each line with the matching row in [sample.json](sample.json).
3. Copy the sample to trial.json. Change one input and predict the outcome before running `python app.py trial.json`. The input must remain a JSON array.
4. For the Microsoft steps, use an authorised sandbox and fictional data. Confirm access and capacity before enabling services. Keep external recipients and production connections out of the lab.

## 2 · Read the release gate

1. ALM means application lifecycle management. Compare the first two records in sample.json. A four-part version uses numeric ordering, so 1.0.0.10 follows 1.0.0.9.
2. Remove the Dataverse connection from the first record. Expect Blocked with a connections reason. An Eligible result only evaluates supplied fields.
3. Try sending Dev directly to Prod. The route must fail even if approved is true.

## 3 · Prepare a development solution

1. Use a development environment and a separate test environment with Dataverse. In Solutions create an unmanaged solution or use the expense project. Include the app, tables, forms, flows and required dependencies.
2. Replace environment-specific settings with environment variables and connection references. Keep credentials out of source control. Publish customisations and increment the version.
3. Document the unique solution name and the installed target version. Record prerequisites such as security roles, reference records and target connections.

## 4 · Export a managed package

1. Install Microsoft Power Platform CLI and PowerShell. Use an authorised development profile and confirm the environment with `pac org who`. Inspect [export.ps1](export.ps1).
2. From PowerShell run `./export.ps1 -Solution TrainingDesk -DevUrl https://YOUR-DEV.crm.dynamics.com` with your own unique name and development URL. The script exports a managed ZIP and prints its SHA256 digest.
3. Store the package in a private build artifact store. Keep managed ZIPs and settings outside public GitHub. Record the hash against the version.

## 5 · Validate and import

1. Use a copy of sample.json with actual release metadata and run the local gate. In a real pipeline derive test and approval evidence from trusted systems. Never treat a user-editable flag as authorisation.
2. In the test environment choose Solutions → Import solution. Select the verified managed package, map the test connections and inspect all environment variables before enabling any flow.
3. Seed a synthetic request, run a smoke test as a non-admin user and check that no development destination was contacted.

## 6 · Practise a failed deployment

1. In a disposable test copy leave one required connection unmapped and capture the blocked preflight. Correct it and repeat.
2. If validation fails after deployment, disable affected automation, preserve logs and use an approved environment recovery plan or a tested forward fix. Uninstalling can remove data. The exercise stops in Test.

## Portfolio check

Record inputs, expected and actual output, one failure and its fix. Save a redacted screenshot and a short demonstration. Mark tenant steps untested until you run them. Disable practice automation when finished.
