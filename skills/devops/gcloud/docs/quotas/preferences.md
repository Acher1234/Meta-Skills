# `gcloud quotas preferences`

Manage Cloud Quotas QuotaPreferences. Back to [index](index.md).

### `create`  ⚠️ write

Create a new QuotaPreference that declares the desired value for a quota.

```bash
gcloud quotas preferences create (--folder \| --organization \| --project) --preferred-value --quota-id --service
```

- `--folder`: Folder of the quota preference to create.
- `--organization`: Organization of the quota preference to create.
- `--preferred-value`: Preferred value. Must be greater than or equal to -1. If set to -1, it means…
- `--project`: Project of the quota preference to create.
- `--quota-id`: ID of the quota, which is unique within the service.

Flags: `--allow-high-percentage-quota-decrease`, `--allow-quota-decrease-below-usage`, `--dimensions`, `--email`, `--justification`, `--preference-id`, `--service`

### `describe`

Get details about a single QuotaPreference.

```bash
gcloud quotas preferences describe PREFERENCE_ID (--folder \| --organization \| --project)
```

- `--folder`: Folder of the quota preference to describe.
- `--organization`: Organization of the quota preference to describe.
- `--project`: Project of the quota preference to describe.

### `list`

List QuotaPreferences in a given project, folder or organization.

```bash
gcloud quotas preferences list (--folder \| --organization \| --project)
```

- `--folder`: Folder of the quota preferences to list.
- `--organization`: Organization of the quota preferences to list.
- `--project`: Project of the quota preferences to list.

Flags: `--filter`, `--limit`, `--page-size`, `--reconciling-only`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the parameters of a single QuotaPreference.

```bash
gcloud quotas preferences update PREFERENCE_ID (--folder \| --organization \| --project) --preferred-value --quota-id --service
```

- `--folder`: Folder of the quota preference to update.
- `--organization`: Organization of the quota preference to update.
- `--preferred-value`: Preferred value. Must be greater than or equal to -1. If set to -1, it means…
- `--project`: Project of the quota preference to update.
- `--quota-id`: ID of the quota, which is unique within the service.

Flags: `--allow-high-percentage-quota-decrease`, `--allow-missing`, `--allow-quota-decrease-below-usage`, `--dimensions`, `--email`, `--justification`, `--service`, `--validate-only`
