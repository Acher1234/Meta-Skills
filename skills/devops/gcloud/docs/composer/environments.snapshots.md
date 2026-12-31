# `gcloud composer environments snapshots`

Save and load snapshots of environment. Back to [index](index.md).

### `load`  ⚠️ write

Load a snapshot into the environment.

```bash
gcloud composer environments snapshots load ENVIRONMENT --snapshot-path
gcloud composer environments snapshots load env-1           --snapshot-path=gs://my-bucket/path-to-the-specific-snapshot
```

- `--snapshot-path`: The Cloud Storage path to load the snapshot from. It must start with prefix…
- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--async`, `--skip-airflow-overrides-setting`, `--skip-environment-variables-setting`, `--skip-gcs-data-copying`, `--skip-pypi-packages-installation`

### `save`  ⚠️ write

Save a snapshot of the environment.

```bash
gcloud composer environments snapshots save ENVIRONMENT
gcloud composer environments snapshots save env-1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--async`, `--snapshot-location`
