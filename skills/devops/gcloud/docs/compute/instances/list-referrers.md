# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `list-referrers`

List referrers to a Compute Engine virtual machine instance.

```bash
gcloud compute instances list-referrers INSTANCE_NAME
gcloud compute instances list-referrers my-instance --zone=us-central1-a
```

- `--zone`: Zone of the instance to list referrers for. If not specified, you might be…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
