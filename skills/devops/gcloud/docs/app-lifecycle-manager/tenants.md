# `gcloud app-lifecycle-manager tenants`

Manage App Lifecycle Manager tenants. Back to [index](index.md).

### `create`  ⚠️ write

Create a tenant.

```bash
gcloud app-lifecycle-manager tenants create TENANT --saas
gcloud app-lifecycle-manager tenants create my-tenant --location=us-central1 --saas=my-saas
gcloud app-lifecycle-manager tenants create my-tenant --location=us-central1 --saas=my-saas --labels=env=prod
```

- `--saas`: ID of the saas or fully qualified identifier for the saas. To set the `saas`…
- `--location`: For resources [tenant, saas], provides fallback value for resource location…
- `--labels`: Labels on the resource, which can be used for categorization, similar to…

Flags: `--consumer-resource`

### `delete`  ⚠️ write

Delete a tenant.

```bash
gcloud app-lifecycle-manager tenants delete TENANT
gcloud app-lifecycle-manager tenants delete my-tenant --location=us-central1
gcloud app-lifecycle-manager tenants delete my-tenant --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `tenant`…

### `describe`

Describe a tenant.

```bash
gcloud app-lifecycle-manager tenants describe TENANT
gcloud app-lifecycle-manager tenants describe my-tenant --location=us-central1
gcloud app-lifecycle-manager tenants describe my-tenant --location=us-central1 --format="yaml(saas,consumerResource)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `tenant`…

### `list`

List tenants.

```bash
gcloud app-lifecycle-manager tenants list
gcloud app-lifecycle-manager tenants list --location=us-central1
gcloud app-lifecycle-manager tenants list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a tenant.

```bash
gcloud app-lifecycle-manager tenants update TENANT
gcloud app-lifecycle-manager tenants update my-tenant --location=us-central1 --update-labels=env=prod
gcloud app-lifecycle-manager tenants update my-tenant --location=us-central1 --clear-labels
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `tenant`…
- `--update-labels`: Update labels value or add key value pair. Labels on the resource, which can…
- `--clear-labels`: Clear labels value and set to empty map.

Flags: `--labels` (+1 more: `--help`)
