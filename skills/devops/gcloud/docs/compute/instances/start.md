# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `start`  ⚠️ write

Start a stopped virtual machine instance.

```bash
gcloud compute instances start INSTANCE_NAMES …
gcloud compute instances start example-instance --zone=us-central1-a
```

- `--zone`: Zone of the instances to operate on. If not specified, you might be prompted…

Flags: `--async`, `--csek-key-file`
