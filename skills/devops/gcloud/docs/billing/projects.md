# `gcloud billing projects`

Manage the billing account configuration of your projects. Back to [index](index.md).

### `describe`

Show detailed billing information for a project.

```bash
gcloud billing projects describe PROJECT_ID
gcloud billing projects describe my-project
```

### `link`  ⚠️ write

Link a project with a billing account.

```bash
gcloud billing projects link PROJECT_ID --billing-account
gcloud billing projects link my-project --billing-account=0X0X0X-0X0X0X-0X0X0X
```

- `--billing-account`: Specify a billing account ID. Billing account IDs are of the form…

### `list`

List all active projects associated with the specified billing account.

```bash
gcloud billing projects list --billing-account
```

- `--billing-account`: Specify a billing account ID. Billing account IDs are of the form…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `unlink`  ⚠️ write

Unlink the account (if any) linked with a project.

```bash
gcloud billing projects unlink PROJECT_ID
gcloud billing projects unlink my-project
```
