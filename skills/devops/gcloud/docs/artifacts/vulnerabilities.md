# `gcloud artifacts vulnerabilities`

Manage Artifact Vulnerabilities. Back to [index](index.md).

### `list`

Command for listing vulnerabilities. To see all fields, use --format=json.

```bash
gcloud artifacts vulnerabilities list ARTIFACT_URI
gcloud artifacts vulnerabilities list us-east1-docker.pkg.dev/project123/repository123/someimage@sha256:49765698074d6d7baa82f
```

- `--location`: If specified, all requests to Artifact Analysis for occurrences will go to…

Flags: `--filter`, `--limit`, `--occurrence-filter`, `--page-size`, `--sort-by`, `--uri`

### `load-vex`  ⚠️ write

Load VEX data from a CSAF file into Artifact Analysis.

```bash
gcloud artifacts vulnerabilities load-vex --source --uri
gcloud artifacts vulnerabilities load-vex --uri=us-east1-docker.pkg.dev/project123/repository123/someimage@sha256:49765698074d6d7baa82f --source=/path/to/vex/file
gcloud artifacts vulnerabilities load-vex --uri=us-east1-docker.pkg.dev/project123/repository123/someimage:latest --source=/path/to/vex/file
```

- `--uri`: The path of the artifact in Artifact Registry. A 'gcr.io' image can also be…
- `--source`: The path of the VEX file.
- `--location`: If specified, all requests to Artifact Analysis for occurrences will go to…

Flags: `--project`
