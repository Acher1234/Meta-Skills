# `gcloud compute operations`

Read and manipulate Compute Engine operations. Back to [index](index.md).

### `describe`

Describe a Compute Engine operation.

```bash
gcloud compute operations describe NAME
gcloud compute operations describe operation-111-222-333-444 --global
gcloud compute operations describe operation-111-222-333-444 --region=us-central1
```

- `--zone`: Zone of the operation to describe. Overrides the default *compute/zone*…
- `--region`: Region of the operation to describe. Overrides the default *compute/region*…
- `--global`: If set, the operation is global.

### `list`

List Google Compute Engine operations.

```bash
gcloud compute operations list [NAME …]
gcloud compute operations list
gcloud compute operations list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--zones`
