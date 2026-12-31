# `gcloud memorystore instances token-auth-users auth-tokens`

Manage Auth Token resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete authTokens.

```bash
gcloud memorystore instances token-auth-users auth-tokens delete AUTH_TOKEN
gcloud memorystore instances token-auth-users auth-tokens delete
```

- `--location`: The location id of the authToken resource. To set the `location` attribute: *…

Flags: `--async`, `--instance`, `--token-auth-user`

### `describe`

Describe authTokens.

```bash
gcloud memorystore instances token-auth-users auth-tokens describe AUTH_TOKEN
gcloud memorystore instances token-auth-users auth-tokens describe
```

- `--location`: The location id of the authToken resource. To set the `location` attribute: *…

Flags: `--instance`, `--token-auth-user`

### `list`

List authTokens.

```bash
gcloud memorystore instances token-auth-users auth-tokens list --token-auth-user
gcloud memorystore instances token-auth-users auth-tokens list
```

- `--token-auth-user`: ID of the tokenAuthUser or fully qualified identifier for the tokenAuthUser.…
- `--location`: The location id of the tokenAuthUser resource. To set the `location`…

Flags: `--filter`, `--instance`, `--limit`, `--page-size`, `--sort-by`, `--uri`
