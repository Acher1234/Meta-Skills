# `gcloud redis clusters token-auth-users`

Manage token auth users of Memorystore for Redis Cluster instances. Back to [index](index.md).

### `create-auth-token`  ⚠️ write

Create an auth token for a token auth user of a Redis cluster.

```bash
gcloud redis clusters token-auth-users create-auth-token USER
gcloud redis clusters token-auth-users create-auth-token my-user --cluster=my-cluster --region=us-central1
```

- `--region`: The name of the Redis region of the token auth user. Overrides the default…
- `--cluster`: The name of the Redis cluster. To set the `cluster` attribute: * provide the…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Memorystore for Redis Cluster token auth user.

```bash
gcloud redis clusters token-auth-users delete TOKEN_AUTH_USER
gcloud redis clusters token-auth-users delete my-token-auth-user --cluster=my-cluster --region=us-central1
```

- `--region`: The name of the Redis region of the token auth user. Overrides the default…
- `--cluster`: The name of the Redis cluster. To set the `cluster` attribute: * provide the…

Flags: `--async`, `--force`

### `describe`

Show metadata for a Memorystore for Redis Cluster token auth user.

```bash
gcloud redis clusters token-auth-users describe TOKEN_AUTH_USER
gcloud redis clusters token-auth-users describe my-token-auth-user --cluster=my-cluster --region=us-central1
```

- `--region`: The name of the Redis region of the token auth user. Overrides the default…
- `--cluster`: The name of the Redis cluster. To set the `cluster` attribute: * provide the…

### `list`

List token auth users of a Redis cluster in a region.

```bash
gcloud redis clusters token-auth-users list --cluster
gcloud redis clusters token-auth-users list --cluster=my-cluster --region=us-central1 --limit=5
```

- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…
- `--region`: The name of the Redis region of the cluster. Overrides the default…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
