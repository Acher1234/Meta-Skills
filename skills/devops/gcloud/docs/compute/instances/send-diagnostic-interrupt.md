# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `send-diagnostic-interrupt`  ⚠️ write

Send a diagnostic interrupt to a virtual machine instance.

```bash
gcloud compute instances send-diagnostic-interrupt INSTANCE_NAME
gcloud compute instances send-diagnostic-interrupt test-instance
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
