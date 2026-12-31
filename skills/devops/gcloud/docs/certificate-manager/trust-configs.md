# `gcloud certificate-manager trust-configs`

Manage Certificate Manager trust configs. Back to [index](index.md).

### `create`  ⚠️ write

Create TrustConfig.

```bash
gcloud certificate-manager trust-configs create TRUST_CONFIG
gcloud certificate-manager trust-configs create my-trust-config --description="my description" --labels=my-key1=my-value1,my-key2=my-value2 --trust-store=trust-anchors=ta.pem,intermediate-cas="ica1.pem;ica2.pem"
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…
- `--description`: Human-readable description of the resource.
- `--labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--trust-store`: Trust Store with the given trust anchor and intermediate CA PEM-encoded…

Flags: `--allowlisted-certificates`, `--async`, `--tags`

### `delete`  ⚠️ write

Delete TrustConfig.

```bash
gcloud certificate-manager trust-configs delete TRUST_CONFIG
gcloud certificate-manager trust-configs delete my-trust-config --location=global
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

Flags: `--async`, `--etag`

### `describe`

Show details about a TrustConfig.

```bash
gcloud certificate-manager trust-configs describe TRUST_CONFIG
gcloud certificate-manager trust-configs describe my-trust-config
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

### `export`

Export TrustConfig.

```bash
gcloud certificate-manager trust-configs export TRUST_CONFIG
gcloud certificate-manager trust-configs export my-trust-config --destination=my-trust-config.yaml --location=global
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import TrustConfig.

```bash
gcloud certificate-manager trust-configs import TRUST_CONFIG
gcloud certificate-manager trust-configs import my-trust-config --source=my-trust-config.yaml --location=global
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async` (+1 more: `--help`)

### `list`

List all TrustConfigs in a project.

```bash
gcloud certificate-manager trust-configs list
gcloud certificate-manager trust-configs list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update TrustConfig.

```bash
gcloud certificate-manager trust-configs update TRUST_CONFIG
gcloud certificate-manager trust-configs update my-trust-config --description="updated description" --trust-store=trust-anchors=ta.pem,intermediate-cas="ica1.pem;ica2.pem" --update-labels=my-key1=my-updated-value1 --remove-labels=my-key2
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…
- `--description`: Human-readable description of the resource.
- `--trust-store`: Trust Store with the given trust anchor and intermediate CA PEM-encoded…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async` (+4 more: `--help`)
