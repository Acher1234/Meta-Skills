# `gcloud container ai profiles model-server-versions`

Manage supported model server versions for GKE Inference Quickstart. Back to [index](index.md).

### `list`

List supported model server versions.

```bash
gcloud container ai profiles model-server-versions list --model --model-server
```

- `--model`: The model.
- `--model-server`: The model server. If not specified, this defaults to any model server.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
