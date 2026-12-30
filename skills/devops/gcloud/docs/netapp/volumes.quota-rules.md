# `gcloud netapp volumes quota-rules`

Create and manage Cloud NetApp Volume QuotaRules. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Volume Quota Rule.

```bash
gcloud netapp volumes quota-rules create QUOTA_RULE --disk-limit-mib --type
gcloud netapp volumes quota-rules create NAME --location=us-central1 --volume=vol1 --type=DEFAULT_USER_QUOTA --disk-limit-mib=200
gcloud netapp volumes quota-rules create NAME --location=us-central1 --volume=vol1 --type=DEFAULT_GROUP_QUOTA --disk-limit-mib=200
```

- `--type`: String indicating the type of quota rule. The supported values are:…
- `--disk-limit-mib`: The disk limit in MiB for the quota rule.
- `--location`: The location of the quota_rule. To set the `location` attribute: * provide the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--async`, `--description`, `--labels`, `--target`

### `delete`  ⚠️ write

Delete a Cloud NetApp Volume QuotaRule.

```bash
gcloud netapp volumes quota-rules delete QUOTA_RULE
gcloud netapp volumes quota-rules delete NAME --location=us-central1 --volume=vol1
gcloud netapp volumes quota-rules delete NAME --location=us-central1 --volume=vol1 --async
```

- `--location`: The location of the quota_rule. To set the `location` attribute: * provide the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Describe a Cloud NetApp Volume Quota Rule.

```bash
gcloud netapp volumes quota-rules describe QUOTA_RULE
gcloud netapp volumes quota-rules describe NAME --location=us-central1 --volume=vol1
```

- `--location`: The location of the quota_rule. To set the `location` attribute: * provide the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

### `list`

List Cloud NetApp Volume QuotaRules.

```bash
gcloud netapp volumes quota-rules list
gcloud netapp volumes quota-rules list --location=us-central1 --volume=vol1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Volume QuotaRule.

```bash
gcloud netapp volumes quota-rules update QUOTA_RULE
gcloud netapp volumes quota-rules update NAME --location=us-central1 --description="new" --disk-limit-mib=100 --update-labels=key2=val2 --volume=vol1
```

- `--location`: The location of the quota_rule. To set the `location` attribute: * provide the…
- `--description`: A description of the Cloud NetApp Quota rule
- `--disk-limit-mib`: The disk limit in MiB for the quota rule.
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--async` (+2 more: `--help`)
