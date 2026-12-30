# `gcloud access-context-manager supported-permissions`

Retrieve VPC Service Controls Supported Permissions. Back to [index](index.md).

### `describe`

Describes which permissions in a provided role are supported by VPC Service Controls.

```bash
gcloud access-context-manager supported-permissions describe ROLE_ID
gcloud access-context-manager supported-permissions describe roles/example.role.name
gcloud access-context-manager supported-permissions describe TestCustomRole --project=example-project
```

- `--project`: Project of the role you want to describe. The Google Cloud project ID to use…

Flags: `--organization`

### `list`

Lists all VPC Service Controls supported permissions.

```bash
gcloud access-context-manager supported-permissions list
gcloud access-context-manager supported-permissions list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
