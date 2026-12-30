# `gcloud pam operations`

Manage Privileged Access Manager (PAM) Long Running Operations. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Privileged Access Manager (PAM) long running operation.

```bash
gcloud pam operations delete OPERATION
gcloud pam operations delete OPERATION_NAME
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…

Flags: `--folder`, `--organization`

### `describe`

Show details of a Privileged Access Manager (PAM) long running operation.

```bash
gcloud pam operations describe OPERATION
gcloud pam operations describe OPERATION_NAME
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…

Flags: `--folder`, `--organization`

### `list`

List all Privileged Access Manager (PAM) long running operations under a location.

```bash
gcloud pam operations list --location
gcloud pam operations list --project=sample-project --location=global
gcloud pam operations list --folder=FOLDER_ID --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`

### `wait`

Poll a Privileged Access Manager (PAM) long running operation.

```bash
gcloud pam operations wait OPERATION
gcloud pam operations wait OPERATION_NAME
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…

Flags: `--folder`, `--organization`
