# `gcloud container fleet identity-service`

Manage Identity Service Feature. Back to [index](index.md).

### `apply`  ⚠️ write

Update the Identity Service Feature.

```bash
gcloud container fleet identity-service apply
gcloud container fleet identity-service apply --membership=MEMBERSHIP_NAME --config=/path/to/identity-service.yaml
gcloud container fleet identity-service apply --fleet-default-member-config=/path/to/identity-service.yaml
```

- `--location`: Location for the membership. To set the `location` attribute: * provide the…
- `--membership`: ID of the membership or fully qualified identifier for the membership. To set…
- `--config`: The path to an identity-service.yaml configuration file.
- `--fleet-default-member-config`: The path to an identity-service.yaml configuration file.

Flags: `--origin`

### `delete`  ⚠️ write

Delete a resource from the Identity Service Feature.

```bash
gcloud container fleet identity-service delete
```

- `--location`: Location for the membership. To set the `location` attribute: * provide the…

Flags: `--fleet-default-member-config`, `--membership`

### `describe`

Prints the status of all clusters with Identity Service installed.

```bash
gcloud container fleet identity-service describe
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `disable`  ⚠️ write

Disable Identity Service Feature.

```bash
gcloud container fleet identity-service disable
```

Flags: `--force`

### `enable`  ⚠️ write

Enable the Identity Service Feature.

```bash
gcloud container fleet identity-service enable
gcloud container fleet identity-service enable
gcloud container fleet identity-service enable --fleet-default-member-config=/path/to/identity-service.yaml
```

- `--fleet-default-member-config`: The path to an identity-service.yaml identity configuration file. If…
