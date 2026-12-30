# `gcloud pam entitlements`

Manage Privileged Access Manager (PAM) entitlements. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Privileged Access Manager (PAM) entitlement.

```bash
gcloud pam entitlements create ENTITLEMENT --entitlement-file
gcloud pam entitlements create sample-entitlement --project=sample-project --location=global --entitlement-file=sample-entitlement.yaml
gcloud pam entitlements create sample-entitlement --folder=FOLDER_ID --location=global --entitlement-file=sample-entitlement.yaml
```

- `--entitlement-file`: YAML file containing the configuration of the entitlement. Use a full or…
- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--async`, `--organization`

### `delete`  ⚠️ write

Delete a Privileged Access Manager (PAM) entitlement.

```bash
gcloud pam entitlements delete ENTITLEMENT
gcloud pam entitlements delete sample-entitlement --project=sample-project --location=global
gcloud pam entitlements delete sample-entitlement --folder=FOLDER_ID --location=global
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--async`, `--organization`

### `describe`

Show details of a Privileged Access Manager (PAM) entitlement.

```bash
gcloud pam entitlements describe ENTITLEMENT
gcloud pam entitlements describe sample-entitlement --project=sample-project --location=global
gcloud pam entitlements describe sample-entitlement --folder=FOLDER_ID --location=global
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--organization`

### `export`

Export a Privileged Access Manager (PAM) entitlement into a local YAML file.

```bash
gcloud pam entitlements export ENTITLEMENT
gcloud pam entitlements export sample-entitlement --project=sample-project --location=global --destination=sample-entitlement.yaml
gcloud pam entitlements export sample-entitlement --folder=FOLDER_ID --location=global --destination=sample-entitlement.yaml
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--organization`

### `list`

List all Privileged Access Manager (PAM) entitlements under a parent.

```bash
gcloud pam entitlements list --location
gcloud pam entitlements list --project=sample-project --location=global
gcloud pam entitlements list --folder=FOLDER_ID --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`

### `search`

Search and list all Privileged Access Manager (PAM) entitlements in a parent for which you are a requester/approver.

```bash
gcloud pam entitlements search --caller-access-type --location
gcloud pam entitlements search --project=sample-project --location=global --caller-access-type=grant-requester
gcloud pam entitlements search --project=sample-project --location=global --caller-access-type=grant-approver
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--caller-access-type`: Search for entitlements based on whether you are a requester or approver.…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update an existing Privileged Access Manager (PAM) entitlement.

```bash
gcloud pam entitlements update ENTITLEMENT --entitlement-file
gcloud pam entitlements update sample-entitlement --project=sample-project --location=global --entitlement-file=sample-entitlement.yaml
gcloud pam entitlements update sample-entitlement --folder=FOLDER_ID --location=global --entitlement-file=sample-entitlement.yaml
```

- `--entitlement-file`: YAML file containing the new configuration of the entitlement. Use a full or…
- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--async`, `--organization`
