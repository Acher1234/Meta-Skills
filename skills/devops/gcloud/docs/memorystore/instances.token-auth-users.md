# `gcloud memorystore instances token-auth-users`

Manage Token Auth User resources. Back to [index](index.md).

### `create-auth-token`  ⚠️ write

create an auth token for a token auth user.

```bash
gcloud memorystore instances token-auth-users create-auth-token TOKEN_AUTH_USER
gcloud memorystore instances token-auth-users create-auth-token
```

- `--location`: The location id of the tokenAuthUser resource. To set the `location`…

Flags: `--async`, `--instance`

### `delete`  ⚠️ write

Delete tokenAuthUsers.

```bash
gcloud memorystore instances token-auth-users delete TOKEN_AUTH_USER
gcloud memorystore instances token-auth-users delete
```

- `--location`: The location id of the tokenAuthUser resource. To set the `location`…

Flags: `--async`, `--force`, `--instance`, `--request-id`

### `describe`

Describe tokenAuthUsers.

```bash
gcloud memorystore instances token-auth-users describe TOKEN_AUTH_USER
gcloud memorystore instances token-auth-users describe
```

- `--location`: The location id of the tokenAuthUser resource. To set the `location`…

Flags: `--instance`

### `list`

List tokenAuthUsers.

```bash
gcloud memorystore instances token-auth-users list --instance
gcloud memorystore instances token-auth-users list
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…
- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
