# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `diagnose`  ⚠️ write

Diagnoses a workbench instance.

```bash
gcloud workbench instances diagnose INSTANCE --gcs-bucket
gcloud workbench instances diagnose example-instance --location=us-west1-b --gcs-bucket=gs://example-bucket
gcloud workbench instances diagnose example-instance --location=us-west1-b --gcs-bucket=gs://example-bucket --relative-path=logs
```

- `--gcs-bucket`: The Cloud Storage bucket where the log files generated from the diagnose…
- `--location`: Google Cloud location of this environment…
- `--relative-path`: Defines the relative storage path in the Cloud Storage bucket where the…

Flags: `--async`, `--enable-copy-home-files`, `--enable-packet-capture`, `--enable-repair`
