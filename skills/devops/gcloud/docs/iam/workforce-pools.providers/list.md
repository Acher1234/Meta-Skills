# `gcloud iam workforce-pools providers`

Create and manage workforce pool providers. Back to [workforce-pools.providers](../workforce-pools.providers.md).

### `list`

List workforce pool providers.

```bash
gcloud iam workforce-pools providers list --workforce-pool
gcloud iam workforce-pools providers list --workforce-pool="my-workforce-pool" --location="global" --show-deleted
```

- `--workforce-pool`: ID of the workforce pool or fully qualified identifier for the workforce pool.…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--show-deleted`: Show soft-deleted workforce pool providers by specifying this flag.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
