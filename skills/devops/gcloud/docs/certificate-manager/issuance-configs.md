# `gcloud certificate-manager issuance-configs`

Manage Certificate Manager Certificate Issuance Configs. Back to [index](index.md).

### `create`  ⚠️ write

Create a Certificate Issuance Config.

```bash
gcloud certificate-manager issuance-configs create CERTIFICATE_ISSUANCE_CONFIG --ca-pool
gcloud certificate-manager issuance-configs create my-cic --ca-pool=my-ca-pool
```

- `--ca-pool`: CA Pool used for issuing certificates. For example: $ {command}…
- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

Flags: `--async`, `--description`, `--key-algorithm`, `--labels`, `--lifetime`, `--rotation-window-percentage`, `--tags`

### `delete`  ⚠️ write

Delete a Certificate Issuance Config.

```bash
gcloud certificate-manager issuance-configs delete CERTIFICATE_ISSUANCE_CONFIG
gcloud certificate-manager issuance-configs delete my-cic
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

Flags: `--async`

### `describe`

Show details about a Certificate Issuance Config.

```bash
gcloud certificate-manager issuance-configs describe CERTIFICATE_ISSUANCE_CONFIG
gcloud certificate-manager issuance-configs describe my-cic
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

### `list`

List all Certificate Issuance Configs in a project.

```bash
gcloud certificate-manager issuance-configs list
gcloud certificate-manager issuance-configs list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Certificate Issuance Config.

```bash
gcloud certificate-manager issuance-configs update CERTIFICATE_ISSUANCE_CONFIG
gcloud certificate-manager issuance-configs update my-cic --description="updated description" --update-labels=my-key1=my-updated-value1 --remove-labels=my-key2
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…
- `--description`: Human-readable description of the resource.
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async` (+1 more: `--help`)
