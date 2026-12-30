# `gcloud vmware operations`

List and describe operations in Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Describe a Google Cloud VMware Engine operation.

```bash
gcloud vmware operations describe OPERATION
gcloud vmware operations describe operation-111-222-333-444 --location=us-central1 --project=my-project
gcloud vmware operations describe operation-111-222-333-444 --location=us-central1
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

### `list`

List Google Cloud VMware Engine operations.

```bash
gcloud vmware operations list
gcloud vmware operations list --location=us-west2-a
gcloud vmware operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
