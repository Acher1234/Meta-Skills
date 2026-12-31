# `gcloud kms single-tenant-hsm`

Commands for managing single tenant HSM instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a single tenant HSM instance.

```bash
gcloud kms single-tenant-hsm create --location --total-approver-count
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--total-approver-count`: The total number of approvers. This is the N value used for M of N quorum…

Flags: `--key-portability-enabled`, `--single-tenant-hsm-instance-id`

### `describe`

Get metadata for a single tenant HSM instance.

```bash
gcloud kms single-tenant-hsm describe SINGLE_TENANT_HSM_INSTANCE
```

- `--location`: The Google Cloud location for the singleTenantHsmInstance. To set the…

### `list`

List single tenant HSM instances within a location.

```bash
gcloud kms single-tenant-hsm list --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
