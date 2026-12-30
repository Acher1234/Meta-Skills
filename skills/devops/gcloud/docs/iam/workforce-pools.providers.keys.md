# `gcloud iam workforce-pools providers keys`

Create and manage IAM workforce pool provider keys. Back to [index](index.md).

### `create`  ⚠️ write

Create a new workforce pool provider key.

```bash
gcloud iam workforce-pools providers keys create KEY --spec --use
gcloud iam workforce-pools providers keys create my-key --location="global" --workforce-pool="my-workforce-pool" --provider="my-provider" --use="ENCRYPTION" --spec="RSA_4096"
```

- `--use`: The purpose of the key. _USE_ must be one of: *encryption*,…
- `--spec`: The specifications for the key. _SPEC_ must be one of: *key-spec-unspecified*,…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

Flags: `--async`

### `delete`  ⚠️ write

Delete a workforce pool provider key.

```bash
gcloud iam workforce-pools providers keys delete KEY
gcloud iam workforce-pools providers keys delete my-key --location="global" --workforce-pool="my-workforce-pool" --provider="my-provider"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

Flags: `--async`

### `describe`

Describe a workforce pool provider key.

```bash
gcloud iam workforce-pools providers keys describe KEY
gcloud iam workforce-pools providers keys describe my-key --location="global" --workforce-pool="my-workforce-pool" --provider="my-provider"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

### `list`

List workforce pool provider keys.

```bash
gcloud iam workforce-pools providers keys list --provider
gcloud iam workforce-pools providers keys list --workforce-pool="my-workforce-pool" --provider="my-provider" --location="global" --show-deleted
```

- `--provider`: ID of the workforce pool provider or fully qualified identifier for the…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--show-deleted`: Show soft-deleted keys by specifying this flag.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `undelete`  ⚠️ write

Undelete a workforce pool provider key.

```bash
gcloud iam workforce-pools providers keys undelete KEY
gcloud iam workforce-pools providers keys undelete my-key --location="global" --workforce-pool="my-workforce-pool" --provider="my-provider"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

Flags: `--async`
