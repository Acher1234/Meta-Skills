# `gcloud compute security-policies`

Read and manipulate Cloud Armor security policies. Back to [index](index.md).

### `add-layer7-ddos-defense-threshold-config`  ⚠️ write

Add a layer7 ddos defense threshold config to a Compute Engine security policy.

```bash
gcloud compute security-policies add-layer7-ddos-defense-threshold-config NAME --threshold-config-name
```

- `--threshold-config-name`: The name for the threshold config.

Flags: `--auto-deploy-confidence-threshold`, `--auto-deploy-expiration-sec`, `--auto-deploy-impacted-baseline-threshold`, `--auto-deploy-load-threshold`, `--detection-absolute-qps`, `--detection-load-threshold`, `--detection-relative-to-baseline-qps`, `--traffic-granularity-configs`

### `add-user-defined-field`  ⚠️ write

Add a user defined field to a Compute Engine security policy.

```bash
gcloud compute security-policies add-user-defined-field NAME --base --offset --size --user-defined-field-name
```

- `--base`: The base relative to which offset is measured. _BASE_ must be one of: *ipv4*,…
- `--offset`: Offset of the first byte of the field (in network byte order) relative to base.
- `--size`: Size of the field in bytes. Valid values: 1-4.
- `--user-defined-field-name`: The name for the user defined field.
- `--region`: Region of the security policy to update. Overrides the default…

Flags: `--mask`

### `create`  ⚠️ write

Create a Compute Engine security policy.

```bash
gcloud compute security-policies create NAME
```

- `--region`: Region of the security policy to create. Overrides the default…

Flags: `--description`, `--file-format`, `--file-name`, `--global`, `--type`

### `delete`  ⚠️ write

Delete security policies.

```bash
gcloud compute security-policies delete NAME …
```

- `--region`: Region of the security policies to delete. Overrides the default…

Flags: `--global`

### `describe`

Describe a Compute Engine security policy.

```bash
gcloud compute security-policies describe NAME
```

- `--region`: Region of the security policy to describe. Overrides the default…

Flags: `--global`

### `export`

Export security policy configs into YAML or JSON files.

```bash
gcloud compute security-policies export NAME --file-name
```

- `--file-name`: The name of the file to export the security policy config to.
- `--region`: Region of the security policy to export. Overrides the default…

Flags: `--file-format`, `--global`

### `import`  ⚠️ write

Import security policy configs into your project.

```bash
gcloud compute security-policies import NAME --file-name
```

- `--file-name`: The name of the JSON or YAML file to import the security policy config from.
- `--region`: Region of the security policy to import. Overrides the default…

Flags: `--file-format`, `--global`

### `list`

List Google Compute Engine security policies.

```bash
gcloud compute security-policies list [NAME …]
gcloud compute security-policies list
gcloud compute security-policies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `list-preconfigured-expression-sets`

List all available preconfigured expression sets.

```bash
gcloud compute security-policies list-preconfigured-expression-sets
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-layer7-ddos-defense-threshold-config`  ⚠️ write

Remove a layer7 ddos defense threshold config from a Compute Engine security policy.

```bash
gcloud compute security-policies remove-layer7-ddos-defense-threshold-config NAME --threshold-config-name
```

- `--threshold-config-name`: The name for the threshold config.

### `remove-user-defined-field`  ⚠️ write

Remove a user defined field from a Compute Engine security policy.

```bash
gcloud compute security-policies remove-user-defined-field NAME --user-defined-field-name
```

- `--user-defined-field-name`: The name of the user defined field to remove.
- `--region`: Region of the security policy to update. Overrides the default…

### `update`  ⚠️ write

Update a Compute Engine security policy.

```bash
gcloud compute security-policies update NAME
```

- `--region`: Region of the security policy to update. Overrides the default…

Flags: `--description`, `--enable-layer7-ddos-defense`, `--global`, `--json-custom-content-types`, `--json-parsing`, `--layer7-ddos-defense-rule-visibility`, `--log-level`, `--network-ddos-protection`, `--recaptcha-redirect-site-key`, `--user-ip-request-headers`
