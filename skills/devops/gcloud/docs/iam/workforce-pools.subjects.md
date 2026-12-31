# `gcloud iam workforce-pools subjects`

Create and manage workforce pool subjects. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a workforce pool subject.

```bash
gcloud iam workforce-pools subjects delete SUBJECT
gcloud iam workforce-pools subjects delete my-workforce-pool-subject --workforce-pool="my-workforce-pool" --location="global"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…

Flags: `--async`

### `revoke-sessions`  ⚠️ write

Revoke all sessions for a workforce pool subject.

```bash
gcloud iam workforce-pools subjects revoke-sessions SUBJECT
gcloud iam workforce-pools subjects revoke-sessions my-workforce-pool-subject --workforce-pool="my-workforce-pool" --location="global"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…

Flags: `--async`

### `undelete`  ⚠️ write

Undelete a workforce pool subject.

```bash
gcloud iam workforce-pools subjects undelete SUBJECT
gcloud iam workforce-pools subjects undelete my-workforce-pool-subject --workforce-pool="my-workforce-pool" --location="global"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…

Flags: `--async`
