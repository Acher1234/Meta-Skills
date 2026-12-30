# `gcloud artifacts docker upgrade`

Commands to support Container Registry to Artifact Registry upgrade. Back to [index](index.md).

### `migrate`  ⚠️ write

Migrate projects from Container Registry to Artifact Registry.

```bash
gcloud artifacts docker upgrade migrate
gcloud artifacts docker upgrade migrate --projects=my-project
gcloud artifacts docker upgrade migrate --projects=my-project1,my-project2,my-project3
```

- `--projects`: Comma seperated list of Container Registry projects to migrate to Artifact…

Flags: `--canary-reads`, `--copy-only`, `--from-gcr`, `--input-iam-policy-dir`, `--last-uploaded-versions`, `--max-threads`, `--output-iam-policy-dir`, `--pkg-dev-location`, `--recent-images`, `--skip-iam-update`, `--skip-pre-copy`, `--to-pkg-dev`, `--use-analyze-iam`
