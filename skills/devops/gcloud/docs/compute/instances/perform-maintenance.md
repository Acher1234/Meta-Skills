# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `perform-maintenance`  ⚠️ write

Perform maintenance of Google Compute Engine instance.

```bash
gcloud compute instances perform-maintenance INSTANCE_NAMES …
gcloud compute instances perform-maintenance test-instance --zone=us-east1-d
```

- `--zone`: Zone of the instances to operate on. If not specified, you might be prompted…
