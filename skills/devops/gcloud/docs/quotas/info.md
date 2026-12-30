# `gcloud quotas info`

Manage Cloud Quotas QuotaInfo. Back to [index](index.md).

### `describe`

Retrieve the QuotaInfo of a quota for a project, folder or organization.

```bash
gcloud quotas info describe QUOTA_ID (--folder \| --organization \| --project) --service
```

- `--folder`: Folder of the quota info to describe.
- `--organization`: Organization of the quota info to describe.
- `--project`: Project of the quota info to describe.
- `--service`: Name of the service in which the quota is defined.

### `list`

List QuotaInfos of all quotas for a given project, folder or organization.

```bash
gcloud quotas info list (--folder \| --organization \| --project) --service
```

- `--folder`: Folder of the quota info to list.
- `--organization`: Organization of the quota info to list.
- `--project`: Project of the quota info to list.
- `--service`: Name of the service in which the quota is defined.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
