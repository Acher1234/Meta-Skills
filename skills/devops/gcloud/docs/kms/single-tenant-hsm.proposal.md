# `gcloud kms single-tenant-hsm proposal`

Commands for managing single tenant HSM instance proposals. Back to [index](index.md).

### `approve`  ⚠️ write

Approve a single tenant HSM instance proposal.

```bash
gcloud kms single-tenant-hsm proposal approve SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
```

- `--location`: The Google Cloud location for the singleTenantHsmInstanceProposal. To set the…

Flags: `--quorum-challenge-replies`, `--required-challenge-replies`, `--single-tenant-hsm-instance`

### `create`  ⚠️ write

Create a single tenant HSM instance proposal.

```bash
gcloud kms single-tenant-hsm proposal create SINGLE_TENANT_HSM_INSTANCE --operation-type
```

- `--operation-type`: The type of operation for the single tenant HSM instance proposal.
- `--location`: The Google Cloud location for the singleTenantHsmInstance. To set the…

Flags: `--crypto-key-version-name`, `--member-public-key-pem`, `--required-approver-count`, `--single-tenant-hsm-instance-proposal-id`, `--two-factor-public-key-pem`, `--two-factor-public-key-pems`

### `delete`  ⚠️ write

Delete a single tenant HSM instance proposal.

```bash
gcloud kms single-tenant-hsm proposal delete SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
```

- `--location`: The Google Cloud location for the singleTenantHsmInstanceProposal. To set the…

Flags: `--single-tenant-hsm-instance`

### `describe`

Get metadata for a single tenant HSM instance proposal.

```bash
gcloud kms single-tenant-hsm proposal describe SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
```

- `--location`: The Google Cloud location for the singleTenantHsmInstanceProposal. To set the…

Flags: `--single-tenant-hsm-instance`

### `execute`  ⚠️ write

Executes a single tenant HSM proposal.

```bash
gcloud kms single-tenant-hsm proposal execute SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
```

- `--location`: The Google Cloud location for the singleTenantHsmInstanceProposal. To set the…

Flags: `--single-tenant-hsm-instance`

### `list`

List single tenant HSM instance proposals within a single tenant HSM instance.

```bash
gcloud kms single-tenant-hsm proposal list SINGLE_TENANT_HSM_INSTANCE
```

- `--location`: The Google Cloud location for the singleTenantHsmInstance. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
