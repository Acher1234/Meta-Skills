# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `stop`  ⚠️ write

Stop a virtual machine instance.

```bash
gcloud compute instances stop INSTANCE_NAMES …
gcloud compute instances stop test-instance
gcloud compute instances stop test-instance --discard-local-ssd=True
```

- `--zone`: Zone of the instances to operate on. If not specified, you might be prompted…
- `--discard-local-ssd=DISCARD_LOCAL_SSD`: If set to true, local SSD data is discarded.

Flags: `--async` (+1 more: `--help`)
