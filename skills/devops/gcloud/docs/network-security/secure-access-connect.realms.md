# `gcloud network-security secure-access-connect realms`

Manage Secure Access Connect realms. Back to [index](index.md).

### `create`  ⚠️ write

Create a SAC realm.

```bash
gcloud network-security secure-access-connect realms create SAC_REALM --security-service
gcloud network-security secure-access-connect realms create my-realm --security-service=prisma-access
```

- `--security-service`: Security service supporting this realm. _SECURITY_SERVICE_ must be (only one…
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `delete`  ⚠️ write

Delete a SAC realm.

```bash
gcloud network-security secure-access-connect realms delete SAC_REALM
gcloud network-security secure-access-connect realms delete my-realm
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a SAC realm.

```bash
gcloud network-security secure-access-connect realms describe SAC_REALM
gcloud network-security secure-access-connect realms describe my-realm
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List SAC realms.

```bash
gcloud network-security secure-access-connect realms list
gcloud network-security secure-access-connect realms list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
