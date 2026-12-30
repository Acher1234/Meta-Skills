# `gcloud redis clusters token-auth-users auth-tokens`

Manage auth tokens of Memorystore for Redis Cluster instances. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Memorystore for Redis Cluster auth token.

```bash
gcloud redis clusters token-auth-users auth-tokens delete AUTH_TOKEN
gcloud redis clusters token-auth-users auth-tokens delete my-auth-token --token-auth-user=my-token-auth-user --cluster=my-cluster --region=us-central1
```

- `--region`: The name of the Redis region of the auth token. Overrides the default…
- `--token-auth-user`: The name of the Redis cluster token auth user. To set the `token-auth-user`…
- `--cluster`: The name of the Redis cluster. To set the `cluster` attribute: * provide the…

Flags: `--async`

### `describe`

Show metadata for a Memorystore for Redis Cluster auth token.

```bash
gcloud redis clusters token-auth-users auth-tokens describe AUTH_TOKEN
gcloud redis clusters token-auth-users auth-tokens describe my-auth-token --cluster=my-cluster --token-auth-user=my-token-auth-user --region=us-central1
```

- `--region`: The name of the Redis region of the auth token. Overrides the default…
- `--cluster`: The name of the Redis cluster. To set the `cluster` attribute: * provide the…
- `--token-auth-user`: The name of the Redis cluster token auth user. To set the `token-auth-user`…

### `list`

List auth tokens for a token auth user.

```bash
gcloud redis clusters token-auth-users auth-tokens list --token-auth-user
gcloud redis clusters token-auth-users auth-tokens list --cluster=my-cluster --token-auth-user=my-token-auth-user --region=us-central1 --limit=2
```

- `--token-auth-user`: ID of the token auth user or fully qualified identifier for the token auth…
- `--region`: The name of the Redis region of the token auth user. Overrides the default…
- `--cluster`: The name of the Redis cluster. To set the `cluster` attribute: * provide the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
