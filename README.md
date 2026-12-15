# Power Platform ALM

Validate a release manifest and take a solution from development to a test environment. The local gate evaluates supplied metadata only. It never authenticates or deploys.

**[Start the step-by-step lab](LEARNING.md)** · [Example data](sample.json) · [Tests](test_app.py) · [Portfolio](https://github.com/pullagoramouika/pullagoramouika/blob/main/PROJECTS.md)

## How it works

Unmanaged development solution → Managed export → Release checks → Test import → Approval

## Run locally

Use Python 3.10 or later from the repository folder. No packages or Microsoft credentials are needed.

```sh
python app.py
python -m unittest -v
```

The [reference implementation](app.py) processes each JSON example independently. Test expectations cover 6 status outcomes. The Microsoft build is a guided lab. No deployed tenant or exported solution is included.
